"""Exact full quotient amplitudes for optimized balanced CSS code, both onsite and simultaneous hopping."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import numpy as np,json
from scipy.sparse.linalg import LinearOperator,eigsh
from pathlib import Path
root=Path(__file__).resolve().parents[1]
X=np.array([[0,1,2,0,0,2,1,0,0,2,1,0,0,1,2],[1,0,2,2,0,0,1,2,0,0,1,1,0,2,0],[0,0,0,1,2,0,0,1,2,0,0,2,1,1,2],[1,2,0,0,2,0,1,2,0,1,0,0,1,2,0],[1,2,0,2,0,1,0,0,2,0,1,0,1,2,0]]);Z=np.array([[0,0,0,1,1,0,0,0,0,1,1,0,0,0,0],[0,0,0,1,0,0,2,2,0,0,1,0,0,0,0],[0,1,0,0,0,0,2,2,0,0,0,0,1,0,0],[0,0,0,0,0,1,1,0,0,0,0,2,2,0,0],[0,0,0,0,1,2,0,0,2,1,0,0,0,0,0],[0,0,1,0,0,0,1,1,0,0,0,1,0,0,0],[1,0,0,0,1,0,0,0,0,0,2,0,0,0,2],[0,1,1,2,2,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,1,1,0,0,0,0,0,0,1,1]])
LX=np.array([1,0,0,0,0,0,0,0,0,0,0,0,0,2,1]);LZ=np.array([1,1,1,0,0,0,0,0,0,0,0,0,0,0,0])
assert np.all(X@Z.T%3==0) and LX@LZ%3==1
def build(C,L,mult):
    n=len(C);N=3**n;pw=3**np.arange(n);d=(np.arange(N)[:,None]//pw)%3
    diag=mult*np.count_nonzero(d,axis=1).astype(float)
    p=np.array([((d+s*C[:,i])%3@pw).astype(np.int32) for i in range(15) for s in [1,-1]])
    phases=np.array([s*L[i] for i in range(15) for s in [1,-1]])
    def spectrum(g,k,v0=None):
        coeff=np.exp(2j*np.pi*k*phases/3)
        def apply(v):return diag*v-g*(coeff[:,None]*v[p]).sum(0)
        op=LinearOperator((N,N),matvec=apply,dtype=complex)
        e,U=eigsh(op,k=2,which='SA',v0=v0,tol=1e-10,ncv=24,maxiter=1500)
        ix=np.argsort(e);e=e[ix];U=U[:,ix]
        res=max(np.linalg.norm(apply(U[:,i])-e[i]*U[:,i]) for i in range(2))
        return e,U[:,0],res
    return spectrum,N
matter,Nm=build(Z,LZ,1);hop,Nh=build(X,LX,2);rows=[]
cache={}
def calc(name,fun,g):
    key=(name,g)
    if key in cache:return cache[key]
    a,_,ra=fun(g,0);b,_,rb=fun(g,1)
    z=dict(coefficient=float((b[0]-a[0])/3),excited_gap=float(min(a[1]-a[0],b[1]-b[0])),residual=float(max(ra,rb)))
    cache[key]=z;return z
for h in [.025,.05,.1,.2,.3]:
    J=calc('hop',hop,h)
    for s in [1,1.6]:
        gm=calc('matter',matter,h*s)
        row=dict(h=h,onsite_scale=s,J=J,gm=gm,ratio=gm['coefficient']/J['coefficient'],J_over_h3=J['coefficient']/h**3,gm_over_h3=gm['coefficient']/(h*s)**3)
        rows.append(row);print(json.dumps(row),flush=True)
out=dict(syndrome_dimensions=[Nm,Nh],rows=rows,scope='Exact separate full quotient Hamiltonians. Matter and coherent hopping drives separately, no simultaneous noncommuting matter+hop interactions or thermodynamic phase proof. Link shift presumed common logical action; no physical link penalty in isolated hopping quotient. Coefficients via charge sector energies.')
(root/'data/toe_20261201b_full_aggregate_quotient.json').write_text(json.dumps(out,indent=2)+'\n')
