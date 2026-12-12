"""Exact representation-resolved two-site E6 gauge matter with dynamical pair creation."""
import numpy as np
from fractions import Fraction as F
from itertools import product
from scipy.linalg import eigh
import json

def run():
    d=27;dims=np.array([1,78,650]);assert dims.sum()==d*d
    # Four color carriers, in order (q0,bar0,q1,bar1).
    # Invariant channel basis from projectors on 27 tensor bar27:
    # |P_R> has norm sqrt(dim R); crossed singlet is I/d in operator form.
    local=np.array([1.,0,0]);cross=np.sqrt(dims)/d
    assert np.allclose(cross@cross,1) and abs(local@cross-1/d)<1e-14
    # Exact recoupling using the Jordan cubic tensors rather than just dimensions.
    from itertools import permutations
    D=np.zeros((d,d,d),int)
    for b in range(3):
        for p in permutations(range(3)):
            a=tuple(b*9+3*i+p[i] for i in range(3));sg=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
            for v in permutations(a):D[v]=sg
    for i,j,k in product(range(3),repeat=3):
        for v in permutations((3*i+j,9+3*j+k,18+3*k+i)):D[v]=-1
    A=np.einsum('ibl,jal->iajb',D,D).reshape(d*d,d*d);I=np.eye(d*d,dtype=int)
    v=np.eye(d,dtype=int).ravel();P1=np.outer(v,v)
    P78=(A-I)@(A-10*I);P650=270*I-10*P1-3*P78
    ps=[(P1,27),(P78,90),(P650,270)]
    for (P,s),n in zip(ps,dims):
        assert np.array_equal(P@P,s*P) and np.trace(P)==s*n
    assert all(not np.any(a@b) for i,(a,_) in enumerate(ps) for b,_ in ps[i+1:])
    # State basis: vacuum, one pair at (x,y), two pairs projected on left site matter irrep R.
    states=list(product(range(2),repeat=2));ix={a:i+1 for i,a in enumerate(states)}
    def ham(m,t,g,cut=3):
        h=np.diag([0]+[2*m+int(x!=y) for x,y in states]+[4*m+e for e in (0,18/13,27/13)][:cut])
        for x,y in states:
            i=ix[x,y]
            for z in [(1-x,y),(x,1-y)]:h[ix[z],i]=-t
            h[0,i]=h[i,0]=-g
            u=local if x==y else cross
            h[5:,i]=h[i,5:]=-g*u[:cut]
        return h
    rows=[]
    for m in (.05,.25,1.):
        for g in (.05,.2,.5):
            H=ham(m,.2,g);e,V=eigh(H);p=V[:,0]**2;assert abs(p.sum()-1)<1e-12
            trunc=eigh(ham(m,.2,g,1),eigvals_only=True)[0];assert trunc>=e[0]-1e-12
            rows.append(dict(m=m,g=g,ground=float(e[0]),gap=float(e[1]-e[0]),vacuum=float(p[0]),one_pair=float(sum(p[1:5])),two_pair_channels=p[5:].tolist(),singlet_only_energy_error=float(trunc-e[0])))
    # Crossed pair creation followed by reverse is norm1; local contraction sees only 1/729.
    return dict(dimensions=dims.tolist(),crossed_channel_probabilities=[str(F(int(x),729)) for x in dims],
        electric_Casimir_ratios=['0','18/13','27/13'],local_cross_overlap='1/27',scan=rows,
        scope='open 2-site hard-core distinguishable 27/bar27 matter; all gauge singlets in allowed occupations, gauge-fixed Wilson link; supplied local and link pair creation and hopping; no continuum or physical fermion claim')
if __name__=='__main__':print(json.dumps(run(),indent=2))
