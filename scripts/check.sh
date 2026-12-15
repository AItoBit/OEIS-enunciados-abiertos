#!/usr/bin/env bash
# Run in the repository root with elan, git, and Python 3 installed.
set -euo pipefail
upstream=91804c04e56b45f7b1a8c398737b9df77a3118d8
if [ ! -d .upstream/.git ]; then
  git init -q .upstream
  git -C .upstream remote add origin https://github.com/google-deepmind/formal-conjectures.git
fi
if ! git -C .upstream cat-file -e "$upstream^{commit}" 2>/dev/null; then
  git -C .upstream fetch --depth 1 origin "$upstream"
fi
git -C .upstream checkout --quiet --detach "$upstream"
git -C .upstream diff --exit-code HEAD --
cmp lean-toolchain .upstream/lean-toolchain
root="$PWD"
cd .upstream
lake env lean --version
lake exe cache get
lake --wfail build 'FormalConjectures.OEIS.«228425»' 'FormalConjectures.OEIS.«157237»' \
  'FormalConjectures.OEIS.«34693»' 'FormalConjectures.OEIS.«3022»' \
  'FormalConjectures.OEIS.«153330»' 'FormalConjectures.OEIS.«120424»' 'FormalConjectures.OEIS.«245211»' 'FormalConjectures.OEIS.«245212»' \
  'FormalConjectures.OEIS.«63880»' 'FormalConjectures.OEIS.«224»' \
  'FormalConjectures.OEIS.«237348»' 'FormalConjectures.OEIS.«261876»'
failed=0
for proof in "$root"/Proofs/*.lean; do
  sha256sum "$proof"
  lake env lean -DwarningAsError=true "$proof" | tee "$root/audit.log" || { failed=1; continue; }
  python3 "$root/scripts/audit.py" "$proof" "$root/audit.log" || failed=1
done
target=FormalConjectures/OEIS/157237.lean
trap 'git restore -- "$target"' EXIT
cp "$root/upstream/157237.lean" "$target"
lake --wfail build 'FormalConjectures.OEIS.«157237»'
printf 'import FormalConjectures.OEIS.«157237»\n\n/-! Check the transitive axioms of the revised statement. -/\n\n#print axioms OeisA157237.conjecture\n' > "$root/Check.lean"
lake env lean "$root/Check.lean" | tee "$root/audit.log"
python3 "$root/scripts/audit.py" "$root/Check.lean" "$root/audit.log"
rm "$root/Check.lean"
exit "$failed"
