"""Require a successful axiom report for each named check in a Lean file."""
import pathlib
import re
import sys

source, log = (pathlib.Path(p).read_text() for p in sys.argv[1:])
allowed = {"Classical.choice", "propext", "Quot.sound"}
names = re.findall(r"^#print axioms (\S+)", source, re.M)
if not names or re.search(r"\b(sorry|sorryAx|axiom|admit|unsafe|native_decide)\b", source):
    sys.exit("Missing checks or prohibited token in proof")
for name in names:
    prefix = "'" + re.escape(name) + "' "
    if re.search(prefix + r"does not depend on any axioms", log):
        continue
    match = re.search(prefix + r"depends on axioms:\s*\[([^\]]*)\]", log)
    if not match or set(re.findall(r"[^,\s]+", match[1])) - allowed:
        sys.exit("Check the axiom report for " + name)
