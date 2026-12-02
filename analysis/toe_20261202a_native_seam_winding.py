"""Native seam winding via exact finite-rank stabilization, quadrature (not certified integers).
Run at repository root with baseline native dependencies."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
from pathlib import Path
import sys,subprocess,json,itertools
import numpy as np
from scipy.linalg import eigh,svdvals
ROOT=Path.cwd()
sys.path.insert(0,str(ROOT/'analysis'))
BASE='2c8a226249afc0228aacc9fe287b809311ec8fee'
from w33_pass11970_native_wilson_dirac import construction
from w33_pass11977_native_overlap import clifford
ed,vol,J,*_=construction();vol=np.asarray(vol,int);g,g5=clifford()
for mod in list(sys.modules.values()):
    f=getattr(mod,'__file__',None)
    if f and str(ROOT/'analysis').lower() in str(f).lower() and str(f).endswith('.py'):
        p=Path(f).relative_to(ROOT).as_posix()
        assert subprocess.check_output(['git','hash-object',p],text=True).strip()==subprocess.check_output(['git','rev-parse',BASE+':'+p],text=True).strip(),p
p='data/w33_pass11956_local_electric_metric.json'
assert subprocess.check_output(['git','hash-object',p],text=True).strip()==subprocess.check_output(['git','rev-parse',BASE+':'+p],text=True).strip()
r=10.;R=1j*g[3]@g5
ev,W=eigh(R);L=W[:,ev<0];V=W[:,ev>0]
vary=np.flatnonzero(np.any(vol,axis=1))
assert len(vary)==3 and np.array_equal(vol[vary],np.eye(3,dtype=int))
sites=sorted(set(int(v) for e in vary for v in ed[e]));inds={v:i for i,v in enumerate(sites)}
ix=np.array([2*v+j for v in sites for j in range(2)]);dim=len(ix)
# Offdiagonal block D=E_-^* H E_+, flattened q=polar(D).
H0=np.zeros((320,320),complex);blocks=[]
for e,(v,w) in enumerate(ed):
    T=g5@(-r*np.eye(4)+sum(g[j]*J[e,j]/2 for j in range(3)))
    a=slice(4*v,4*v+4);b=slice(4*w,4*w+4)
    H0[a,b]+=T;H0[b,a]+=T.conj().T
    if e in vary:blocks.append((v,w,L.conj().T@T@V,L.conj().T@T.conj().T@V))
def calculate(m,omega,meshes):
    H=H0+np.kron(np.eye(80),(40+1-np.cos(omega)-m)*g5)
    D=np.kron(np.eye(80),L.conj().T)@H@np.kron(np.eye(80),V)
    G=np.linalg.inv(D)[np.ix_(ix,ix)]
    def batch(k):
        z=np.exp(1j*k);N=len(k);X=np.zeros((N,dim,dim),complex);der=np.zeros((3,N,dim,dim),complex)
        for a,(v,w,F,B) in enumerate(blocks):
            i=slice(2*inds[v],2*inds[v]+2);j=slice(2*inds[w],2*inds[w]+2)
            X[:,i,j]+=(z[:,a]-1)[:,None,None]*F;X[:,j,i]+=(z[:,a].conj()-1)[:,None,None]*B
            der[a,:,i,j]+=1j*z[:,a,None,None]*F;der[a,:,j,i]+=-1j*z[:,a,None,None].conj()*B
        A=np.eye(dim)+X@G
        T=np.linalg.inv(A);Q=T[None]@(der@G)
        # 3/(24pi^2) tr(Qx[Qy,Qz]); midpoint torus volume.
        integrand=np.trace(Q[0]@(Q[1]@Q[2]-Q[2]@Q[1]),axis1=-2,axis2=-1)
        return integrand,np.linalg.svd(A,compute_uv=False)[:,-1],np.linalg.det(A)
    rows=[]
    for n in meshes:
        total=0j;mini=1e10
        coords=(np.arange(n)+.5)*2*np.pi/n-np.pi
        for x in coords:
            k=np.array([(x,y,z) for y in coords for z in coords]);v,s,_=batch(k);total+=v.sum();mini=min(mini,float(min(s)))
        nu=total*(2*np.pi/n)**3/(8*np.pi**2)
        row=dict(mass=m,omega=omega,mesh=n,winding=float(nu.real),imaginary=float(nu.imag),min_reduced_singular=mini)
        rows.append(row);print('WIND',json.dumps(row),flush=True)
    weak=[]
    for i in range(3):
        k=np.zeros((513,3));k[:,i]=np.linspace(-np.pi,np.pi,513)
        _,_,d=batch(k);weak.append(float((np.unwrap(np.angle(d))[-1]-np.unwrap(np.angle(d))[0])/(2*np.pi)))
    # direct determinant ratio for a selected point
    k=np.array([.43,-.81,1.9]);X=np.zeros_like(D)
    for a,(v,w,F,B) in enumerate(blocks):
        i=slice(2*v,2*v+2);j=slice(2*w,2*w+2)
        X[i,j]+=(np.exp(1j*k[a])-1)*F;X[j,i]+=(np.exp(-1j*k[a])-1)*B
    _,_,z=batch(k[None]);s0,l0=np.linalg.slogdet(D);s1,l1=np.linalg.slogdet(D+X)
    err=abs(s1/s0*np.exp(l1-l0)-z[0]);assert err<1e-8
    return dict(rows=rows,weak=weak,determinant_lemma_error=float(err))
out=[]
for m in [.025,.1,.5,1.5]:
    out.append(calculate(m,0.,[16,32,64]))
out.append(calculate(1.5,np.pi,[16,32]))
print('RESULT '+json.dumps(dict(chords=vary.tolist(),sites=sites,reduced_dimension=dim,results=out,scope='Numerical GL winding quadrature; exact stabilization to selected endpoints, no interval-certified gap. Original coarse c0 discards selected deck axis. Fine folding preserves total strong winding, if primitive seam gapped.')),flush=True)
