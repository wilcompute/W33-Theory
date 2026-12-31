"""Blocked Haar mirror test; atom-derived pole comparator (not full interacting ED)."""
import itertools as it
import numpy as np
import json
import sympy as sp
from scipy.linalg import eigh

bits=list(it.product(range(2),repeat=3)); I=np.eye(2); sx=np.array([[0,1],[1,0]]); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1]); sig=np.array([sx,sy,sz]); D=14.5

def matrices(k,L):
    H=np.zeros((32*L,32*L),complex); B=np.zeros((32*L,2),complex); w=[]
    for r,b in enumerate(bits):
        p=np.array(k)+np.pi*np.array(b); s=np.einsum('i,ijk->jk',np.sin(p),sig); M=sum(1-np.cos(p)); A=M*np.eye(L)-np.eye(L,k=1)
        h=np.block([[np.kron(np.eye(L),s),np.kron(A,I)],[np.kron(A.T,I),-np.kron(np.eye(L),s)]])
        j=r*4*L; H[j:j+4*L,j:j+4*L]=h
        # first b orbital of A=M I-upper shift is precisely free mirror at M=0
        f=np.prod((1+np.exp(1j*p))/2); B[j+2*L:j+2*L+2]=f*I; w.append(abs(f)**2)
    return H,B,w

def inspect(L,k,delta):
    H,B,w=matrices(k,L); Hext=np.block([[H,delta*B],[delta*B.conj().T,np.zeros((2,2))]])
    e,v=eigh(Hext); ix=np.flatnonzero(abs(e)<1e-9); wt=np.sum(abs(v[:-2,ix])**2,axis=0); assert len(ix)==2
    assert max(abs(e[ix]))<1e-9
    # total spectral weight in physical slab basis; invariant across degenerate zero-space
    weights=np.sum(abs(v[:-2,ix])**2,axis=1).reshape(8,2,L,2).sum(axis=(0,3));
    P=np.eye(len(H))-B@B.conj().T; q=np.linalg.qr(B,mode='complete')[0][:,2:]; hp=q.conj().T@H@q; e2=eigh(hp,eigvals_only=True); assert sum(abs(e2)<1e-9)==2
    assert abs(sum(w)-1)<1e-12
    # derivative of exact inverse B response at nonzero corners (H invertible)
    if np.linalg.norm(k)>1e-6:
        R=np.linalg.solve(H,B); assert np.max(abs(B.conj().T@R))<1e-10
        a=np.eye(2)+delta**2*(R.conj().T@R); zp=2-np.trace(np.linalg.inv(a)).real
        assert abs(zp-sum(wt))<1e-9
        assert sum(wt)>1 # physically visible, not dark
    else:
        assert abs(sum(wt)-2)<1e-10
    return dict(corner=[int(round(2*x/np.pi)) for x in k],physical_residue_per_spin=float(sum(wt)/2),outer_near_fraction=float(weights[:,:2].sum()/weights.sum()),outer_far_fraction=float(weights[:,-2:].sum()/weights.sum()),original_corner_weights=[float(x) for x in w],next_gap=float(min(abs(e[abs(e)>1e-9]))))

# slope in physical spectral comparator near reduced TRIM; use two symmetric points
# all three singular values of effective vector Jacobian to certify Weyl character.
def vector(k,L):
    H,B,w=matrices(k,L); Z=B.conj().T@np.linalg.solve(H,B)
    return np.array([np.trace(Z@s).real/2 for s in sig])

rows=[]
for L in [3,6,10]:
    for b in bits:
        k=np.pi/2*np.array(b); row=inspect(L,k,D); row['L']=L
        if any(b):
            eps=1e-5; jac=np.column_stack([(vector(k+eps*d,L)-vector(k-eps*d,L))/(2*eps) for d in np.eye(3)])
            assert abs(np.linalg.det(jac))>1e-7
            t=sum(b); S=sp.zeros(L);
            for j in range(L-1): S[j,j+1]=1
            A=t*sp.eye(L)-S; Q=t*sp.eye(L)+A.T*A; e=sp.eye(L)[:,0]; v=Q.inv()*e; R=v[0]; Rp=-(v.T*(2*t*sp.eye(L)-S-S.T)*v)[0]; assert R>0 and Rp<0
            exact=sp.diag(*[R-Rp if x else -R for x in b]); assert np.max(abs(jac-np.array(exact,float)))<1e-7
            row['aux_schur_jacobian_singular_values']=np.linalg.svd(jac,compute_uv=False).tolist(); row['chirality']=-int(np.sign(np.linalg.det(jac))); row['R_exact']=str(R); row['R_derivative_exact']=str(Rp)
        rows.append(row)
    assert sum(r.get('chirality',0) for r in rows if r['L']==L) == -1
print(json.dumps({'atomic_gap':D,'rows':rows,'checks':len(rows),'model':'period-two Haar canonical block, atomic Green pole comparator'},indent=2))
