import numpy as np,json
from scipy.sparse import diags,kronsum
from scipy.sparse.linalg import cg,bicgstab,LinearOperator
from scipy.fft import dstn,idstn
def test(n,Lbox):
 d=2*Lbox/(n+1);x=np.linspace(-Lbox+d,Lbox-d,n);X=np.meshgrid(x,x,x,indexing='ij')
 # periodic TT projection of two nonspherical packets, spectral momentum constraint exactly on odd grid
 k=np.array(np.meshgrid(*([2*np.pi*np.fft.fftfreq(n,d)]*3),indexing='ij'))
 k2=np.sum(k*k,axis=0);K=np.divide(k,k2**.5,out=np.zeros_like(k),where=k2>0)
 P=np.eye(3)[:,:,None,None,None]-K[:,None]*K[None,:]
 def tt(C,center,width):
  g=np.exp(-sum(((z-a)/b)**2 for z,a,b in zip(X,center,width))/2)
  A=np.einsum('ia...,ab,jb...->ij...',P,C,P)-.5*P*np.einsum('ij...,ij->...',P,C)
  A=A*np.fft.fftn(g);A[:,:,0,0,0]=0
  div=np.max(abs(np.einsum('i...,ij...->j...',k,A)))/np.max(abs(A))
  arr=np.fft.ifftn(A,axes=(2,3,4)).real
  arr/=np.sqrt(np.max(np.sum(arr*arr,axis=(0,1))))
  return arr,div
 A,d1=tt(np.diag([1,-1,0]),(-.8,0,0),(.8,.65,.9))
 B,d2=tt(np.array([[0,1,0],[1,0,0],[0,0,0]]),(.8,.2,0),(.85,.95,.7))
 A=A.reshape(9,-1);B=B.reshape(9,-1);basis=np.array([A,B])
 D=diags([-np.ones(n-1),2*np.ones(n),-np.ones(n-1)],[-1,0,1],format='csr')/d**2
 L=kronsum(kronsum(D,D),D,format='csr');N=n**3;ones=np.ones(N);b=L@ones
 lam=2*(1-np.cos(np.pi*np.arange(1,n+1)/(n+1)))/d**2;den=lam[:,None,None]+lam[None,:,None]+lam[None,None,:]
 def pre(v):return idstn(dstn(v.reshape(n,n,n),type=1,norm='ortho')/den,type=1,norm='ortho').ravel()
 C=LinearOperator((N,N),matvec=pre)
 T=.75*A+.5*B;S=np.sum(T*T,axis=0)/8
 R=.003+.015*np.exp(-sum(z*z for z in X)/4).ravel()
 def solve(Mf,Mj,f0):
  p=f0.copy()
  for i in range(30):
   f=Mf(p);J=Mj(p);z,info=bicgstab(J,f,M=C,rtol=1e-12,atol=1e-13);assert info==0
   p-=z
   if np.max(abs(f))<1e-10:break
  assert np.min(p)>0 and np.max(abs(Mf(p)))<1e-9
  return p
 p=solve(lambda p:L@p-b-S*p**-7-R*p**-3,lambda p:L+diags(7*S*p**-8+3*R*p**-4),ones)
 Q=L+diags(7*S*p**-8+3*R*p**-4)
 w,info=cg(Q,b,M=C,rtol=1e-12);assert info==0
 a=w/p;H=L@diags(a)+3*diags(a)@L;rhs=(1+3*a)*b
 shear=T*p**-6;ss=np.sum(shear*shear,axis=0);D=a*ss/2
 p_rec=solve(lambda p:H@p+D*p**5-rhs,lambda p:H+diags(5*D*p**4),ones)
 T_rec=shear*p_rec**6
 rho_rec=(L@p_rec-b-np.sum(T_rec*T_rec,axis=0)/8*p_rec**-7)/(2*np.pi*p_rec**5)
 rho=R*p**-8/(2*np.pi)
 assert np.max(abs(p_rec-p))<1e-8

 # 6 equiangular lines (icosahedral axes), 5-dimensional tight traceless tensor frame.
 phi=(1+np.sqrt(5))/2
 axes=np.array([[0,1,phi],[0,1,-phi],[1,phi,0],[1,-phi,0],[phi,0,1],[-phi,0,1]],float);axes/=np.linalg.norm(axes,axis=1)[:,None]
 assert np.max(abs((axes@axes.T)**2-np.eye(6)-(1-np.eye(6))/5))<1e-14
 dyad=np.einsum('ki,kj->kij',axes,axes)-np.eye(3)/3
 M=shear.reshape(3,3,-1)
 dirs=np.einsum('ki,ijn,kj->kn',axes,M,axes);dirs2=np.einsum('ki,ijn,jln,kl->kn',axes,M,M,axes)
 est0=5/4*np.einsum('kn,kij->ijn',dirs,dyad);assert np.max(abs(M-est0))<1e-13
 # exact pure Gaussian covariance check at strongest shear node
 idx=np.argmax(ss);c=M[:,:,idx];s=a[idx];V=np.block([[s*np.eye(3),s*c],[s*c,np.eye(3)/(4*s)+s*c@c]])
 J=np.block([[np.zeros((3,3)),np.eye(3)],[-np.eye(3),np.zeros((3,3))]])
 assert np.max(abs(V@J@V-J/4))<1e-13
 # free shear homodyne: same scalar variance s, opposite time difference detects signed chirp.
 tau=.8;vp=a[None,:]+tau*tau*(1/(4*a)[None,:]+a[None,:]*dirs2)+2*tau*a[None,:]*dirs
 vm=a[None,:]+tau*tau*(1/(4*a)[None,:]+a[None,:]*dirs2)-2*tau*a[None,:]*dirs
 rng=np.random.default_rng(13162);runs=[]
 for shots in (10000,1000000,100000000):
  aa=a*rng.chisquare(6*shots,size=N)/(6*shots)
  plus=vp*rng.chisquare(shots,size=vp.shape)/shots;minus=vm*rng.chisquare(shots,size=vm.shape)/shots
  Y=(plus-minus)/(4*tau*aa[None,:]);BB=5/4*np.einsum('kn,kij->ijn',Y,dyad)
  B2=np.sum(BB*BB,axis=(0,1));HH=L@diags(aa)+3*diags(aa)@L;dd=aa*B2/2;rr=(1+3*aa)*b
  pp=solve(lambda p:HH@p+dd*p**5-rr,lambda p:HH+diags(5*dd*p**4),ones)
  AA=BB.reshape(9,-1)*pp**6
  density=(L@pp-b-np.sum(AA*AA,axis=0)/8*pp**-7)/(2*np.pi*pp**5)
  # TT consistency residual using same spectral derivative on periodic auxiliary box
  ka=np.array(np.meshgrid(*([2*np.pi*np.fft.fftfreq(n,d)]*3),indexing='ij'))
  Af=np.fft.fftn(AA.reshape(3,3,n,n,n),axes=(2,3,4))
  div=np.linalg.norm(np.einsum('i...,ij...->j...',ka,Af))/np.linalg.norm(Af)
  runs.append(dict(shots_per_setting=shots,lapse_relative=float(np.linalg.norm(aa-a)/np.linalg.norm(a)),shear_relative=float(np.linalg.norm(BB-M)/np.linalg.norm(M)),psi_max=float(np.max(abs(pp-p))),TT_relative=float(np.linalg.norm(AA-T)/np.linalg.norm(T)),radiation_relative=float(np.linalg.norm(density-rho)/np.linalg.norm(rho)),negative_radiation_fraction=float(np.mean(density<0)),TT_divergence_l2=float(div)))
 # exact state overlap: conjugate chirp states have identical q,p marginals, overlap product.
 lam=np.linalg.eigvalsh(c);fid=float(np.prod((1+4*s*s*lam*lam)**-.5))
 return dict(n=n,frame_gram_eigen=np.linalg.eigvalsh(dyad.reshape(6,9)@dyad.reshape(6,9).T).tolist(),state_fidelity_opposite=fid,exact_tensor_error=float(np.max(abs(M-est0))),max_exact_shear=float(np.sqrt(ss[idx])),shot_runs=runs)
print(json.dumps([test(21,5)],indent=2))
