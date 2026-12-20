"""Cochain index of the two signed 16-cell factors. All coefficients real."""
import numpy as np,json,itertools
from math import prod
def betti(dims,ranks):
    return [n-a-b for n,a,b in zip(dims,[0]+ranks,ranks+[0])]
def factor(group,marked=0):
    # Oriented simplices pick distinct axes in increasing order, with signed representatives.
    faces=[[(axes,s) for axes in itertools.combinations(range(4),k) for s in itertools.product([-1,1],repeat=k)
            if k>1 or axes[0]>=marked] for k in range(1,5)]
    def canon(f):
        a,s=f
        return min((a,tuple(x*g[i] for i,x in zip(a,s))) for g in group)
    orbits=[sorted({canon(f) for f in row}) for row in faces]
    dims=list(map(len,orbits));d=[]
    for low,high in zip(orbits,orbits[1:]):
        M=np.zeros((len(high),len(low)),int)
        for i,(a,s) in enumerate(high):
            for j in range(len(a)):
                f=canon((a[:j]+a[j+1:],s[:j]+s[j+1:]))
                if f in low:M[i,low.index(f)]+=(-1)**j
        d.append(M)
    assert all(not (b@a).any() for a,b in zip(d,d[1:]))
    ranks=[int(np.linalg.matrix_rank(m)) if m.size else 0 for m in d]
    return betti(dims,ranks),d
def triplet():
    v=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
    assert np.array_equal(v.T@v,4*np.eye(3)) and not v.sum(0).any()
    return v
def run():
    allsign=list(itertools.product([-1,1],repeat=4));unit=allsign[-1]
    groups=dict(full=[unit],antipodal=[unit,allsign[0]],even=[g for g in allsign if prod(g)==1],independent=allsign)
    out={}
    for label,group in groups.items():
        b,d=factor(group);rel,r=factor(group,4)
        both=np.convolve(rel,b).tolist()
        out[label]=dict(closed=b,relative=rel,product=both,even_minus_odd=sum((-1)**i*n for i,n in enumerate(both)))
    v=triplet();U=factor(allsign)[1][0]@v
    assert np.array_equal(U.T@U,16*np.eye(3))
    assert not (factor(allsign,4)[1][1]@U).any()
    out['vary_marks']=[factor(allsign,n)[0] for n in range(5)]
    out['two_relative']=np.convolve([0,3,0,0],[0,3,0,0]).tolist()
    # Real S4 action has scalar commutant. No invariant splitting into three nondegenerate masses.
    A=[v.T@v[list(p)]/4 for p in itertools.permutations(range(4))]
    out['commutant']=9-int(np.linalg.matrix_rank(np.vstack([np.kron(a,np.eye(3))-np.kron(np.eye(3),a.T) for a in A])))
    out['edge_modes']=U.tolist()
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
