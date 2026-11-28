"""Template entry program for make.fun one-line bounties.

Reads the entry line from entry.txt next to this script and writes it
to /output/entry.txt (falling back to ./output when /output is absent).
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path("/output")
if not OUT.is_dir():
    OUT = HERE / "output"

line = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "entry.txt").write_text(line + "\n", encoding="utf-8")
print("wrote", len(line), "chars to", OUT / "entry.txt")
