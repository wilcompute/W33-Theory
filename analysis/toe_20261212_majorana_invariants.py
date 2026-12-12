"""E6 invariant Majorana tensor with actual two rank-one conjugate VEV directions."""
from itertools import product,combinations,permutations
from collections import defaultdict
import numpy as np
import sympy as sp
import json

def run():
    from toe_20261211_exceptional_pairing import cubic
    D=cubic();# Jordan determinant on X block; choose entries in same row, X32 and X33.
    ids=[7,8];assert not np.any(D[np.ix_(ids,ids,range(27))])
    # invariant contractions: direct, exchange, and D(a,b)D(v,w).
    # D channel identically zero for these VEVs. Direct/exchange force matter
    # component to coincide with the corresponding conjugate VEV direction.
    eye=np.eye(3,dtype=int);charges=np.array([[1,-1,0],[0,1,-1],[-1,0,1]])
    modes=list(product(range(3),range(2)));rng=np.random.default_rng(1289912)
    co=np.triu(rng.integers(1,9,size=(6,6)));co=co+co.T-np.diag(co.diagonal())
    x=sp.symbols('eps');rows=[]
    for sign in (1,-1):
        ways={}
        for a,b,c in product(range(7),repeat=3):
            q=tuple(sign*np.array([a,b,c])@charges);n=a+b+c
            if q not in ways or n<sum(ways[q]):ways[q]=(a,b,c)
        deg=np.array([[sum(ways[tuple(eye[k]+eye[l]-eye[i]-eye[j])]) for j,l in modes] for i,k in modes])
        mons=[[ways[tuple(eye[k]+eye[l]-eye[i]-eye[j])] for j,l in modes] for i,k in modes]
        assert np.array_equal(deg,deg.T)
        # exact minimal determinant valuations over all square minors;
        # use witness coefficients to establish attainability simultaneously.
        vals=[0];witness=[]
        def lead(R,C):
            pol=defaultdict(int)
            for p in permutations(C):
                sg=(-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
                deg0=sum(int(deg[i,j]) for i,j in zip(R,p))
                coef=sg
                for i,j in zip(R,p):coef*=int(co[i,j])
                pol[deg0]+=coef
            return min((k for k,v in pol.items() if v),default=100),pol
        for k in range(1,7):
            best=100;best_w=None
            for R in combinations(range(6),k):
                for C in combinations(range(6),k):
                    for p in permutations(C):
                        z=sum(int(deg[i,j]) for i,j in zip(R,p))
                        if z<best:best=z
                    z,pol=lead(R,C)
                    if z==best:best_w=(R,C,pol[z])
            # witness may have been found before smaller combinatorial bound;
            # recheck chosen witness exact valuation
            assert best_w is not None and lead(*best_w[:2])[0]==best
            vals.append(best);witness.append(dict(rows=best_w[0],cols=best_w[1],leading_coefficient=best_w[2]))
        assert vals==[0,0,0,0,0,2,6]
        assert np.linalg.matrix_rank(co*(deg==0))==4
        # projected Dirac matrix from previous neutral cubic comparator.
        fam=lambda a:np.array([[0,a[2],a[1]],[a[2],0,a[0]],[a[1],a[0],0]],float)
        A=np.c_[fam([1,0,0]),-fam([0,.7,0])];K=np.linalg.svd(A)[2][3:].T
        F=fam([.7,1.1,.9]);C=np.block([[np.zeros((3,3)),F],[-F,np.zeros((3,3))]])
        B=(K.T@C)[:,[0,3,1,4,2,5]]
        assert np.linalg.matrix_rank(B)==3 and np.linalg.matrix_rank(B[:,4:])==2
        scan=[]
        for ep in (.3,.2,.1,.05,.02):
            M=co*ep**deg;sv=np.linalg.svd(M,compute_uv=False);nu=np.linalg.svd(B@np.linalg.solve(M,B.T),compute_uv=False)
            scan.append(dict(epsilon=ep,majorana_singular_values=sv.tolist(),seesaw_singular_values_over_v2=nu.tolist(),
                smallest_majorana_over_eps4=float(sv[-1]/ep**4)))
        rows.append(dict(orientation=sign,degree_matrix=deg.tolist(),monomials=mons,minor_valuations=vals,minor_witnesses=witness,
            generic_singular_exponents=np.diff(vals).tolist(),coefficient_witness=co.tolist(),scan=scan))
    return dict(rows=rows,scope='U(1)^2 charge neutrality and E6 invariant contractions only, actual one component per conjugate VEV; arbitrary allowed coefficients; no Z3/Koszul coefficient computation, D-flat vacuum or proton lifetime proof')
if __name__=='__main__':print(json.dumps(run(),indent=2))
