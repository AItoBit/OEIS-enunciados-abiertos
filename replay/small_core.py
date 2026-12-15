"""Reproduce the two restricted A063880 theorems from the pinned OMA files."""
from pathlib import Path
from hashlib import sha256
import re
import subprocess

root=Path(__file__).resolve().parents[1]
stem="OeisA63880.unique_primitive_108.R1"
def source(name,digest):
    data=(root/".oma"/name).read_bytes()
    if sha256(data).hexdigest()!=digest:
        raise ValueError(f"Unexpected source for {name}")
    print(digest,name,flush=True)
    return data.decode()

parent=source(f"reductions/{stem}.lean",
              "c510d10a53080716b43132736ce1cdfd2565bda8194b8f097d1af2f87245454a")
three=source(f"proofs/{stem}.H1.lean",
             "6aee3b9b4a17a8a58be5afc4fb0296d9beac6232e435e73aa570ea30bdba9130")
local=(root/"Proofs/PrimitiveReduction.lean").read_text()
adapter=(root/"replay/SmallCore.lean.in").read_text()
# Specialize PanPapag's reduction to the small-support case. The large-support
# branch now contradicts the cardinality input, so it needs no assumption.
changes=[
    ("theorem main : H1 → H2 → type_of% @OeisA63880.unique_primitive_108 := by",
     "theorem small : H1 → ∀ {n : ℕ}, IsPrimitiveTerm n → n.primeFactors.card ≤ 3 → n = 108 := by"),
    ("intro h1 h2 n hn","intro h1 n hn hc3"),
    ("exact h2 n (by omega) hn","omega")]
for before,after in changes:
    if parent.count(before)!=1:
        raise ValueError(before)
    parent=parent.replace(before,after)
# The parent definitions now precede Alewawa's proof in the same file.
text="\n".join([parent,three.split("\n",1)[1],local.split("\n",1)[1],adapter])
if re.search(r"\b(axiom|admit|sorry|sorryAx|unsafe|run_tac|run_cmd|native_decide|"
             r"ofReduceBool|trustCompiler|IO|elab|macro|implemented_by)\b|#eval",text):
    raise ValueError("Unexpected token in source")
target=Path("SmallCore.lean")
target.write_text(text)
print(sha256(target.read_bytes()).hexdigest(),target,flush=True)
run=subprocess.run(["lean","-j4",str(target)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
                   encoding="utf-8",timeout=1200)
print(run.stdout)
run.check_returncode()
for name in ["Replay.primitive_small","Replay.congruence_small"]:
    hit=re.search(re.escape(f"'{name}' depends on axioms:")+r"\s*\[([^\]]+)\]",run.stdout)
    if not hit or not set(hit[1].split(", ")) <= {"propext","Classical.choice","Quot.sound"}:
        raise ValueError(name)
print("A063880 restricted results passed.")
