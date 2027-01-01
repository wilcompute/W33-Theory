"""Exact in-place coherent encoding via reversible rotations from completion counts."""
from collections import Counter
from itertools import product
import numpy as np
from parent import legal

def circuit(states,n):
    gates=[]
    for v in range(n):
        prefixes=Counter(x[:v+1] for x in states)
        for p in sorted(set(a[:-1] for a in prefixes)):
            active=[u for u in range(n) if prefixes[p+(u,)]]
            rest=sum(prefixes[p+(u,)] for u in active)
            # Orthogonal rotations on root and one occupied port.
            for u in active:
                if u==v:
                    continue
                k=prefixes[p+(u,)]
                gates.append((p,v,u,np.sqrt((rest-k)/rest),np.sqrt(k/rest)))
                rest-=k
    return gates

def apply(state,gates,inverse=False):
    z=state.copy()
    for p,v,u,c,s in (reversed(gates) if inverse else gates):
        if inverse:
            s=-s
        # Suffix roots only. Other subspaces are untouched.
        a=p+(v,)+tuple(range(v+1,z.ndim))
        b=p+(u,)+tuple(range(v+1,z.ndim))
        z[a],z[b]=c*z[a]-s*z[b],s*z[a]+c*z[b]
    return z

def test():
    n=5
    E=[(0,1),(1,2),(2,3)]+[(i,4) for i in range(4)]
    old=legal(n-1,E[:3])
    new=legal(n,E)
    before=circuit(old,4)
    after=circuit(new,5)
    z=np.zeros((n,)*n)
    for x in old:
        z[x+(4,)]=1/np.sqrt(len(old))
    w=apply(apply(z,before,True),after)
    target=np.zeros_like(z)
    for x in new:
        target[x]=1/np.sqrt(len(new))
    back=apply(apply(w,after,True),before)
    assert np.allclose(w,target) and np.allclose(z,back)
    return dict(before=len(old),after=len(new),rotations=len(before)+len(after),
                forward=float(np.linalg.norm(w-target)),inverse=float(np.linalg.norm(back-z)))
if __name__=='__main__':
    print(test())
