from math import gcd
# Independent check of the three nontrivial branches of the root scan.
# For a p-integral sum H_r with v_p(H_r)>=2, compute all children modulo p^3
# with H_r modulo p^5 and a direct three-term expansion of complete blocks.
for p,rs in ((7,(3,)),(16843,(8421,16842))):
    M=p**3; big=p**5
    sums=[sum(pow(b,-s,M) for b in range(1,p))%M for s in (2,3,4)]
    for r in rs:
        H=sum(pow(j,-2,big) for j in range(1,r+1))%big
        assert H%(p*p)==0 and H%M!=0
        S0=r; S1=r*(r-1)//2; S2=r*(r-1)*(2*r-1)//6
        U=(S0*sums[0]-2*p*S1*sums[1]+3*p*p*S2*sums[2])%M
        R=(H//(p*p)+U)%M
        v2=[]; v3=[]
        for j in range(p):
            if j: R=(R+pow(p*r+j,-2,M))%M
            if R%(p*p)==0:v2.append(j)
            if R%M==0:v3.append(j)
        print(p,r,'children',p,'v>=2',v2,'v>=3',v3)
        assert not v2 and not v3
