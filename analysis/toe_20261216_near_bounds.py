"""Tail and rounding audit for all native regular adjacent cross entries."""
from toe_20261216_eighth import graph,P
from fractions import Fraction as F
from itertools import combinations
import numpy as np,json
def gaps():
    E,M,A,L=graph()
    V={i for i in range(80) if len(A[i])==4}
    S=[{j for a,j in t} for t in A];N=[{a for a,j in t} for t in A]
    C=[int.from_bytes(x,'little') for x in np.packbits(L.T!=0,axis=1)]
    def basis(ids):
        u=[0]
        for e in ids:u+=[x^C[e] for x in u]
        return set(u)
    g=10000;max3=max4=0
    for v,w in E:
        if v not in V or w not in V:continue
        outer=S[v]^S[w]
        H=basis(outer)
        assert len(H)==32
        for j in set(range(160))-M-outer:
            T=H|{x^C[j] for x in H}
            assert len(T)==(32 if j in S[v]&S[w] else 64)
            g=min(g,min(x.bit_count() for x in T if x))
        ext=(N[v]|N[w])-{v,w};low=ext-V
        max3=max(max3,len(low))
        for a in ext:
            T=basis(S[v]|S[w]|S[a])
            assert len(T)==2**(len(S[v]|S[w]|S[a])-3)
            g=min(g,min(x.bit_count() for x in T if x))
        max4=max(max4,len(low)*(len(low)-1)//2)
        for a,b in combinations(low,2):
            T=basis(S[v]^S[w]^S[a]^S[b])
            assert len(T)==128
            g=min(g,min(x.bit_count() for x in T if x))
    return g,max3,max4
def audit():
    g,m3,m4=gaps()
    assert (g,m3,m4)==(46,3,3)
    d=json.loads((P/'toe_20261216_near_results.json').read_text())
    K=d['K'];assert K==24
    Z=F(10,3)
    def H(p):return 2+F(2,2**p)+F(2,(p-1)*2**(p-1))
    def T(p,k):return F(2,(p-1)*k**(p-1))
    # For |h| <= K/2, a two-slot split with a slot beyond K.
    U=8*T(4,K)
    # Triple with an excluded slot. Sum remaining two by convolution.
    W=3*4*2*Z*T(4,K)
    b={};a={}
    b['extra']=F(151,2)*(T(10,K)*H(4)+H(10)*T(4,K))
    a['extra']=F(151,2)*H(10)*H(4)
    b['triple']=T(8,12)*Z**2+H(8)*W
    a['triple']=H(8)*Z**2
    b['two_doubles']=F(15,4)*(T(6,12)*Z**2+2*U*F(5,3)*H(6))
    a['two_doubles']=F(15,4)*H(6)*Z**2
    # Unequal potentials on a regular adjacent pair.
    b['unequal']=F(7,2)*(2*H(5)*T(5,8)*2*Z + H(5)**2*18*T(4,K))
    a['unequal']=F(7,2)*H(5)**2*2*Z
    b['three_equal']=m3*F(7,2)*(T(10,12)*Z+H(10)*U)
    a['three_equal']=m3*F(7,2)*H(10)*Z
    b['three_unequal']=m3*(T(4,12)*H(8)+T(8,12)*H(4)+T(5,12)*H(7)+T(7,12)*H(5))
    a['three_unequal']=m3*2*H(4)**2
    b['isolated']=(6+m4)*T(14,K)
    a['isolated']=(6+m4)*H(14)
    factor=F(80640,g**7)
    tail=sum(b.values())*factor*F(4,(K+1)**2)
    gamma=F(200000000,2**52-200000000)
    rounding=gamma*sum(a.values())*factor
    err=tail+rounding
    rows=[]
    for e,y in d['rows']:
        v=F(y[-1]);rows.append([e,str(v-err),str(v+err)])
    floor=min(F(t[1]) for t in rows)
    print(float(floor),float(tail),float(rounding),{k:float(v) for k,v in b.items()})
    assert len(rows)==139 and floor>0
    return dict(gap=g,tail=str(tail),rounding=str(rounding),lower=str(floor),intervals=rows)
if __name__=='__main__':
    (P/'toe_20261216_near_bounds_results.json').write_text(json.dumps(audit(),separators=(',',':'))+'\n')
