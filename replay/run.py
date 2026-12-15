"""Replay cited third-party results against the original, unmodified problem modules.

Run in .upstream at the snapshot commit. A successful workflow means the
audit finished. Each RESULT record has its own outcome.
"""
import os
from hashlib import sha256
from pathlib import Path
import csv
import re
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
rows = list(csv.DictReader((root / "snapshot/indice-completo.csv").open(encoding="utf-8-sig")))
targets = [line.split() for line in (root / "replay/targets.tsv").read_text().splitlines()]
modules = set()
assert len(set(map(tuple, targets))) == len(targets) == 27
if "GROUP" in os.environ:
    group = os.environ["GROUP"]
    if group.startswith("rows="):
        selection = set(group[5:].split(","))
        targets = [pair for pair in targets if pair[0] in selection]
        assert selection == {pair[0] for pair in targets}
    else:
        targets = targets[int(group)::4]
for number, name in targets:
    row = rows[int(number) - 1]
    assert name == row["declaracion_lean"] and re.fullmatch(r'OeisA\d+\.[\w.]+', name)
    path = Path(row["archivo_lean"])
    assert path.read_bytes() == (root / "snapshot" / path).read_bytes(), path
    modules.add(f'FormalConjectures.OEIS.«{path.stem}»')
if "--build" in sys.argv:
    sys.exit(subprocess.call(["lake", "build", *sorted(modules)]))


def check(number, name):
    path = root / ".oma/proofs" / (name + ".lean")
    if not path.is_file() or path.is_symlink():
        return "MISSING"
    source = path.read_text()
    digest = sha256(path.read_bytes()).hexdigest()
    # Restrict the input surface. Do not execute third-party scripts or
    # run native evaluation, custom elaborators or commands doing IO.
    # Two certificate headers explicitly say they do not use the tactic.
    # Ignore only that exact sentence for screening. The Lean input is untouched.
    screened = source.replace(
        "All finite checks are verified inside the Lean 4 kernel by pure `rfl` without `native_decide`:","")
    bad = re.search(r'\b(unsafe|native_decide|run_tac|run_cmd|elab|macro|IO|extern|implemented_by|'
                    r'initialize|builtin_initialize|evalTactic|ofReduceBool|trustCompiler)\b|'
                    r'#(?:eval|execute|load|print\s+axioms)\b|^\s*(?:axiom|opaque)\s', screened, re.M)
    if bad:
        return "REVIEW " + digest + " " + bad.group(0).strip()
    match = re.search(r'\b(?:theorem|lemma)\s+OMA\.(solution|disproof)\b', source)
    if not match:
        return "REVIEW " + digest + " unrecognized proof name"
    kind = match[1]
    target = ("¬ " if kind == "disproof" else "") + f"(type_of% @{name})"
    source += f"\n\ntheorem Replay.check{number} : {target} := @OMA.{kind}\n"
    source += f"#print axioms Replay.check{number}\n"
    with tempfile.TemporaryDirectory() as folder:
        proof = Path(folder) / "Replay.lean"
        proof.write_text(source)
        try:
            run = subprocess.run(["lean", "-j4", str(proof)], capture_output=True,
                                 timeout=1800 if os.getenv("GROUP","").startswith("rows=") else 240, encoding="utf-8", errors="replace")
        except subprocess.TimeoutExpired:
            return f"TIMEOUT {digest}"
    output = run.stdout + "\n" + run.stderr
    if run.returncode:
        messages = [line for line in output.splitlines() if 'error' in line.lower()]
        return f"ERROR {digest} {run.returncode} " + " ".join((messages or output.splitlines())[:2])[:300]
    prefix = f"'Replay.check{number}' "
    report = re.search(prefix + r"depends on axioms:\s*\[([^\]]*)\]", output)
    if not report and prefix + "does not depend on any axioms" not in output:
        return "NO_REPORT " + digest
    axioms = set(re.findall(r"[^,\s]+", report[1])) if report else set()
    status = "REJECT" if axioms - {"Classical.choice", "propext", "Quot.sound"} else kind.upper()
    return f"{status} {digest} " + ",".join(sorted(axioms))


for number, name in targets:
    print("Checking", number, name, flush=True)
    print("RESULT", number, name, check(number, name), flush=True)
