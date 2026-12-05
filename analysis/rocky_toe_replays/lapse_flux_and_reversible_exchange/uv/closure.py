"""Sharp positive-unitary finite-band spatial commutator error. Exact rational weights squared."""
from fractions import Fraction as F
import json

def run(K,M):
    assert 0<=M<K
    want=lambda n:F(2*n+1,2)**2
    hard=want(K)/2
    d=max(F(K),hard/(K-M))
    pos={n:want(n) for n in range(M+1)}
    for n in range(M+1,K+1):
        pos[n]=max(F(0),pos[n-1]+2*(n-d))
    assert pos[K]==0
    def even_link(q):return pos[q if q>=0 else -q-1]
    def defect(n,link):return F(n)-(link(n)-link(n-1))/2
    assert all(defect(n,even_link)==0 for n in range(-M,M+1))
    assert max(abs(defect(n,even_link)) for n in range(-K,K+1))==d
    # Lower bounds: endpoint nonnegativity and telescoping total defect of the UV band.
    assert sum(defect(n,even_link) for n in range(M+1,K+1))==hard
    cutoff=lambda n:F(0) if n in (-K-1,K) else want(n)
    assert [defect(n,cutoff) for n in range(-K,K+1)]==[-hard]+[F(0)]*(2*K-1)+[hard]
    return dict(K=K,protected_modes_each_sign=M,hard_defect=str(hard),optimal_defect=str(d),
                suppression=float(hard/d),interior_exact=True)
for K in range(1,70):
    for M in range(K):run(K,M)
print(json.dumps([run(K,M) for K,M in [(8,4),(32,4),(32,16),(64,32),(128,64),(256,128)]],indent=2))
