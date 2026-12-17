import {test} from 'node:test'
import assert from 'node:assert/strict'
import {createHash, generateKeyPairSync, sign, verify} from 'node:crypto'
import {renew} from './renew.mjs'

const day = 86400, now = 1800000000
const {privateKey,publicKey} = generateKeyPairSync('ed25519')
const getSeed = () => privateKey.export({format:'der',type:'pkcs8'}).subarray(-32)
const raw = Buffer.from('{"example":true}')
const digest = createHash('sha256').update(raw).digest('hex')
const mapping = rev => 'formats/example/' + rev + '/' + digest + '.json'
const canonical = value => JSON.stringify(value, (_,x) => x && typeof x==='object' && !Array.isArray(x)
  ? Object.fromEntries(Object.keys(x).sort().map(k=>[k,x[k]])) : x)
const payload = d => Buffer.from('incake.csv.catalog.v1\0' + canonical(d))
function input(left=10, reviewed=true) {
  const formats=[1,2,3].map(revision=>({protocol:1, length:raw.length,withdrawn:revision===2,
    row:{status:'active',format_id:'example',revision,mapping_sha256:digest,holder_verified:reviewed,
         posting_verified:true,distribution_reviewed:true}}))
  const signed={schema:1,sequence:4,issued:now+(left-30)*day,expires:now+left*day,rotations:[],formats}
  const catalog={signed,signature:sign(null,payload(signed),privateKey).toString('hex')}
  const packages={[mapping(3)]:raw.toString('base64')}
  const data={'v1/catalog.json':Buffer.from(canonical(catalog)),
    'v1/offline.json':Buffer.from(canonical({catalog,packages})),['v1/'+mapping(1)]:raw,['v1/'+mapping(3)]:raw}
  return {read:path=>data[path],files:Object.keys(data),now,publicKey,getSeed,data,signed,packages}
}

test('fresh catalog needs no key',()=>{
  assert.equal(renew({...input(11),getSeed:()=>assert.fail()}),null)
})
test('renewal preserves all approved data and withdrawals',()=>{
  for(const left of [10,0,-2,28]) {
    const params=input(left)
    const output=renew({...params,bootstrap:left===28})
    const envelope=JSON.parse(output['v1/catalog.json'])
    assert.deepEqual(envelope.signed,{...params.signed,sequence:5,issued:now,expires:now+30*day})
    assert(verify(null,payload(envelope.signed),publicKey,Buffer.from(envelope.signature,'hex')))
    assert.deepEqual(JSON.parse(output['v1/offline.json']),{catalog:envelope,packages:params.packages})
  }
})
test('reject changed files, bad signatures, unreviewed entries and incorrect keys',()=>{
  for(const file of Object.keys(input().data)) {
    const params=input()
    params.data[file]=Buffer.from('{}')
    assert.throws(()=>renew(params))
  }
  const forged=input()
  forged.data['v1/catalog.json']=Buffer.from(forged.data['v1/catalog.json'].toString().replace('"sequence":4','"sequence":5'))
  assert.throws(()=>renew(forged))
  assert.throws(()=>renew(input(10,false)))
  assert.throws(()=>renew({...input(),files:[...input().files,'v1/proposal']}))
  assert.throws(()=>renew({...input(),getSeed:()=>Buffer.alloc(32)}))
})

test('mixed protocol renewals preserve the legacy subset and verify both files before signing',()=>{
  const params=input()
  params.signed.formats[2].protocol=2
  const catalog={signed:params.signed,signature:sign(null,payload(params.signed),privateKey).toString('hex')}
  const full='v1/offline-full.json'
  params.data['v1/catalog.json']=Buffer.from(canonical(catalog))
  params.data['v1/offline.json']=Buffer.from(canonical({catalog,packages:{}}))
  params.data[full]=Buffer.from(canonical({catalog,packages:params.packages}))
  params.files.push(full)
  const result=renew(params)
  const next=JSON.parse(result['v1/catalog.json'])
  assert.deepEqual(JSON.parse(result[full]),{catalog:next,packages:params.packages})
  assert.deepEqual(JSON.parse(result['v1/offline.json']),{catalog:next,packages:{}})
  let called=false
  params.data[full]=params.data['v1/offline.json']
  assert.throws(()=>renew({...params,getSeed:()=>{called=true; return getSeed()}}))
  assert.equal(called,false)
})
