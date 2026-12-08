#!/usr/bin/env python3
"""Build one self-contained KJ READ packet for any reviewer (Claude thread, subagent, Codex chat).

usage: python3 -I build_packet.py SCRIPT_READ.md OUT.md [--book BOOK.md] [--holdout]

--holdout strips every lens line tagged [H] (KJ's words from his 6 Dec 08:58+ read of
Obito E001 v6.0a and later), for the blind test against that read.
"""
import sys, hashlib, pathlib, argparse

here = pathlib.Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument("script"); ap.add_argument("out")
ap.add_argument("--book"); ap.add_argument("--holdout", action="store_true")
a = ap.parse_args()

def sha(b): return hashlib.sha256(b).hexdigest()[:8]

role = (here / "KJ_REVIEWER_ROLE.md").read_text(encoding="utf-8")
lens = (here / "KJ_LENS.md").read_text(encoding="utf-8")
def strip(t): return "\n".join(l for l in t.splitlines() if "[H]" not in l)
def untag(t): return t.replace("[H] ", "").replace(" [H]", "")
if a.holdout:
    role, lens = strip(role), strip(lens)
    lens = "(HOLDOUT LENS: KJ's notes from his 6 Dec 08:58+ read are removed.)\n\n" + lens
else:
    role, lens = untag(role), untag(lens)
script_b = pathlib.Path(a.script).read_bytes()
parts = [role, "\n\n---\n\n# ATTACHED: KJ_LENS\n\n", lens]
if a.book:
    parts += ["\n\n---\n\n# ATTACHED: SERIES BOOK (facts only)\n\n",
              pathlib.Path(a.book).read_text(encoding="utf-8")]
parts += [f"\n\n---\n\n# THE SCRIPT ({pathlib.Path(a.script).name}, sha {sha(script_b)})\n\n",
          script_b.decode("utf-8")]
out = "".join(parts)
pathlib.Path(a.out).write_text(out, encoding="utf-8")
print(f"packet {a.out}: {len(out.split())} words, script sha {sha(script_b)}, "
      f"lens {'holdout' if a.holdout else 'full'}")
