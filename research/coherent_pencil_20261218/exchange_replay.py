"""Independent replay on reflection colors with an auxiliary cap at each end."""
import json
from pathlib import Path
import numpy as np
from eta_flags import build
from marked_peres import reduce_rows
from logical_lift import data

def read(n):return json.loads(Path(__file__).with_name(n+'.json').read_text())
def main():
    d=read('exchange_compile')
    D=np.array(d['darboux'])
    points=read('flag_register')['register']
    r=build()[-1]
    def replay(v,word):
        alt=(-1)**np.arange(12)
        c=np.vstack([np.zeros((1,v.shape[1]),int),v,(-alt@v)%3])
        for k in word:
            i=abs(k)-1
            for j in range(4 if i==0 else 2):
                a,b=c[i].copy(),c[i+1].copy()
                if k>0:c[i],c[i+1]=(2*a-b)%3,a
                else:c[i],c[i+1]=b,(2*b-a)%3
        assert not (((-1)**np.arange(14))@c%3).any()
        return (c[1:-1]-c[0])%3
    for block in d['compiled']:
        m=np.array(block['row'])
        u=replay(D,block['word'])
        assert np.array_equal(u[:,:6],D[:,:6]@m.T%3)
        assert np.array_equal(u[:,6:]@m%3,D[:,6:])
    # Test compatibility of the old 24 code subspaces with any single symplectic form.
    S,B,Q=data()
    cols=np.triu_indices(12,1)
    def wedge(u,v):
        a=np.outer(u,v)
        return (a-a.T)[cols]
    eq=[]
    for a in Q:
        C=np.vstack([S,a@B%3])
        eq.extend(wedge(u,v) for u in C for v in C)
    rk=len(reduce_rows(eq))
    assert rk==36
    # Pair swaps are minimal when a primitive is an arbitrary two-level transposition.
    swaps=[]
    for g in r:
        pairs=[(points[i],points[j]) for i,j in enumerate(g) if i<j]
        assert len(pairs)==96 and len(set(tuple(v) for p in pairs for v in p))==192
        swaps.append(pairs)
    print(json.dumps(dict(replayed=len(d['compiled']),alternating_rank=rk,swaps=swaps)))
if __name__=='__main__':main()
