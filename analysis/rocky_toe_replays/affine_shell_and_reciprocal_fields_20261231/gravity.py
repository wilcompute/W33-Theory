import numpy as np
from scipy.linalg import expm,logm
from scipy.spatial.transform import Rotation
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
e=np.eye(4,dtype=complex);p=e[:,0];m=e[:,3];z=(e[:,1]+e[:,2])/np.sqrt(2);s=(e[:,1]-e[:,2])/np.sqrt(2)
W=np.column_stack(((m-p)/np.sqrt(2),1j*(m+p)/np.sqrt(2),z))
phi=(1+np.sqrt(5))/2
axes=np.array([[0,1,phi],[0,1,-phi],[1,phi,0],[1,-phi,0],[phi,0,1],[-phi,0,1]],float);axes/=np.linalg.norm(axes,axis=1)[:,None]
P=np.array([np.kron(np.einsum('i,ijk->jk',n,sig),np.einsum('i,ijk->jk',n,sig)) for n in axes])
def make(C,alpha,b0=1):
 b=b0+alpha/8;w=b+1.25*np.einsum('ki,ij,kj->k',axes,C,axes)
 H=np.einsum('k,kij->ij',w,P)
 return H,w,b
def spin_tests():
 rng=np.random.default_rng(13162);err=0;cov=0;inv=0;fid=[]
 for i in range(100):
  C=rng.normal(size=(3,3));C=(C+C.T)/2;C-=np.trace(C)/3*np.eye(3);C*=.3/max(np.linalg.norm(C),1e-9);a=rng.uniform(.6,1.);H,w,b=make(C,a)
  assert min(w)>0
  Q=W.conj().T@H@W
  err=max(err,np.linalg.norm(Q-(2*b*np.eye(3)-2*C)),np.linalg.norm(H@s+6*b*s))
  t=.1;U=expm(-1j*t*H);V=(s.conj()@U@s).conj()*W.conj().T@U@W
  R=Rotation.random(random_state=rng).as_matrix();Hr,_,_=make(R@C@R.T,a);Vr=W.conj().T@Hr@W
  cov=max(cov,np.linalg.norm(Vr-R@Q@R.T))
  L=(1j/t)*logm(V);ra=np.trace(L).real/3-8;rc=-(L-np.trace(L)/3*np.eye(3))/2
  inv=max(inv,abs(ra-a),np.linalg.norm(rc-C))
  if i==0:
   # interference input (singlet + triplet j)/sqrt2 yields <X_ij>,<Y_ij> equal real/imag V_ij
   for j in range(3):
    state=U@(s+W[:,j])/np.sqrt(2)
    for l in range(3):
     X=np.outer(s,W[:,l].conj())+np.outer(W[:,l],s.conj());Y=-1j*np.outer(s,W[:,l].conj())+1j*np.outer(W[:,l],s.conj())
     assert abs(state.conj()@X@state-V[l,j].real)<1e-13 and abs(state.conj()@Y@state-V[l,j].imag)<1e-13
 assert max(err,cov,inv)<1e-11
 return dict(triplet=err,gauge_rotation=cov,phase_inverse=inv)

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

 # finite spin-pair instrument with exact relative singlet signal V=exp[-it((8+alpha)I-2 C)].
 from scipy.optimize import least_squares
 t=.25;Ctrue=shear.reshape(3,3,-1).transpose(2,0,1);lam,U=np.linalg.eigh(Ctrue);VV=np.einsum('nij,nj,nkj->nik',U,np.exp(-1j*t*((8+a[:,None])-2*lam)),U)
 rng=np.random.default_rng(13162);runs=[]
 for shots in (10000,1000000):
  pop=.5*(1+abs(VV)**2);W=np.zeros_like(VV)
  for part in (0,1):
   expect=VV.real if part==0 else VV.imag
   plus=(pop+expect)/2;minus=(pop-expect)/2
   cp=rng.binomial(shots,np.clip(plus,0,1));cm=rng.binomial(shots-cp,np.divide(minus,1-plus,out=np.zeros_like(minus),where=plus<1).clip(0,1))
   W+=(1 if part==0 else 1j)*(cp-cm)/shots
  U1,_,U2=np.linalg.svd(W);polarV=U1@U2
  ev,EV=np.linalg.eig(polarV);HH=np.einsum('nij,nj,nkj->nik',EV,-np.angle(ev)/t,EV.conj()).real
  HH=(HH+HH.transpose(0,2,1))/2
  aa=np.trace(HH,axis1=1,axis2=2)/3-8
  CC=-(HH-(8+aa)[:,None,None]*np.eye(3))/2
  if np.min(aa)<=0:raise RuntimeError("clock alias/noise")
  # model prior: given two TT template shapes and smooth positive radiation profile with unknown amplitudes.
  rad_shape=np.exp(-sum(z*z for z in X)/4).ravel()
  def forward(q):
   TT=q[0]*A+q[1]*B;SS=np.sum(TT*TT,axis=0)/8;RR=q[2]+q[3]*rad_shape
   pp=solve(lambda p:L@p-b-SS*p**-7-RR*p**-3,lambda p:L+diags(7*SS*p**-8+3*RR*p**-4),ones)
   ww,info=cg(L+diags(7*SS*pp**-8+3*RR*pp**-4),b,M=C,rtol=1e-11);assert info==0
   return ww/pp,(TT*pp**-6),pp,RR*pp**-8/(2*np.pi)
  def residual(q):
   ai,si,_,_=forward(q)
   return np.r_[(ai-aa),(si-CC.transpose(1,2,0).reshape(9,-1)).ravel()]
  fit=least_squares(residual,[.6,.4,.004,.01],bounds=([-2,-2,0.,0.],[2,2,.1,.1]),xtol=1e-8,ftol=1e-8)
  ai,si,pp,rr=forward(fit.x);TA=(fit.x[0]*A+fit.x[1]*B)
  runs.append(dict(shots=shots,raw_lapse_error=float(np.linalg.norm(aa-a)/np.linalg.norm(a)),raw_shear_error=float(np.linalg.norm(CC.transpose(1,2,0).reshape(9,-1)-shear)/np.linalg.norm(shear)),fit_parameters=fit.x.tolist(),fit_TT_error=float(np.linalg.norm(TA-T)/np.linalg.norm(T)),fit_radiation_error=float(np.linalg.norm(rr-rho)/np.linalg.norm(rho)),fit_lapse_error=float(np.linalg.norm(ai-a)/np.linalg.norm(a)),fit_min_radiation=float(np.min(rr)),success=bool(fit.success)))
 return dict(n=n,spin=spin_tests(),runs=runs)
print(json.dumps(test(15,5),indent=2))
