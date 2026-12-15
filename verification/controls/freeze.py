"""Generate held-out arithmetic controls with exact additive reachability."""
import json
from math import gcd
from pathlib import Path
out=[]
for a,b in [(101,103),(107,113),(139,149),(127,167),(137,163)]:
    assert gcd(a,b)==1
    f=a*b-a-b
    dp=[True]
    for n in range(1,f+2):
        dp.append((a<=n and dp[n-a]) or (b<=n and dp[n-b]))
    for n in (0,b,a+b,f-2,f-1,f,f+1):
        out.append([a,b,n,'proof' if dp[n] else 'refutation'])
for a,b,n in [(0,2,12),(39,45,144),(-3,4,91),(7,8,-2)]:
    out.append([a,b,n,'unknown'])
print(json.dumps(out,indent=0))
