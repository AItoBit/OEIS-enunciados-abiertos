"""Reconstruct the successful Lean inputs from a pinned, local Open Math Agents checkout."""
from hashlib import sha256
from pathlib import Path
from csv import DictReader
import re

root = Path(__file__).resolve().parents[1]
def materialize(item, source_dir, output_dir):
    name, number = item['declaration'], item['row']
    if not re.fullmatch(r'OeisA\d+\.[\w.]+',name) or not number.isdigit():
        raise ValueError("Invalid name or row")
    kind = {'SOLUTION':'solution','DISPROOF':'disproof'}[item['status']]
    path = source_dir / (name + '.lean')
    data = path.read_bytes()
    if sha256(data).hexdigest() != item['sha256']:
        raise ValueError(f'Unexpected file digest for {name}')
    target = ("¬ " if kind == "disproof" else "") + f"(type_of% @{name})"
    source = data.decode('utf-8')
    source += f"\n\ntheorem Replay.check{number} : {target} := @OMA.{kind}\n"
    source += f"#print axioms Replay.check{number}\n"
    dest = output_dir / f"Row{number}.lean"
    with dest.open('x',encoding='utf-8',newline='\n') as file:
        file.write(source)
    return dest

if __name__ == '__main__':
    source = root / '.oma/proofs'
    if not source.is_dir():
        raise SystemExit("Supply .oma/proofs at the revision in replay/README.md")
    with (root/'replay/results.tsv').open() as file:
        successes = [r for r in DictReader(file,delimiter='\t') if r['status'] in {'SOLUTION','DISPROOF'}]
    dest = root / 'Replayed'
    dest.mkdir(exist_ok=True)
    for result in successes:
        print(materialize(result,source,dest))
