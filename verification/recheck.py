"""Recompute the finite observations linked by progress.csv, without changing any record.

Usage from the project root: python3 verification/recheck.py
Requires SymPy, mpmath, a C++20 compiler, OpenMP and GMP. Runtime is hardware dependent.
"""
import csv
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import os
import subprocess
import sys
import tempfile

root=Path(__file__).resolve().parents[1]
src=root/"certificates"
here=root/"verification"
cpp={"probe_xor.cpp":["-fsanitize=undefined"],"square_search.cpp":[],
     "verify_234360.cpp":["-fopenmp","-lgmpxx","-lgmp"]}
scripts={
    "check_large.py","finite_scan.py","audit_middle.py","finite_small.py",
    "additional.py","boundary.py","further.py","companion.py","cycles.py",
    "power_gap.py","score.py","verify_114137.py","verify_157237.py",
    "check_polygonal_obstruction.py","polygonal_pairs.py","verify_261876.py"
}
def run(name):
    env=dict(os.environ,OMP_NUM_THREADS="4",PYTHONDONTWRITEBYTECODE="1")
    with tempfile.TemporaryDirectory() as work:
        if name in cpp:
            dest=str(Path(work)/"test")
            subprocess.run(["c++","-std=c++20","-O3",name,"-o",dest]+cpp[name],
                           cwd=src,env=env,check=True)
            cmd=[dest]
            if name=="verify_234360.cpp":
                cmd+=["4","1","3"]
        else:
            assert name in scripts
            cmd=[sys.executable,"-B",name]
            if name=="polygonal_pairs.py":
                cmd.append(str(root/"snapshot/FormalConjectures/OEIS/228425.lean"))
        data=subprocess.check_output(cmd,cwd=src,env=env,text=True)
    file=files[name]
    if file.name=="individual.txt":
        number=groups[name][0]
        data="".join(f"{number} {line}\n" for line in data.splitlines())
        want="".join(l for l in file.read_text().splitlines(True) if l.startswith(f"{number} "))
    else:
        want=file.read_text()
    if data!=want:
        import difflib
        diff=list(difflib.unified_diff(want.splitlines(),data.splitlines(),n=0))
        raise ValueError(f"{name} differs from {file.name}: {str(diff)[:500]}")
    return name,len(groups[name]),sha256(data.encode()).hexdigest()

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required.")
    groups=defaultdict(list)
    files={}
    with (root/"progress.csv").open() as f:
        for i,row in enumerate(csv.DictReader(f),1):
            assert row["row"]==str(i)
            name=row["calculation"].split("/")[-1]
            rel=row["output"].split("/blob/main/")[1].split("#")[0]
            filename=root/rel
            assert filename.parent in (src,here)
            assert files.setdefault(name,filename)==filename
            groups[name].append(i)
    assert i==371 and set(groups)==scripts|set(cpp)
    print("Script | linked declarations | SHA-256 of reproduced output")
    with ThreadPoolExecutor(max_workers=4) as pool:
        for result in pool.map(run,["verify_234360.cpp"]+sorted(set(groups)-{"verify_234360.cpp"})):
            print(*result,sep=" | ",flush=True)
    print(f"{len(groups)} programs matched the finite records for {i} declarations.")
