"""Closed purification archive rank vs operational hybrid memory, exact stabilizer ranks."""
import numpy as np
import json
from pathlib import Path
from collections import Counter
from hybrid_schedule import cut
from finitefield import sample,meet_zero
def describe(L,n):
    records=[]
    for k in range(n+1):
        d=cut(L,k);a=2*k-len(meet_zero(L,list(range(4*k,4*n))))
        r=(4*k+d['m'])//2-len(d['past'])
        assert r==a-d['e']
        assert r>=d['c'] # classical correlation flags must be mixed in canonical past state
        records.append(dict(k=k,prefix_rank_exponent=a,live_quantum_exponent=d['e'],live_classical_exponent=d['c'],archive_exponent=r,unconditional_purifier_R=qpow(a),canonical_archive_R=qpow(r)))
    return records
def qpow(x):return 3**x
def main():
    rng=np.random.default_rng(348);tests=0;maxr=0;fall=0
    for n,N in [(2,80),(3,80),(4,70),(5,60),(6,50),(8,15)]:
        for _ in range(N):
            R=describe(sample(n,rng),n);tests+=len(R)
            maxr=max(maxr,max(r['archive_exponent']for r in R))
            fall+=sum(b['archive_exponent']<a['archive_exponent']for a,b in zip(R,R[1:]))
    # Extreme examples: normalized depolarizing Choi has no stabilizers,
    # unitary identity Bell factors have two per slot.
    models={}
    for n in (2,4,8):
        empty=np.zeros((0,4*n),int);identity=np.zeros((2*n,4*n),int)
        for i in range(n):identity[2*i,4*i:4*i+4]=[1,0,1,0];identity[2*i+1,4*i:4*i+4]=[0,1,0,-1]
        models[str(n)]=dict(depolarizing=describe(empty,n),identity=describe(identity,n))
    out=dict(checks=tests,maximum_archive_exponent=maxr,observed_decrease_count=fall,models=models,scope="Archive lower bound for pure global implementation of the specified canonical live hybrid memory state. No theorem of optimal incremental irreversible erasure cost or general archive monotonicity.")
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(tests,maxr,fall)
if __name__=='__main__':main()
