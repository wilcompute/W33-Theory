"""Lorentzian ADM + scalar hypersurface bracket with spectral cutoff.
Continuum supplied Hamiltonian; numerical convergence, not a finite local GR proof."""
import numpy as np
import json
def sym(x):return (x+x.swapaxes(-1,-2))/2
def dot(a,b):return np.einsum('...ij,...ij->...',a,b)
def run(N,K=2):
 k=np.fft.fftfreq(N,1/N);ks=np.stack(np.meshgrid(k,k,k,indexing='ij'),axis=-1)
 axes=(0,1,2)
 def fft(a):return np.fft.fftn(a,axes=axes)
 def ifft(a):return np.fft.ifftn(a,axes=axes).real
 def d(a):
  f=fft(a);return np.stack([ifft(f*(1j*ks[...,i]).reshape(ks.shape[:3]+(1,)*(a.ndim-3))) for i in range(3)],axis=-1)
 mask=np.max(abs(ks),axis=-1)<=K
 def P(a):return ifft(fft(a)*mask.reshape(mask.shape+(1,)*(a.ndim-3)))
 def inner(a,b):return np.mean(np.sum(a*b,axis=tuple(range(3,a.ndim)))) if a.ndim>3 else np.mean(a*b)
 x=np.stack(np.meshgrid(*[2*np.pi*np.arange(N)/N]*3,indexing='ij'),axis=-1)
 # deterministic mixed tensor field, same modes all N
 rng=np.random.default_rng(731)
 def field(shape,amp):
  v=np.zeros(x.shape[:-1]+shape)
  for w in [(1,0,1),(0,1,-1),(1,1,0),(2,-1,0),(0,0,1)]:
   ph=x@w;v+=amp*(np.cos(ph).reshape(ph.shape+(1,)*len(shape))*rng.normal(size=shape)+np.sin(ph).reshape(ph.shape+(1,)*len(shape))*rng.normal(size=shape))
  return v
 g=np.eye(3)+sym(field((3,3),.035));p=sym(field((3,3),.12));phi=field((),.25);u=field((),.17)
 a=field((),.25)+1;b=field((),.25)+.5
 mass=.7
 def geom(g):
  gi=np.linalg.inv(g);v=np.sqrt(np.linalg.det(g));dg=d(g)
  C=np.einsum('...al,...lbc->...abc',gi,(dg.swapaxes(-1,-2)+dg-dg.transpose(0,1,2,5,3,4))/2)
  dc=d(C)
  R=np.einsum('...aija->...ij',dc)-np.einsum('...aiaj->...ij',dc)+np.einsum('...aab,...bij->...ij',C,C)-np.einsum('...ajb,...bia->...ij',C,C)
  return gi,v,C,sym(R)
 def grads(g,p,phi,u,lapse):
  gi,v,C,R=geom(g);rs=dot(gi,R);up=gi@R@gi
  P=g@p@g;tr=dot(g,p);kin=dot(P,p)-tr*tr/2
  Gp=2*lapse[...,None,None]/v[...,None,None]*(P-tr[...,None,None]*g/2)
  Gl=lapse[...,None,None]/v[...,None,None]*(2*p@g@p-tr[...,None,None]*p-.5*kin[...,None,None]*gi)
  da=d(lapse);dd=d(da)-np.einsum('...aij,...a->...ij',C,da)
  lap=dot(gi,dd)
  Gl+=v[...,None,None]*(lapse[...,None,None]*(up-.5*rs[...,None,None]*gi)+lap[...,None,None]*gi-gi@dd@gi)
  dp=d(phi);gp=np.einsum('...ij,...j->...i',gi,dp);z=np.einsum('...i,...i->...',dp,gp)+mass**2*phi**2
  Gl+=lapse[...,None,None]*(-u[...,None,None]**2/(4*v[...,None,None])*gi+v[...,None,None]*(z[...,None,None]*gi/4-np.einsum('...i,...j->...ij',gp,gp)/2))
  Gu=lapse*u/v;Gphi=-np.trace(d((lapse*v)[...,None]*gp),axis1=-2,axis2=-1)+lapse*v*mass**2*phi
  H=np.mean(lapse*(kin/v-v*rs+u*u/(2*v)+v*z/2))
  return H,Gl,Gp,Gphi,Gu
 A=grads(g,p,phi,u,a);B=grads(g,p,phi,u,b)
 gi,v,C,R=geom(g);shift=np.einsum('...ij,...j->...i',gi,a[...,None]*d(b)-b[...,None]*d(a))
 divp=np.einsum('...ijj->...i',d(p))+np.einsum('...ijk,...jk->...i',C,p)
 mom=-2*np.einsum('...ij,...j->...i',g,divp)+u[...,None]*d(phi)
 want=inner(shift,mom)
 br=lambda A,B:inner(A[0],B[1])-inner(A[1],B[0])+inner(A[2],B[3])-inner(A[3],B[2])
 full=br(A[1:],B[1:]);low=br([P(z) for z in A[1:]],[P(z) for z in B[1:]])
 high=br([z-P(z) for z in A[1:]],[z-P(z) for z in B[1:]])
 assert abs(full-low-high)<1e-12
 # Independent directional derivative on arbitrary smooth variations.
 vg=sym(field((3,3),.01));vp=sym(field((3,3),.01));vf=field((),.01);vu=field((),.01)
 h=1e-5
 fd=(grads(g+h*vg,p+h*vp,phi+h*vf,u+h*vu,a)[0]-grads(g-h*vg,p-h*vp,phi-h*vf,u-h*vu,a)[0])/(2*h)
 an=sum(inner(c,e) for c,e in zip(A[1:],(vg,vp,vf,vu)))
 return dict(N=N,K=K,min_metric_eigenvalue=float(np.linalg.eigvalsh(g).min()),continuum_momentum=float(want),full_bracket=float(full),
  full_residual=float(abs(full-want)),low_bracket=float(low),discarded_bracket=float(high),
  projected_defect=float(abs(low-want)),restored_defect=float(abs(low+high-want)),gradient_error=float(abs(fd-an)))
def main():
 rows=[run(N) for N in (9,13,17,25,33)]
 assert rows[-1]['full_residual']<1e-8 and rows[-1]['gradient_error']<1e-8,rows
 assert rows[-1]['projected_defect']>1e-6
 # Exact no-go for a scalar finite-range Fourier-band projector:
 # p(z)^2-p(z) Laurent degree 2R, multiply z^(2R) -> degree4R.
 # If N>4R and p^2=p at all N roots, polynomial identically zero.
 # integral domain => p=0 or1. N<=4R necessary.
 return dict(rows=rows,nontrivial_translation_invariant_projector_range_lower='ceil(N/4)',scope='nonlinear continuum ADM plus scalar Fourier regulator; high bracket restored by retaining canonical omitted pairs, not finite autonomous local constraints or derived Einstein gravity')
if __name__=='__main__':print(json.dumps(main(),indent=2))
