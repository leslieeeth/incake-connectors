from base64 import b64decode
from io import BytesIO
import json
from pathlib import Path
import runpy
import subprocess
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
review = runpy.run_path(str(ROOT / "review.py"))
reader = review["TOOLS"]["reader"]


def generate(source):
    html = (ROOT / "contribute.html").read_text(encoding="utf-8")
    script = html.split('<script id="generator">')[1].split("</script>")[0]
    result = subprocess.run(["node", "--input-type=module"], input=script + source,
                            capture_output=True, check=True, text=True, encoding="utf-8")
    return json.loads(result.stdout)


class Contribution(unittest.TestCase):
    def test_zip_matches_reader(self):
        payload = generate("""
const data = {id:'maple-checking',revision:2,name:'枫叶',name_en:'Maple',product:'deposit',
  date:'YMD', delimiter:',',decimal:'.',fields:[['Date','booking_date'],['Note','description'],['Amount','delta']]}
const {files} = compose(data)
const bytes = await zip(data.id,files).arrayBuffer()
console.log(JSON.stringify(Buffer.from(bytes).toString('base64')))
""")
        with ZipFile(BytesIO(b64decode(payload))) as archive, tempfile.TemporaryDirectory() as folder:
            self.assertIsNone(archive.testzip())
            self.assertEqual(set(archive.namelist()), {"connectors/maple-checking/" + name for name in review["LIMITS"]})
            archive.extractall(folder)
            row, = review["TOOLS"]["catalog"](Path(folder))["formats"]
            self.assertEqual((row["id"], row["revision"], row["name"]), ("maple-checking", 2, "枫叶"))

    def test_synthetic_round_trip(self):
        cases = generate("""
const results = []
for (const date of Object.keys(dates)) for (const decimal of [',','.'])
  for (const delimiter of [';',',','\\t']) for (const product of Object.keys(examples))
    for (const amounts of [[['Out','debit'],['In','credit']],[['Change','delta']],[['Cost','reversed']]]) {
      const fields = [['Date','booking_date'],['What, "item"','description'],['Unused',''],
        ['Currency','currency'],['Account','identity'],['ID','native_id'],...amounts]
      const {files} = compose({id:'maple',revision:1,name:'枫叶',name_en:'Maple',product,delimiter,decimal,date,fields})
      results.push(files)
    }
console.log(JSON.stringify(results))
""")
        self.assertEqual(len(cases), 252)
        for files in cases:
            raw = files["mapping.json"].encode()
            sample = files["fixtures/sample.csv"].encode()
            expected = json.loads(files["fixtures/expected.json"])
            self.assertEqual(reader["parse"](raw, sample), expected)
            review["TOOLS"]["check_example"](reader["mapping"](raw), sample, expected)

    def test_ambiguous_columns(self):
        failures = generate("""
const common = [['Day','booking_date'],['Summary','description']]
const errors = [[['In','credit']],[['Out','debit'],['Amount','delta']],[['A','delta'],['B','reversed']],
  [['Day','delta']],[['=X','delta']]].map(amounts=>{
    try { compose({fields:[...common,...amounts]}) } catch(err) { return err.message }
})
console.log(JSON.stringify(errors))
""")
        self.assertEqual(failures, ["direction", "direction", "duplicate", "header", "header"])

    def test_unreviewed_format_cannot_enter_plan(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            plan = {"version":1, "formats":{"harbor-card":{"guide":"Card", "changes":"New"}}, "withdraw":[]}
            (root / "publication.json").write_bytes(review["encode"](plan))
            with self.assertRaises(ValueError):
                review["publication"](root, {"available":lambda **kw: []})


if __name__ == "__main__":
    unittest.main()
