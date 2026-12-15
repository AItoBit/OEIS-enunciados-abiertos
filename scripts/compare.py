"""Compare the source snapshot with two pinned public Git revisions. No external code is run."""
import csv
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
upstream = root / ".upstream"
oma = Path(sys.argv[1])
rows = list(csv.DictReader((root / "snapshot/indice-completo.csv").open(encoding="utf-8-sig")))
assert len(rows) == len({row["declaracion_lean"] for row in rows}) == 371
paths = {row["archivo_lean"] for row in rows}
assert len(paths) == 228
for path in sorted(paths):
    if (upstream / path).read_bytes() != (root / "snapshot" / path).read_bytes():
        print("CHANGED", path)
names = set(subprocess.check_output(["git", "-C", str(oma), "ls-tree", "-r", "--name-only",
    "80923aae55844ff7b63c78eaec6ea74f63ca0f70", "proofs"], text=True).splitlines())
for index, row in enumerate(rows, 1):
    name = row["declaracion_lean"]
    if f"proofs/{name}.lean" in names:
        print("FILE_MATCH", index, name)
print("Compared", len(rows), "declarations. A filename match requires further proof review.")
