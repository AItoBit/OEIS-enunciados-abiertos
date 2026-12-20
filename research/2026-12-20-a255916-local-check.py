# Exact residue-set check for the nine unlisted A255916 candidate triples.
pairs=[(7,3,k) for k in (34,35,36,37,38,40,43)]+[(7,4,38),(5,3,57)]
mods=[2**10,3**6,5**4,7**3,11**3,13**2,17**2,19**2]
def vals(s,m):
    return {((s-2)*x*x-(s-4)*x)//2 % m for x in range(2*m)}
def sums(a,b,m):
    return {(x+y)%m for x in a for y in b}
for s,j,k in pairs:
    result=[]
    for m in mods:
        a,b,c=map(lambda v:vals(v,m),(s,j,k))
        r=sums(sums(a,b,m),c,m)
        result.append(len(r))
        assert len(r)==m,(s,j,k,m,len(r))
    print((s,j,k),result)
