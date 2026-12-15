"""Reproduce the two-generator comparison with no calls to the test oracle."""
from hashlib import sha256
from pathlib import Path
from time import perf_counter_ns
from math import gcd
import json
raw=Path("controls.json").read_bytes()
assert sha256(raw).hexdigest()=="f82ea646ea5f8ab297e81faf506a1cff564e2a81d67081b6b8f45bd9a3535f54"
def test(a,b,n,method):
    if min(a,b)<1 or n<0 or gcd(a,b)!=1:
        return 'unknown',0
    if method=='candidate':
        y=n*pow(b,-1,a)%a
        assert 0<=y<a and (n-b*y)%a==0
        return ('proof' if y*b<=n else 'refutation'),1
    lim=min(64,n//b+1)
    for y in range(lim):
        if (n-b*y)%a==0:
            return 'proof',y+1
    return ('refutation' if lim>n//b else 'unknown'),lim
records=[]
for a,b,n,answer in json.loads(raw):
    record={'id':f'{a}_{b}_{n}', 'expected':answer}
    for key in ('baseline','candidate'):
        t=perf_counter_ns()
        actual,checks=test(a,b,n,key)
        dt=perf_counter_ns()-t
        assert checks<=64 and dt<10**9
        record[key]=actual
        record[key+'_checks']=checks
        record[key+'_ns']=dt
    records.append(record)
print(json.dumps(records,indent=2))
