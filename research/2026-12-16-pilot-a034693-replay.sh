#!/usr/bin/env bash
# Independent, narrowly scoped replay of rows 27 and 28.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
pin=8fdab98dc4d029b5aff9037d9cd1978e91b245f5
git init -q "$tmp/source"
git -C "$tmp/source" remote add origin https://github.com/AItoBit/formal-conjectures.git
git -C "$tmp/source" fetch --depth 1 --filter=blob:none origin "$pin"
git -C "$tmp/source" sparse-checkout set OEISCompanion/Batch04
git -C "$tmp/source" checkout --detach "$pin"
cd "$tmp/source/OEISCompanion/Batch04"
sha256sum -c <<'HASHES'
14d2148726158599dccd36d9f72b243110b5e5d1bf4d5d86ee36d6faa9589bcd  Greathouse.lean
7b7efbd44533214de5d04a3719919e4b485955436e6648b46e96da7b11e517c4  OEIS.lean
ded8a0223779766f85cd55f8dcc678b64e273e0bcf8a6b83a3beff19d8096612  LongGapsBetweenPrimes.lean
HASHES
# Exact frozen sequence definition and target propositions (not the placeholder proofs).
python3 - "$root/snapshot/FormalConjectures/OEIS/34693.lean" <<'PY'
import pathlib, re, sys
frozen = pathlib.Path(sys.argv[1]).read_text()
proof = pathlib.Path('Greathouse.lean').read_text()
defs = pathlib.Path('OEIS.lean').read_text().split('namespace OeisA34693',1)[1]
definition = 'noncomputable def a (n : ℕ) : ℕ := Nat.nth (fun k ↦ (k * n + 1).Prime) 0'
assert definition in frozen and definition in defs
expected = {
    'a_isBigO': '(fun n ↦ (a n : ℝ)) =O[atTop] (fun n ↦ Real.log n * Real.log (Real.log n))',
    'a_unbounded': '¬BddAbove (Set.range fun n ↦ a n / (Real.log n * Real.log (Real.log n)))',
}
for name, typ in expected.items():
    assert f'theorem {name} : {typ} := by' in frozen, name
for path in ('OEIS.lean', 'LongGapsBetweenPrimes.lean', 'Greathouse.lean'):
    s = pathlib.Path(path).read_text()
    # Scan commands, ignoring simple comments; transitive kernel audit below is decisive.
    s = re.sub(r'/-.*?-/', '', s, flags=re.S)
    s = re.sub(r'--[^\n]*', '', s)
    assert not re.search(r'\b(sorry|admit|native_decide|axiom)\b', s), path
print('Frozen sequence and both proposition texts match; source scan passed.')
PY
lake env lean --version
lake exe cache get
out="$tmp/olean"
mkdir "$out"
export out
for module in OEIS LongGapsBetweenPrimes Greathouse; do
  lake env bash -c 'export LEAN_PATH="$1:$LEAN_PATH"
    lean -j1 -DElab.async=false -DwarningAsError=true -o "$1/$2.olean" "$2.lean"' _ "$out" "$module" | tee "$out/$module.log"
done
cat > PilotAudit.lean <<'LEAN'
import Greathouse
open Filter
namespace OeisA34693
theorem pilot_row27 :
    ¬ ((fun n ↦ (a n : ℝ)) =O[atTop] (fun n ↦ Real.log n * Real.log (Real.log n))) :=
  not_a_isBigO
theorem pilot_row28 :
    ¬BddAbove (Set.range fun n ↦ a n / (Real.log n * Real.log (Real.log n))) :=
  a_unbounded
end OeisA34693
#print axioms OeisA34693.pilot_row27
#print axioms OeisA34693.pilot_row28
LEAN
lake env bash -c 'export LEAN_PATH="$1:$LEAN_PATH"
  lean -j1 -DElab.async=false -DwarningAsError=true PilotAudit.lean' _ "$out" | tee "$out/PilotAudit.log"
python3 - "$out/PilotAudit.log" <<'PY'
import pathlib, re, sys
log = pathlib.Path(sys.argv[1]).read_text()
allowed = {'propext','Classical.choice','Quot.sound'}
for row in (27,28):
    name = f'OeisA34693.pilot_row{row}'
    m = re.search(r"'" + re.escape(name) + r"' depends on axioms: \[([^\]]*)\]",log)
    assert m, name
    axioms = {x.strip() for x in m[1].split(',') if x.strip()}
    assert axioms <= allowed, (name,axioms)
    print(f'PASS exact row {row}: {sorted(axioms)}')
PY
