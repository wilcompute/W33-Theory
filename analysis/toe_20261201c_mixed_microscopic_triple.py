"""Simultaneous noncommuting physical matter and matched hopping on actual shared neutral triple."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import numpy as np,json
from scipy.sparse.linalg import eigsh,LinearOperator
from scipy.linalg import polar
from pathlib import Path
root=Path(__file__).resolve().parents[1]
X=np.array([[0,1,2,0,0,2,1,0,0,2,1,0,0,1,2],[1,0,2,2,0,0,1,2,0,0,1,1,0,2,0],[0,0,0,1,2,0,0,1,2,0,0,2,1,1,2],[1,2,0,0,2,0,1,2,0,1,0,0,1,2,0],[1,2,0,2,0,1,0,0,2,0,1,0,1,2,0]])[:,[0,13,14]];Z=np.array([[0,0,0,1,1,0,0,0,0,1,1,0,0,0,0],[0,0,0,1,0,0,2,2,0,0,1,0,0,0,0],[0,1,0,0,0,0,2,2,0,0,0,0,1,0,0],[0,0,0,0,0,1,1,0,0,0,0,2,2,0,0],[0,0,0,0,1,2,0,0,2,1,0,0,0,0,0],[0,0,1,0,0,0,1,1,0,0,0,1,0,0,0],[1,0,0,0,1,0,0,0,0,0,2,0,0,0,2],[0,1,1,2,2,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,1,1,0,0,0,0,0,0,1,1]])[:,[0,13,14]]
lx=np.array([1,2,1]);lz=np.array([1,1,1]);assert lx@lz%3==1 and np.all(X@lz%3==0) and np.all(Z@lx%3==0)
N=3**8;pw=3**np.arange(8);v=(np.arange(N)[:,None]//pw)%3;a,b,c=v[:,:3],v[:,3:6],np.c_[v[:,6:],np.zeros(N,dtype=int)]
diag=np.count_nonzero(a@Z.T%3,axis=1)+np.count_nonzero(b@Z.T%3,axis=1)+2*np.count_nonzero(c@X.T%3,axis=1)
omega=np.exp(2j*np.pi/3)
P=[];F=[]
for i in range(6):
    for s in [1,-1]:
        w=v.copy();w[:,i]=(w[:,i]+s)%3;P.append(w@pw)
for i in range(3):
    for s in [1,-1]:
        z=c.copy();z[:,i]+=s;z=(z-z[:,2,None]*lz)%3
        w=v.copy();w[:,6:]=z[:,:2];P.append(w@pw);F.append(omega**(-s*(a[:,i]-b[:,i])))
P=np.array(P);F=np.array(F)
low=np.where(diag==0)[0];assert len(low)==9
assert set(low)==set(np.array([np.r_[i*lx%3,j*lx%3,[0,0]]@pw for i in range(3) for j in range(3)]))
low=np.array([np.r_[i*lx%3,j*lx%3,[0,0]]@pw for i in range(3) for j in range(3)])
sx=np.count_nonzero(Z,axis=0);sz=np.count_nonzero(X,axis=0)
amp=lambda s,k:2*sum(1/(s[i]*s[j]) for i,j in [(0,1),(0,2),(1,2)])/k**2
cm,cj=amp(sx,1),amp(sz,2)
Q=np.roll(np.eye(3),1,axis=0);T=np.diag(omega**np.arange(3));A=np.kron(Q,np.eye(3))+np.kron(np.eye(3),Q);A=A+A.T
B=np.kron(T,T.conj());B=B+B.conj().T
rows=[]
for h in [.02,.04,.08,.12]:
    for scale in [1.,1.6]:
        g=h*scale
        def op(y):return diag*y-g*y[P[:12]].sum(0)-h*(F*y[P[12:]]).sum(0)
        rng=np.random.default_rng(12778);y=rng.normal(size=N)+1j*rng.normal(size=N);z=rng.normal(size=N)+1j*rng.normal(size=N)
        assert abs(np.vdot(y,op(z))-np.vdot(op(y),z))<1e-7
        e,U=eigsh(LinearOperator((N,N),matvec=op,dtype=complex),k=10,which='SA',tol=1e-10,ncv=42)
        j=np.argsort(e);e=e[j];U=U[:,j];orth_before=float(np.linalg.norm(U.conj().T@U-np.eye(10),2));U,_=np.linalg.qr(U);HU=np.column_stack([op(U[:,i]) for i in range(10)]);e,V=np.linalg.eigh(U.conj().T@HU);U=U@V;assert np.linalg.norm(U.conj().T@U-np.eye(10),2)<1e-10;u,s=polar(U[low,:9]);H=(u*e[:9])@u.conj().T;H-=np.trace(H)/9*np.eye(9)
        gm=-np.vdot(A,H).real/np.vdot(A,A).real;J=-np.vdot(B,H).real/np.vdot(B,B).real
        resid=H+gm*A+J*B
        row=dict(h=h,onsite_scale=scale,gm=float(gm),J=float(J),gm_pred=cm*g**3,J_pred=cj*h**3,other_terms=float(np.linalg.norm(resid,2)),relative_other=float(np.linalg.norm(resid,2)/np.linalg.norm(H,2)),gap=float(e[9]-e[8]),spread=float(e[8]-e[0]),overlap=float(min(np.linalg.eigvalsh(s))),orth_before=orth_before,eigen_residual=float(max(np.linalg.norm(op(U[:,i])-e[i]*U[:,i]) for i in range(10))))
        rows.append(row);print(json.dumps(row),flush=True)
out=dict(support=[0,13,14],syndrome_X=sx.tolist(),syndrome_Z=sz.tolist(),Cm=cm,CJ=cj,dimension=N,rows=rows,scope='Exact invariant orbit of two onsite X drives and matched Z-pair hopping on one shared logical triple. Link X eigenvalue fixed to one, no link electric term. All physical stabilizer penalties retained via syndromes; two onsite and one hopping term simultaneous. Does not include all 15 sites or thermodynamic gauge dynamics.')
(root/'data/toe_20261201c_mixed_microscopic_triple.json').write_text(json.dumps(out,indent=2)+'\n')
