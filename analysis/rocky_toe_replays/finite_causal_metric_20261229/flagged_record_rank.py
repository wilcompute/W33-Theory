"""Flagged unitary record metric and symplectic rank: actual complex derivative Gram."""
import numpy as np,json
from pathlib import Path
from channel_record_geometry import herm_basis
def evaluate(d,r,p):
    # Stinespring record vec(U_a) per flag. Choose U_a=I at point; varying
    # independent rotations can distinguish flags even if reduced channel cannot.
    b=herm_basis(d); n=d*d-1; ident=np.eye(d).ravel()/np.sqrt(d)
    psi=(np.sqrt(p)[:,None]*ident[None,:]).ravel().astype(complex)
    D=[]
    # Independent SU(d) infinitesimal derivatives.
    for a in range(r):
        for x in b:
            z=np.zeros((r,d*d),complex);z[a]=1j*np.sqrt(p[a])*x.ravel()/np.sqrt(d);D.append(z.ravel())
    # Independent probability coordinates relative to branch 0.
    for a in range(1,r):
        z=np.zeros((r,d*d),complex);z[a]=ident/(2*np.sqrt(p[a]));z[0]=-ident/(2*np.sqrt(p[0]));D.append(z.ravel())
    # Independent relative phases.
    for a in range(1,r):
        z=np.zeros((r,d*d),complex);z[a]=1j*np.sqrt(p[a])*ident;D.append(z.ravel())
    D=np.array(D).T
    Q=D.conj().T@D-np.outer(D.conj().T@psi,psi.conj()@D)
    g=Q.real;omega=2*Q.imag
    rank=np.linalg.matrix_rank(omega,tol=1e-8);metricRank=np.linalg.matrix_rank(g,tol=1e-10)
    assert rank==2*(r-1) and metricRank==r*n+2*(r-1)
    assert np.max(abs(g[:r*n,:r*n]-np.diag(np.repeat(p,n))))<1e-14
    if r>1:
        assert np.max(abs(omega[r*n:r*n+r-1,r*n+r-1:]-np.eye(r-1)))<1e-14
    return dict(d=d,r=r,parameters=len(g),metric_rank=int(metricRank),symplectic_rank=int(rank),metric_condition=float(np.linalg.cond(g)),min_branch_metric=float(min(p)))
rows=[]
for r in [1,2,3,4,7]:
    p=np.ones(r)/r;rows.append(evaluate(3,r,p))
for e in [.1,.01,.001,.0001]:rows.append(evaluate(3,2,np.array([1-e,e])))
Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
print(json.dumps(rows,indent=2))
