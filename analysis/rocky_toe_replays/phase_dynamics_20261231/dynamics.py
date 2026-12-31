from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'interacting_slices_20261231'))
from matter import branches,edges
from families import G
from entropy import slope,flat,delta
from itertools import product
import numpy as np
from math import log
def test():
    L=branches()
    assert np.all(L==[8 if 4 in e else 6 for e in edges])
    F=list(product(range(3),repeat=2))
    def perm(e):
        v=np.zeros(3,int)
        if 4 not in e:
            i,j=e
            v[(j if i==0 else 6-i-j)-1]=1 if i==0 else -1
        return np.eye(9)[[F.index(tuple((f+v[1:]-v[0])%3)) for f in F]]
    T=sum(2.**(-n/2)*perm(e) for e,n in zip(edges,L))
    assert np.allclose(np.linalg.eigvalsh(T),[-.125]*2+[.25]*6+[1])
    mixed=[i for i,(a,b) in enumerate(F) if (a+b)%3]
    laws=[]
    for n in range(1,11):
        row=np.linalg.matrix_power(T,n)[0]
        assert np.allclose(row[mixed],(1-(-.125)**n)/9)
        laws.append(1/row[mixed[0]])
    # Uniform incoming and outgoing clock, compare elastic amplitude with inclusive rate.
    psi=np.ones(9)/3
    assert all(np.isclose(psi@T@np.diag(np.eye(9)[j])@psi,1/9) for j in mixed)
    # Independent time bias per actual tick. Long-class probability inferred from data.
    mu=log(2)/2
    assert np.isclose(6*np.exp(-6*mu)+4*np.exp(-8*mu),1)
    assert np.isclose(2*np.exp(-2*mu)/(3+2*np.exp(-2*mu)),.25)
    # Reflection phase increments on arbitrary reversible moves telescope.
    rng=np.random.default_rng(1337)
    P=rng.normal(size=(9,9));P=(P+P.T)/2
    S=rng.normal(size=9);u=np.diag(np.exp(1j*S))
    K=u@P@u.conj().T
    assert np.allclose(np.linalg.matrix_power(K,7),u@np.linalg.matrix_power(P,7)@u.conj().T)
    # Compare closed length-three paths before/after adding a non-exact edge phase.
    cycle=lambda A:A[0,1]*A[1,2]*A[2,0]
    assert np.allclose(cycle(K),cycle(P))
    K[0,1]*=1j;K[1,0]*=-1j
    assert not np.allclose(cycle(K),cycle(P))
    rec=[]
    for d in range(1,9):
        vals,U=np.linalg.eigh(G**d)
        root=(U*np.sqrt(np.maximum(vals,0)))@U.conj().T
        assert np.ptp(root.diagonal().real)<1e-6
        rec.append([d,int(sum(vals>1e-8)),float((root.diagonal().real.mean())**2),max(0.,float(vals.min()))])
    return dict(elastic_ratio=9,inclusive_rate_ratio=9,finite_ratios=laws,clock_mu=mu,clock_long=.25,
                mean_tick_per_cell=6.5/10.5,mean_deficit=delta(.25),conditional_G=1/(8*(slope(flat)+mu)),discrimination=rec)
