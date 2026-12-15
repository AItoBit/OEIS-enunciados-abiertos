"""Reassemble the exact A234360.3 proof from OMA PR 3802 in seven Lean compilation units.

Run from the root of formal-conjectures with the external source path as argument.
The only edits to existing Lean declarations remove private at module boundaries.
"""
from pathlib import Path
import re, sys, hashlib
sha = "b3f30ca5723499e6e1ddd4c3bae15f499b64719844e35bb0a7b38876bd8be82e"
raw = Path(sys.argv[1]).read_bytes()
if hashlib.sha256(raw).hexdigest() != sha:
    raise SystemExit("Unexpected external source digest")
s = raw.decode("utf8")
groups = [[14,5,21,26,33,38,45,50], [2,15,19,17,36,34,43,48],
          [7,16,20,30,25,42,44,46,47,49], [12,3,1,27,35,41,40],
          [9,11,18,24,29,39], [10,8,13,22,31,32], [4,6,23,0,28,37]]
assert sorted(sum(groups, [])) == list(range(51))
p = s.index("private def w0 ")
q = s.index("private theorem part0 ")
r = s.index("private theorem wholeInterval ")
def expose(t):
    return re.sub(r"^private (def|lemma|theorem) ", r"\1 ", t, flags=re.M)
def blocks(pattern, text):
    positions=[m.start() for m in re.finditer(pattern,text,re.M)] + [len(text)]
    assert positions[0] == 0
    return [text[i:j] for i,j in zip(positions,positions[1:])]
w = blocks(r"^private def (?:w|mid)\d+ ",s[p:q])
parts = blocks(r"^private theorem part\d+ ",s[q:r])
assert len(w)==1018 and len(parts)==51
assert s[:p]+''.join(w)+''.join(parts)+s[r:]==s
licence=s[s.index('/-\nMIT License'):s.index('namespace Sun7588')]
Path("SunProofBase.lean").write_text(expose(s[:p])+"\nend Sun7588\n")
used=[]
for j, group in enumerate(groups):
    v="import SunProofBase\n\n"+licence+"namespace Sun7588\n\n"
    for i in sorted(group):
        ids=[int(x) for x in re.findall(r"\b(?:ok|at)(\d+)\b",parts[i])]
        used.extend(ids)
        v+=''.join(w[z] for z in ids)+expose(parts[i])
    Path(f"Interval{j}.lean").write_text(v+"\nend Sun7588\n")
assert sorted(used)==list(range(1018))
imports=''.join(f'import Interval{i}\n' for i in range(len(groups)))
tail = "\n\ntheorem Replay.check276 : ¬ (type_of% @OeisA234360.conjecture_3) := @OMA.disproof\n"
tail += "#print axioms Replay.check276\n"
Path("Reassemble.lean").write_text(imports+'\n'+licence+'namespace Sun7588\n\n'+s[r:]+tail)
print("Repartitioned",sha,"into",len(groups),"modules for 51 intervals and",len(used),"certificate blocks.")
