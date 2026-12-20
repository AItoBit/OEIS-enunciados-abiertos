"""Audit ledger coverage, links, SHA-256 digests and classification against raw reports."""
from pathlib import Path
import json
import csv
import hashlib
import re
from collections import Counter

root=Path(__file__).resolve().parents[1]
def read(path):
    return (root/path).read_text(encoding="utf-8-sig")
def table(path,delimiter=","):
    with (root/path).open(encoding="utf-8-sig") as file:
        return list(csv.DictReader(file,delimiter=delimiter))
def digest(path):
    return hashlib.sha256((root/path).read_bytes()).hexdigest()

if not __debug__:
    raise SystemExit("Assertions required.")
source=table("snapshot/indice-completo.csv")
rows=table("progress.csv")
assert len(rows)==len(source)==len(set(r['declaration'] for r in rows))==371
assert len(set(s['archivo_lean'] for s in source))==228
# Verify the joined run without repeating the expensive computations.
finite=read("verification/finite-recheck.txt").splitlines()
assert finite[0]=="Script | linked declarations | SHA-256 of reproduced output"
assert finite[-1]=="19 programs matched the finite records for 371 declarations."
assert len(finite)==21
by_script={}
for row in rows:
    script=row["calculation"].rsplit("/",1)[1]
    by_script.setdefault(script,[]).append(row)
assert len(by_script)==19
for line in finite[1:-1]:
    name,count,expected_hash=line.split(" | ")
    linked=by_script.pop(name)
    assert len(linked)==int(count)>0
    file,={r["output"].split("/blob/main/")[1].split("#")[0] for r in linked}
    if file=="verification/individual.txt":
        r,=linked
        data="".join(s for s in read(file).splitlines(keepends=True)
                     if s.startswith(r["row"]+" "))
        assert data and hashlib.sha256(data.encode()).hexdigest()==expected_hash,name
    else:
        assert digest(file)==expected_hash,name
assert not by_script
print("19 finite output digests match the records linked from all 371 entries.")
ledger=read("PROGRESS.md").splitlines()
entry=[l for l in ledger if re.match(r'^\| \d+ \| ',l)]
assert len(entry)==371
report=read("verification/lean.txt")
proofs=sorted((root/'Proofs').glob('*.lean'))
for proof in proofs:
    assert digest(proof)+'  Proofs/'+proof.name in report, proof.name
    assert not re.search(r'\b(axiom|admit|sorry|sorryAx|native_decide|unsafe|ofReduceBool|trustCompiler)\b|decide\s*\+native', proof.read_text())
    assert re.search(r'^#print axioms ',proof.read_text(),re.M),proof.name
    for name in re.findall(r"^#print axioms (\S+)",proof.read_text(),re.M):
        assert "'"+name+"' depends on axioms:" in report,name
for axioms in re.findall(r"depends on axioms: \[(.*?)\]",report):
    assert set(axioms.split(", "))<= {"propext","Classical.choice","Quot.sound"}
extra=json.loads(read("replay/row276.json"))
assert extra["target"]==rows[275]["declaration"]=="OeisA234360.conjecture_3"
assert extra["sha256"] in read("replay/partition.py")
assert len(extra["jobs"])==8 and all(j["outcome"]=="success" for j in extra["jobs"])
assert {j["name"] for j in extra["jobs"]}=={"assemble"}|{f"intervals ({i})" for i in range(7)}
assert extra["axioms"].startswith("'Replay.check276' depends on axioms:")
assert set(extra["axioms"].split("[")[-1].rstrip("]").split(", "))=={"propext","Quot.sound","Classical.choice"}
assert rows[275]["replay"]=="DISPROOF"
jobs=extra["jobs"]
artifacts=sorted(line for j in jobs if j["name"]!="assemble" for line in j["objects"])
assembled=sorted(next(j["objects"] for j in jobs if j["name"]=="assemble"))
assert artifacts==assembled and len(assembled)==7
assert all(re.fullmatch(r"[a-f0-9]{64}  Interval[0-6]\.olean",line) for line in artifacts)
assert len({line.split()[1] for line in artifacts})==7
assert len(extra["inputs"])==9
assert extra["external"]==rows[275]["external_lean"]
assert extra["sha256"] in read("replay/Row276.md")
expected={147:"Verified refutation",276:"Verified refutation"}
if (root/'replay/results.tsv').is_file():
    results=table('replay/results.tsv','\t')
    assert len(results)==len(set(x['row'] for x in results))==27
    for result in results:
        i=int(result['row'])
        assert rows[i-1]['declaration']==result['declaration']
        assert result['status']==rows[i-1]['replay']
        if result['status'] in ('SOLUTION','DISPROOF'):
            assert re.fullmatch('[a-f0-9]{64}',result['sha256'])
            assert set(result['detail'].split(','))<={'Classical.choice','propext','Quot.sound'}
            value='Verified proof' if result['status']=='SOLUTION' else 'Verified refutation'
            assert expected.setdefault(i,value)==value
# Separate exact replays added after the historical 28-result audit.
historical_expected=dict(expected)
independent=json.loads(read("replay/independent-exact.json"))
assert len(independent)==len({r["row"] for r in independent})==3
for record in independent:
    i=record["row"]
    row=rows[i-1]
    assert i not in expected and row["declaration"]==record["declaration"]
    assert row["replay"]==record["replay"] and row["status"]==record["status"]
    assert record["status"]==("Verified proof" if record["replay"]=="SOLUTION" else "Verified refutation")
    assert record["replay"] in ("SOLUTION","DISPROOF") and record["conclusion"]=="success"
    data=(root/record["local"]).read_bytes()
    blob=hashlib.sha1(b"blob "+str(len(data)).encode()+b"\x00"+data).hexdigest()
    assert blob==record["git_blob"],i
    match=re.search(r"'"+re.escape(record["wrapper"])+r"' depends on axioms: \[(.*?)\]$",record["audit"])
    assert match and set(match[1].split(", "))<={"propext","Classical.choice","Quot.sound"},i
    assert "PASS exact " in record["pass"] and record["run"].isdigit() and record["job"].isdigit()
    expected[i]=record["status"]

for i,(s,r,md) in enumerate(zip(source,rows,entry),1):
    assert int(r['row'])==i and md.startswith(f"| {i} | ")
    assert (s['oeis'],s['declaracion_lean'],s['fuente_lean'])==(r['oeis'],r['declaration'],r['source'])
    assert r['note'] and r['declaration'] in md and r['status'] in md
    path='snapshot/'+s['archivo_lean']
    line=int(s['linea'])
    decl=read(path).splitlines()[line-1]
    assert 'theorem' in decl and r['declaration'].split('.')[-1] in decl
    assert f'({path}#L{line})' in md
    if i in expected or r['status'].startswith('Verified'):
        assert expected.get(i)==r['status'],i
    assert r['calculation'] and r['output'] and '#L' in r['output']
    file,where=r['output'].split('/blob/main/')[1].split('#')
    bounds=[int(v[1:]) for v in where.split('-')]
    assert 1<=bounds[0]<=bounds[-1]<=len(read(file).splitlines()),i
    assert '[Output]('+file+'#'+where+')' in md,i
    for link in ['reference','calculation','lean']:
        if r[link]:
            assert (root/r[link].split('/blob/main/')[1]).is_file(),(i,link)
for doc in root.rglob('*.md'):
    if 'snapshot' in doc.parts or any(p.startswith('.') for p in doc.relative_to(root).parts):
        continue
    for href in re.findall(r'\]\(([^ )]+)\)',doc.read_text()):
        if href.startswith(('https://','http://','#')): continue
        assert (doc.parent/href.split('#')[0]).exists(),(doc,href)
print('371 distinct declarations in 228 modules. Statement links and proof digests checked.')
print(dict(Counter(r['status'] for r in rows)))
if (root/'replay/results.tsv').is_file():
    source_map=dict(line.split() for line in read('replay/targets.tsv').splitlines())
    records=read('replay/compiler-records.txt').splitlines()
    assert len(records)==len(source_map)==len(results)
    for item,line in zip(results,records):
        assert source_map[item['row']]==item['declaration']
        assert line.split()==['RESULT',item['row'],item['declaration'],item['status'],item['sha256']]+item['detail'].split()
        assert ('/runs/'+item['run']+'/job/'+item['job']) in read('replay/README.md')
    assert Counter(item['status'] for item in results)=={'SOLUTION':18,'DISPROOF':9}
    assert len(historical_expected)==28 and len(expected)==31
    print('31 complete results: 28 historical and 3 independent exact replays.')

# Check the two size-bound records and the support of the interval calculation.
def terminal_counts(filename):
    lines=read("certificates/"+filename).splitlines()
    assert lines[-1]==f"Only primitive core up to {10**30}: 108."
    assert len(lines)==14
    counts=[]
    for i,line in enumerate(lines[:-1],1):
        m=re.fullmatch(rf"{i} odd primes, (\d+) prefixes, (\d+) terminal tests\.",line)
        assert m and int(m[1])>0
        counts.append(int(m[2]))
    return counts

terminals=terminal_counts("core_bound.txt")
assert terminals==terminal_counts("core_formula.txt") and sum(terminals)==1771606
boxes=read("certificates/adaptive_63880.txt").splitlines()
assert boxes[0]=="Positive control recovered 108." and boxes[-1]=="All indicated cases excluded."
coverage=[tuple(map(int,s.split(" | "))) for s in boxes[2:-1]]
assert [(a,r) for a,r,_,_,_ in coverage]==(
    [(0,r) for r in range(1,6)]+[(a,3) for a in range(2,12)]+[(2,4),(3,4)])
assert all(n>0 and splits>=0 and candidates>=0 for _,_,n,splits,candidates in coverage)
assert 4096*2731**8==12674579186977095086774497447936
print("A063880 coverage and terminal test counts agree.")

small=read("verification/small-core.txt")
for path in ["replay/SmallCore.lean.in","replay/small_core.py",
             "Proofs/PrimitiveReduction.lean",".github/workflows/small-core.yml"]:
    assert digest(path)+"  "+path in small,path
assert "A063880 restricted results passed." in small
assert "99625805de50deaeb2db791b7e503133364a9d5cc2c44e0ab3fe75edf3f01907 SmallCore.lean" in small
assert rows[47]["status"]==rows[48]["status"]=="Partial result"
for name in ["Replay.primitive_small","Replay.congruence_small"]:
    assert f"#print axioms {name}" in read("replay/SmallCore.lean.in")
    assert f"'{name}' depends on axioms: [propext, Classical.choice, Quot.sound]" in small
assert read("certificates/cross_63880.txt").splitlines()[-1]=="Odd support of size 5 excluded in 35653045 calls."
print("The two restricted A063880 reports and source hashes match.")
