"""Exhaust all sections of the logical lift and synthesize a generating set."""
import numpy as np
from itertools import product
from pathlib import Path
import json

def gates(M):
    a=M.copy()
    out=[]
    for i in range(len(a)):
        j=i+np.flatnonzero(a[i:,i])[0]
        if i!=j:
            a[[i,j]]=a[[j,i]]
            out.append(('swap',i,int(j)))
        if a[i,i]==2:
            a[i]=2*a[i]%3
            out.append(('neg',i))
        for j in range(len(a)):
            if j!=i and a[j,i]:
                k=int(a[j,i])
                a[j]=(a[j]-k*a[i])%3
                out.append(('sum',i,j,k))
    assert np.array_equal(a,np.eye(len(a)))
    a=np.eye(len(a),dtype=int)
    for op,i,*args in reversed(out):
        if op=='swap':a[[i,args[0]]]=a[[args[0],i]]
        elif op=='neg':a[i]=2*a[i]%3
        else:
            j,k=args
            a[j]=(a[j]+k*a[i])%3
    assert np.array_equal(a,M)
    return out[::-1]

def close(gens):
    queue=[np.eye(6,dtype=int)]
    seen={queue[0].tobytes()}
    for a in queue:
        for g in gens:
            b=a@g%3
            if b.tobytes() not in seen:
                seen.add(b.tobytes())
                queue.append(b)
    return seen

if __name__=='__main__':
    d=json.loads(Path(__file__).with_name('logical_lift.json').read_text())
    actions=[np.array(M,dtype=int) for p,M in d['actions']]
    gens=[]
    group=close([])
    for m in actions:
        if m.tobytes() not in group and (2*m%3).tobytes() not in group:
            gens.append(m)
            group=close(gens)
    sections=[s for s in product((1,2),repeat=len(gens))
              if len(close([i*m%3 for i,m in zip(s,gens)]))==96]
    assert len(close(gens+[2*np.eye(6,dtype=int)]))==192
    print(json.dumps(dict(sections=sections,generators=[
        dict(matrix=g.tolist(),column_gates=gates(g.T)) for g in gens])))

