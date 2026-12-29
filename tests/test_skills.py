"""Every quote and id used in the skills must exist in data/quotes.jsonl; links between files must work.
Run: python3 -m unittest discover -s tests"""
import json, re, subprocess, sys, tempfile, unicodedata, unittest
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
DOCS = sorted(SKILLS.rglob("*.md"))
RECORDS = {}
for f in [SKILLS / "slop-critic/data/quotes.jsonl"]:
    for line in f.read_text(encoding="utf-8").splitlines():
        if line.strip():
            r = json.loads(line)
            RECORDS[r["id"]] = r
ID = r"(?:bsky|master|studio|asia|craft|crit|atelier|essay|eu|euro|film|fix|ja|ko|lang|reddit|roast|social|trade|video|vi|vn|world|zh)-\d+"
LOOK = SKILLS / "slop-critic/scripts/look.py"


def plain(s):
    return re.sub(r"[\W_]+", "", unicodedata.normalize("NFC", s)).lower()


class Docs(unittest.TestCase):
    def test_ids_exist(self):
        for d in DOCS:
            for i in re.findall(rf"\b{ID}\b", d.read_text()):
                self.assertIn(i, RECORDS, f"{d.name}: {i}")

    def test_quotes_are_real(self):
        n = 0
        for d in DOCS:
            for open_, quote, tail in re.findall(r'(["“「])((?:(?!["“”」]).|"(?=[A-Z]).*?"(?="))+?)["”」]([^"“「\n]*)', d.read_text()):
                m = re.search(rf"\(({ID})\)", tail)
                if not m or len(quote) < 12:
                    continue
                n += 1
                with self.subTest(doc=d.name, id=m[1], quote=quote):
                    self.assertTrue(plain(quote) in plain(RECORDS[m[1]]["text"]))
        self.assertGreater(n, 20)

    def test_links_work(self):
        for d in DOCS:
            for link in re.findall(r"\]\((?!http)([^)#]+)\)", d.read_text()):
                self.assertTrue((d.parent / link).exists(), f"{d.name}: {link}")


class Look(unittest.TestCase):
    def run_look(self, *args):
        return subprocess.run([sys.executable, str(LOOK), *map(str, args)], capture_output=True, text=True)

    def test_sheets_and_crops(self):
        with tempfile.TemporaryDirectory() as t:
            for mode, size in (("RGBA", (300, 700)), ("P", (900, 200)), ("L", (40, 40)), ("RGB", (2000, 900))):
                p = Path(t) / f"{mode}.png"
                Image.new(mode, size).save(p)
                r = self.run_look(p, "-o", Path(t) / mode)
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertEqual(len(list((Path(t) / mode).glob("*.jpg"))), 12)
            self.assertEqual(self.run_look(p, "-o", t, "--crop", "B2", "C3").returncode, 0)
            self.assertEqual(self.run_look(p, "-o", t, "--lift", "--box", "10,10,50,50", "0,0,20,20").returncode, 0)
            self.assertTrue((Path(t) / "lift_box_0,0,20,20.png".replace(",", "_")).exists())
            checks = [f"how many = {i}?=0,0,50,50" for i in range(7)]
            r = self.run_look(p, "-o", t, "--check", *checks)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(len(list(Path(t).glob("check_*.jpg"))), 2)

    def test_bad_input_gives_a_message(self):
        with tempfile.TemporaryDirectory() as t:
            p = Path(t) / "a.png"
            Image.new("RGB", (50, 50)).save(p)
            for args in ((p, "-o", t, "--crop", "Z9"), (p, "-o", t, "--box", "50,50,10,10"), (p, "-o", t, "--box", "x"), (p, "-o", t, "--check", "no box"), (__file__, "-o", t)):
                r = self.run_look(*args)
                self.assertNotEqual(r.returncode, 0)
                self.assertNotIn("Traceback", r.stderr)


if __name__ == "__main__":
    unittest.main()
