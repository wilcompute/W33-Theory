# Reuse reconstructed graph while keeping this runnable as a standalone script.
import json,numpy as np,contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from bright_port import graph
r=[]
for q in (3,5,7):
    A=graph(q);N=len(A);D=A/(np.sqrt(q)*(q+1));P0=np.eye(N)-D@D
    p=q/(q+1);m=q*(q*q+1)
    Z=P0/np.sqrt(p)
    S=Z@Z.conj().T/N
    err=float(np.max(abs(S-P0/m)))
    assert err<1e-12
    # Explicit code-space dark states and one port-mixing perturbation.
    v=Z[:,0];test=P0[:,1]-v*np.vdot(v,P0[:,1]);w=test/np.linalg.norm(test)
    # At f(k)=0 both degenerate. A tiny local chosen-port symmetry breaking
    # coupling restricted to dark-sector vectors splits them by 2 epsilon.
    eps=.001;H=eps*(np.outer(v,w.conj())+np.outer(w,v.conj()))
    U=np.column_stack([v,w]);ev=np.linalg.eigvalsh(U.conj().T@H@U)
    assert np.max(abs(ev-[-eps,eps]))<1e-12
    r.append(dict(q=q,N=N,dark_rank=m,access_probability=1/m,twirl_error=err,uniform_diagonal_per_unit_budget=1/N,degenerate_splitting=ev.tolist()))
print(json.dumps(r,indent=2))
