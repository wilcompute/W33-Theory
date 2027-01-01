"""Canonical full-Hodge metric repair retaining the actual flat curl spectrum."""
import numpy as np
from dynamic_metric import mesh
from pathlib import Path
import json
def run(L):
    _,_,D=mesh(L,3);D=D.toarray();u,s,vh=np.linalg.svd(D,full_matrices=False);r=2*(L**3-1)
    u=u[:,:r];s=s[:r];v=vh[:r,:].T
    rng=np.random.default_rng(981);q=rng.normal(size=r);p=rng.normal(size=r)
    E=v@q;B=u@(s*p);K=np.diag(s*s)
    err=max(np.linalg.norm(D.T@B-v@(K@p)),np.linalg.norm(D@E-u@(s*q)),
            abs((E@E+B@B-q@q-p@K@p)/2))
    assert err<1e-10
    return {'L':L,'r':r,'flat_matrix_energy_and_flow_residual':float(err)}
def check(r):
    rng=np.random.default_rng(3);maxD=0;maxdD=0
    for _ in range(20):
        q=rng.integers(-3,4,r);p=rng.integers(-3,4,r);A=rng.integers(-3,4,(r,r));G=np.eye(r);K=np.diag(np.arange(1,r+1)*1.)
        Xi=np.diag(rng.integers(-3,4,r)*1.)
        for i in range(r):
            for j in range(i):Xi[i,j]=Xi[j,i]=-(q[i]*p[j]-p[i]*q[j])/(2*(K[i,i]-K[j,j]))
        Pi=(np.outer(q,p)+2*K@Xi)/2
        assert np.allclose(Pi,Pi.T)
        def mom(q,p,G,K,Pi,Xi):
            return p@A@q+np.trace(Pi@(-A.T@G-G@A)+Xi@(A@K+K@A.T))
        maxD=max(maxD,abs(mom(q,p,G,K,Pi,Xi)))
        # Hamiltonian derivative from two full metric tensors and invariant kinetic:
        def gdot(g,pi):return g@pi@g-2*np.trace(pi@g)*g/3
        def pdot(g,pi,x):return -np.outer(x,x)/2-pi@g@pi+2*np.trace(pi@g)*pi/3
        qd=K@p;pd=-G@q;Gd=gdot(G,Pi);Kd=gdot(K,Xi);Pid=pdot(G,Pi,q);Xid=pdot(K,Xi,p)
        dD=pd@A@q+p@A@qd+np.trace(Pid@(-A.T@G-G@A)+Pi@(-A.T@Gd-Gd@A)+Xid@(A@K+K@A.T)+Xi@(A@Kd+Kd@A.T))
        maxdD=max(maxdD,abs(dD))
    assert maxD<1e-10 and maxdD<1e-9
    return {'r':r,'moment_shell_residual':float(maxD),'metric_evolution_constraint_residual':float(maxdD),
            'regular_reduced_canonical_pairs':2*r,'extra_hodge_coordinate_count':r*(r+1)}
def main():
    out={'cubic_flat_controls':[run(L) for L in [3,4]],'canonical_controls':[check(r) for r in [2,3,5,8]]}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',out)
if __name__=='__main__':main()
