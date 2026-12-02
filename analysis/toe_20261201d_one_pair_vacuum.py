"""One-pair exceptional vacuum candidate: split adjoint neutral weights, budget and Hessian."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201_susy_full_vacuum_hessian.py'
exec(compile(f.read_text().split('D=[27]*7')[0],str(f),'exec'))
# Split the two neutral singlets by a broken Cartan generator orthogonal to SM.
Y=A.copy();v0=(h[0]+h[1])/np.sqrt(2);D0=np.diag(W@(W[10]-W[11]))
A=Y+D0/7
a=np.einsum('aij,ij->a',T.conj(),A).real/3
assert np.max(abs(np.einsum('a,aij->ij',a,T)-A))<1e-9
l1,l2=A[10,10],A[11,11];assert l1!=l2
D=[27]*5+[78,1,1];start=np.cumsum([0]+D);n=int(start[-1]);sl=lambda i:slice(start[i],start[i+1])
V=np.zeros((n,78),complex)
for k,t in enumerate(T):
    V[sl(3),k]=t@v0;V[sl(4),k]=-t.T@v0
    V[sl(5),k]=np.einsum('aij,ij->a',T.conj(),t@A-A@t)/3
gr=int(np.linalg.matrix_rank(V,tol=1e-8))
assert gr==66
M=np.zeros((n,n),complex)
H0=np.einsum('a,aij->ij',v0,H)
assert np.linalg.matrix_rank(H0,tol=1e-8)==10 and np.linalg.norm(H0@v0)<1e-9
for i in range(3):M[sl(i),sl(i)]=H0
for i in [3,4]:M[sl(i),sl(i)]=H0;M[sl(i),sl(6)]=v0[:,None];M[sl(6),sl(i)]=v0
M[sl(7),sl(5)]=a;M[sl(5),sl(7)]=a[:,None]
base=M.copy();q=(A-l1*np.eye(27))@(A-l2*np.eye(27));assert np.linalg.norm(q@v0)<1e-9
L=np.zeros((27,n),complex);R=L.copy();L[:,sl(4)]=q.T;R[:,sl(3)]=q
diff=[A@t+t@A-(l1+l2)*t for t in T]
L[:,sl(5)]=np.array([t.T@v0 for t in diff]).T;R[:,sl(5)]=np.array([t@v0 for t in diff]).T
portal=L.T@R+R.T@L
# Hermite trace polynomial p'(lambda)=0, p''(lambda)=1 (not expanded to ill-conditioned monomials).
ev=np.diag(A);mask=abs(ev[:,None]-ev[None,:])<1e-9
traceH=np.einsum('aij,bji,ij->ab',T,T,mask)/3
M[sl(5),sl(5)]+=traceH
rows=[]
for k in [0,.01,.1,1.]:
    B=M+k*portal;rank=int(np.linalg.matrix_rank(B,tol=1e-8));res=float(np.max(abs(B@V)))
    assert res<1e-8
    rows.append(dict(portal=k,rank=rank,physical_null=n-rank-gr,higgs_null=n-81-(rank-30)-gr))
    print(json.dumps(rows[-1]),flush=True)
# Generalized eigenvalue pencil for q=6Y ±3, quotient gauge orbit.
from scipy.linalg import null_space,eigh,eig
Z=null_space(V[81:].conj().T)
Yop=np.zeros((n-81,n-81),complex)
for i in [3,4]:
    t=slice(sl(i).start-81,sl(i).stop-81);Yop[t,t]=Y if i==3 else -Y.T
t=slice(sl(5).start-81,sl(5).stop-81);Yop[t,t]=np.einsum('aij,bij->ab',T.conj(),np.array([Y@u-u@Y for u in T]))/3
e,U=eigh(Z.conj().T@Yop@Z);P=Z@U[:,abs(e-3)<1e-8];Q=Z@U[:,abs(e+3)<1e-8]
vals=eig(-P.T@M[81:,81:]@Q,P.T@portal[81:,81:]@Q,right=False);cand=[]
for k in vals:
    if not np.isfinite(k) or abs(k.imag)>1e-8:continue
    k=float(k.real)
    if any(abs(k-r['portal'])<1e-7 for r in cand):continue
    B=M+k*portal;rank=int(np.linalg.matrix_rank(B,tol=1e-8));cand.append(dict(portal=k,physical_null=n-rank-gr,higgs_null=n-81-(rank-30)-gr))
out=dict(adj_eigenvalues=np.unique(ev).tolist(),neutral_eigenvalues=[float(l1),float(l2)],fields=int(n),broken=gr,one_pair_gauge_b0=9,extra_vectorlike_pair_b0=3,rows=rows,candidates=cand,scope='One Higgs pair with supplied split Cartan VEV and higher degree F-flat portal/trace EFT. Gauge stabilizer Lie dimension12 and mass rank verified. No renormalizable UV completion; neutral split roots and Hermite coefficients supplied. Higgs pencil not full Casimir audit.')
print(json.dumps(out),flush=True)
(root/'data/toe_20261201d_one_pair_vacuum.json').write_text(json.dumps(out,indent=2)+'\n')
