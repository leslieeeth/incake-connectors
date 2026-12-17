import { execFileSync } from 'node:child_process'
import { createHash, createPrivateKey, createPublicKey, sign, verify } from 'node:crypto'
import { pathToFileURL } from 'node:url'

const root = '7164e41e270e92eb8c9ccf702cd2a83ef4761f878db61c964696bf02ac10d584'
const first = 'c1e54da7b0e2f86a86a358e522cf9863864bc6c2'
const day = 86400
const catalog = 'v1/catalog.json'
const offline = 'v1/offline.json'
const full = 'v1/offline-full.json'
const limit = 32 * 1024 * 1024
const sha = bytes => createHash('sha256').update(bytes).digest('hex')
const canonical = obj => JSON.stringify(obj, (_, value) =>
  value && typeof value === 'object' && !Array.isArray(value)
    ? Object.fromEntries(Object.keys(value).sort().map(k => [k, value[k]])) : value)
const message = doc => Buffer.from('incake.csv.catalog.v1\0' + canonical(doc))
function check(ok) {
  if (!ok) throw new Error('Invalid catalog or signing configuration')
}

function validate(raw, key, now) {
  const envelope = JSON.parse(raw)
  const { signed: doc, signature } = envelope
  check(raw.length <= 2097152 && canonical({signed: doc, signature}) === raw)
  check(/^[a-f0-9]{128}$/.test(signature) && verify(null, message(doc), key, Buffer.from(signature, 'hex')))
  check(Object.keys(doc).join() === 'expires,formats,issued,rotations,schema,sequence')
  check(doc.schema === 1 && canonical(doc.rotations) === '[]' && Array.isArray(doc.formats))
  check(Number.isSafeInteger(doc.sequence) && doc.sequence > 0 && doc.sequence < Number.MAX_SAFE_INTEGER)
  check(Number.isSafeInteger(doc.issued) && doc.issued >= 0 && doc.issued <= now)
  check(Number.isSafeInteger(doc.expires) && doc.expires > doc.issued && doc.expires - doc.issued <= 31 * day)
  return envelope
}

function mappings(items, read) {
  const history = new Map(), latest = new Map(), packages = {}, legacy = {}
  check(items.length <= 2048)
  for (const item of items) {
    const row = item.row
    const id = row.format_id, revision = row.revision, digest = row.mapping_sha256
    check(row.status === 'active' && row.holder_verified === true && row.posting_verified === true &&
      row.distribution_reviewed === true && typeof item.withdrawn === 'boolean' && [1,2].includes(item.protocol))
    check(/^[a-z][a-z0-9-]{0,63}$/.test(id) && Number.isSafeInteger(revision) && revision > 0)
    check(/^[a-f0-9]{64}$/.test(digest) && !history.has(id + '/' + revision))
    history.set(id + '/' + revision, item)
    if ((latest.get(id)?.row.revision ?? 0) < revision) latest.set(id, item)
  }
  const paths = [catalog, offline]
  for (const [name, item] of history) {
    if (item.withdrawn) continue
    const path = 'formats/' + name + '/' + item.row.mapping_sha256 + '.json'
    const raw = read('v1/' + path)
    check(raw.length === item.length && raw.length <= 16384 && sha(raw) === item.row.mapping_sha256)
    paths.push('v1/' + path)
    if (latest.get(item.row.format_id) === item) {
      packages[path] = raw.toString('base64')
      if (item.protocol === 1) legacy[path] = packages[path]
    }
  }
  const bundles = {[offline]:legacy}
  if (Object.keys(legacy).length !== Object.keys(packages).length) {
    paths.push(full)
    bundles[full] = packages
  }
  return {paths, bundles}
}

export function renew({read, files, now, publicKey, getSeed, bootstrap = false}) {
  const old = validate(read(catalog).toString(), publicKey, now)
  const doc = old.signed
  const {paths, bundles} = mappings(doc.formats, read)
  check(canonical(paths.sort()) === canonical([...files].sort()))
  for (const [path,packages] of Object.entries(bundles)) {
    const bytes = read(path)
    check(bytes.length <= limit && canonical({catalog:old, packages}) === bytes.toString())
  }
  if (doc.expires - now > 10 * day && !bootstrap) return null
  check(now + 30 * day > doc.expires)
  const seed = getSeed()
  check(seed.length === 32)
  const key = createPrivateKey({type:'pkcs8', format:'der',
    key:Buffer.concat([Buffer.from('302e020100300506032b657004220420','hex'),seed])})
  check(createPublicKey(key).equals(publicKey))
  const signed = {...doc, issued:now, expires:now + 30 * day, sequence:doc.sequence + 1}
  const signature = sign(null, message(signed), key).toString('hex')
  const next = validate(canonical({signed, signature}), publicKey, now)
  const result = {[catalog]:canonical(next)}
  check(Buffer.byteLength(result[catalog]) <= 2097152)
  for (const [path,packages] of Object.entries(bundles)) {
    result[path] = canonical({catalog:next, packages})
    check(Buffer.byteLength(result[path]) <= limit)
  }
  return result
}

function run() {
  const seed = process.env.CATALOG_SIGNING_SEED
  delete process.env.CATALOG_SIGNING_SEED
  const git = (args, input) => execFileSync('git', args, {input, maxBuffer:limit})
  const oid = (args, input) => git(args, input).toString().trim()
  const head = oid(['rev-parse','refs/heads/catalog'])
  git(['merge-base','--is-ancestor',first,head])
  const files = oid(['ls-tree','-rz',head]).split('\0').filter(Boolean).map(line => {
    check(line.startsWith('100644 blob '))
    return line.slice(line.indexOf('\t')+1)
  })
  const publicKey = createPublicKey({type:'spki',format:'der',key:Buffer.from('302a300506032b6570032100'+root,'hex')})
  const read = path => git(['cat-file','blob',head+':'+path])
  const now = Math.floor(Date.now()/1000)
  let previous = first
  let prior = validate(oid(['cat-file','blob',first+':'+catalog]), publicKey, now).signed
  const changes = oid(['rev-list','--parents','--reverse',first+'..'+head])
  for (const line of changes.split('\n').filter(Boolean)) {
    const [id,parent,...more] = line.split(' ')
    check(parent === previous && !more.length)
    const doc = validate(oid(['cat-file','blob',id+':'+catalog]), publicKey, now).signed
    check(doc.sequence > prior.sequence && doc.issued >= prior.issued)
    const pin = item => item.row.format_id + '/' + item.row.revision
    const entries = new Map(doc.formats.map(item => [pin(item),item]))
    for (const old of prior.formats) {
      const current = entries.get(pin(old))
      check(current && (!old.withdrawn || current.withdrawn) &&
        canonical({...old,withdrawn:current.withdrawn}) === canonical(current))
    }
    previous = id
    prior = doc
  }
  const result = renew({read, files, now, publicKey, getSeed:()=>Buffer.from(seed, 'base64'),
    bootstrap:head === first && process.env.GITHUB_EVENT_NAME === 'workflow_dispatch'})
  if (!result) {
    console.log('Catalog verified. Renewal is not due.')
    return
  }
  git(['read-tree',head])
  for (const [path, bytes] of Object.entries(result)) {
    const blob = oid(['hash-object','-w','--stdin'], bytes)
    git(['update-index','--add','--cacheinfo','100644',blob,path])
  }
  const tree = oid(['write-tree'])
  check(oid(['diff-tree','--no-commit-id','--name-only','-r',head,tree]) === Object.keys(result).sort().join('\n'))
  const doc = JSON.parse(result[catalog]).signed
  const commit = oid(['commit-tree',tree,'-p',head,'-m','Renew signed catalog and offline bundle, sequence '+doc.sequence])
  git(['update-ref','refs/heads/catalog',commit,head])
  console.log('Verified renewal for sequence',doc.sequence,'until',new Date(doc.expires*1000).toISOString())
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) {
  try { run() } catch { console.error('Renewal stopped. Check signed inputs, history and key configuration.'); process.exitCode=1 }
}
