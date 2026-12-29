"""Finite-dimensional causal Choi flag chart with six metric/momentum pairs."""
import numpy as np,json,itertools
from scipy.linalg import expm
from pathlib import Path
from channel_record_geometry import herm_basis
B=[]
for i,j in itertools.combinations_with_replacement(range(3),2):
    m=np.zeros((3,3));m[i,j]=m[j,i]=1 if i==j else 1/np.sqrt(2);B.append(m)
B=np.array(B);eta=.12
G=np.concatenate([(np.eye(3)-eta*B.sum(axis=0))[None,:,:], np.eye(3)[None,:,:]+eta*B])
assert min(np.linalg.eigvalsh(G).ravel())>0
# G_i-G_0 are six independent symmetric matrices, coordinates in orthonormal basis B.
L=np.einsum('aij,bij->ba',G[1:]-G[0],B)
assert abs(np.linalg.det(L)-7*eta**6)<1e-12
X=np.array(herm_basis(3))[[0,1,6]]
roots=np.array([np.linalg.cholesky(g) for g in G])
# derivative A_{ai}=sum_j root_ij X_j yields g_a.
As=np.einsum('aij,jkl->aikl',roots,X)
def probs(x):
    q=np.linalg.solve(L,x-np.einsum('aij,ij->a',B,G[0]))
    p=np.r_[1-sum(q),q]
    assert np.min(p)>0
    return p
def record(x,P,y=np.zeros(3)):
    p=probs(x);phases=np.r_[0,L.T@P]
    return np.concatenate([np.sqrt(p[a])*np.exp(1j*phases[a])*expm(1j*np.einsum('i,ikl->kl',y,As[a])).ravel()/np.sqrt(3) for a in range(7)])
def metric(x,P,h):
    s=record(x,P)
    D=np.array([(record(x,P,h*v)-record(x,P,-h*v))/(2*h) for v in np.eye(3)]).T
    return (D.conj().T@D-np.outer(D.conj().T@s,s.conj()@D)).real
rng=np.random.default_rng(20261229)
results=[]
for k in range(16):
    p=rng.dirichlet(np.full(7,12.))
    g=np.einsum('a,aij->ij',p,G);x=np.einsum('aij,ij->a',B,g);P=rng.normal(size=6)
    rec=record(x,P).reshape(7,3,3)
    marginal=sum(r.conj().T@r for r in rec)
    assert np.max(abs(marginal-np.eye(3)/3))<1e-14
    direction=rng.normal(size=6);direction/=np.linalg.norm(direction)
    v=rng.normal(size=6);v/=np.linalg.norm(v)
    eps=.001
    verts=[record(x,P),record(x+eps*direction,P),record(x+eps*direction,P+eps*v),record(x,P+eps*v)]
    phase=np.angle(np.prod([np.vdot(verts[i],verts[(i+1)%4]) for i in range(4)]))
    exact=eps**2*np.dot(direction,v)
    assert abs(phase-exact)<1e-10
    err=np.max(abs(metric(x,P,.0001)-g))
    assert err<1e-7
    results.append(dict(min_probability=float(min(p)),metric_error=float(err),berry_phase=float(phase),expected=float(exact),causal_marginal_error=float(np.max(abs(marginal-np.eye(3)/3)))))
out=dict(min_branch_metric_eigenvalue=float(min(np.linalg.eigvalsh(G).ravel())),metric_coordinate_determinant=float(np.linalg.det(L)),theory_determinant=7*eta**6,branches=G.tolist(),tests=results)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
