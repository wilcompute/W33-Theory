"""Lie closure on genuine flags using two representative rows and rational certificates."""
from eta_flags import build,conjugate
import numpy as np
import json

def main():
    R=build()[-1]
    reps=[0,R[3][0]]
    aut=list(conjugate(R,R))
    lookup={g[i]:np.arange(192)[np.argsort(g)]+192*k for g in aut for k,i in enumerate(reps)}
    assert len(lookup)==192
    idx=[(np.r_[lookup[r[reps[0]]],lookup[r[reps[1]]]],
          np.r_[list(r),np.array(list(r))+192]) for r in R]
    # one row per pivot, generate the adjoint closure of the four rank exchanges
    basis={}
    queue=[np.eye(384,dtype=np.int64)[[r[reps[0]],r[reps[1]]+192]].sum(0) for r in R]
    p=1000003
    for x in queue:
        y=x%p
        for j,b in basis.items():
            if y[j]:y=(y-y[j]*b)%p
        if not y.any():continue
        i=np.flatnonzero(y)[0]
        basis[i]=y*pow(int(y[i]),-1,p)%p
        for a,b in idx:queue.append(x[a]-x[b])
    piv=list(basis)
    B=np.array(list(basis.values()))
    for i in reversed(range(len(piv))):
        B[:i]=(B[:i]-B[:i,piv[i],None]*B[i])%p
    # Small signed integer lift of RREF, verify inclusion and closure over Z.
    C=(B+p//2)%p-p//2
    def check(x):return np.array_equal(x,x[:,piv]@C)
    assert check(np.array(queue[:4]))
    assert all(check(C[:,a]-C[:,b]) for a,b in idx)
    # Independent physical test: quadratic hopping on a cubic lattice of flag registers.
    L=4*np.eye(192)-sum(np.eye(192)[list(r)] for r in R)
    w=np.linalg.eigvalsh(L)
    assert abs(w[0])<1e-10 and w[1]>1e-6
    print(json.dumps(dict(lie=len(piv),lift_max=int(abs(C).max()),internal_gap=w[1],
        zero_modes=int(sum(w<1e-8)),commutant_bound=384)))
if __name__=='__main__':main()
