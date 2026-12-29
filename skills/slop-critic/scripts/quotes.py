#!/usr/bin/env python3
"""Search real criticism of AI pictures.   quotes.py WORDS... [--tag light] [--lang vi] [--long] [--id essay-001] [-n 12]
--masters searches the great critics instead (Diderot, Ruskin, Huysmans, Jing Hao, Saltz...), --studio Vietnamese teachers."""
import argparse, json, os, sys
from pathlib import Path

DATA = Path(os.environ.get("SLOP_CORPUS", Path(__file__).resolve().parents[3] / "corpus")) / "data"
MASTERS = DATA.parents[1] / "masters"
BUNDLED = Path(__file__).resolve().parents[1] / "data/quotes.jsonl"  # only the lines cited in the skills


def records(masters):
    files = sorted((MASTERS if masters else DATA).glob(f"{masters or ''}*.jsonl"))
    bundled = not files and BUNDLED.exists()
    if not files and not bundled:
        sys.exit(f"No corpus in {MASTERS if masters else DATA}. Set SLOP_CORPUS to the folder that contains data/.")
    for f in [BUNDLED] if bundled else files:
        for line in f.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            kind = {"master": "masters", "studio": "vi_studio"}.get(r["id"].split("-")[0])
            if not bundled or kind == masters:
                yield r


def number(value):
    return value if isinstance(value, (int, float)) else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("words", nargs="*")
    ap.add_argument("--tag", help="anatomy composition colour light line perspective texture slop soulless theft ethics effort jobs brand insult defence")
    ap.add_argument("--lang")
    ap.add_argument("--id")
    ap.add_argument("--masters", action="store_true", help="search the great critics")
    ap.add_argument("--studio", action="store_true", help="search words of Vietnamese teachers and critics")
    ap.add_argument("--long", action="store_true", help="detailed critiques first")
    ap.add_argument("-n", type=int, default=12)
    a = ap.parse_args()
    words = [w.lower() for w in a.words]
    kind = (a.id or "").split("-")[0]
    source = "masters" if a.masters or kind == "master" else "vi_studio" if a.studio or kind == "studio" else None
    hits = []
    for r in records(source):
        tags = ",".join(r.get("tags") or []).split(",")
        hay = " ".join(str(r.get(k) or "") for k in ("text", "vi", "context_vi", "critic", "target", "technique", "axis")).lower()
        if (a.id and r["id"] != a.id) or (a.tag and a.tag not in tags) or (a.lang and r["lang"] != a.lang):
            continue
        if {"threat", "slur"} & set(tags) or not all(w in hay for w in words):
            continue
        hits.append(r)
    hits.sort(key=lambda r: -(len(r["text"]) if a.long else number(r.get("heat")) * 10 + number(r.get("depth"))))
    for r in hits[: a.n]:
        text = r["text"] if a.id else " ".join(r["text"].split())[:500]
        wrong = "  [target was HUMAN-MADE, wrongly accused]" if r.get("false_accusation") else ""
        source = r.get("platform") or f"{r['critic']} ({r['year']}) on {r['target']}"
        note = f"HOW: {r['technique']}" if "technique" in r else f"VI: {str(r.get('vi') or '')[:300]}"
        print(f"[{r['id']}] {r['lang']} {source}{wrong}\n{text}\n{note}\n{r['url']}\n")
    print(f"{len(hits)} match, {min(len(hits), a.n)} shown")


if __name__ == "__main__":
    main()
