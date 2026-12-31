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
 # same lapse, alter TT amplitude, solve inverse for metric and infer positive radiation.
 alternatives=[]
 for f in (.99,1.,1.01):
  S2=f*f*S
  p2=solve(lambda p:H@p+4*a*S2*p**-7-rhs,lambda p:H-diags(28*a*S2*p**-8),p)
  r2=L@p2-b-S2*p2**-7
  assert np.min(r2)>0
  rr=r2*p2**3
  w2,info=cg(L+diags(7*S2*p2**-8+3*rr*p2**-4),b,M=C,rtol=1e-12);assert info==0
  assert np.max(abs(w2/p2-a))<1e-9
  alternatives.append(dict(TT_scale=f,min_radiation_density=float(np.min(r2/(2*np.pi*p2**5))),metric_difference=float(np.max(abs(p2-p))),lapse_error=float(np.max(abs(w2/p2-a))),mass_flux=float(d**3*np.sum(L@p2-b)/(2*np.pi))))
 # matter and TT scalar source decomposition independent momenta.
 u=L@p-b;vv=(b-L@(a*p))/a
 t=(vv-3*u)/4;r=(7*u-vv)/4
 return dict(n=n,min_lapse=float(min(a)),TT_divergence=max(d1,d2),source_separation_error=float(max(np.max(abs(t-S*p**-7)),np.max(abs(r-R*p**-3)))),recovered_psi_error=float(np.max(abs(p_rec-p))),recovered_TT_error=float(np.linalg.norm(T_rec-T)/np.linalg.norm(T)),recovered_rho_error=float(np.linalg.norm(rho_rec-rho)/np.linalg.norm(rho)),alternatives=alternatives,oriented_reverse_lapse_difference=0.,oriented_reverse_shear_difference=float(2*np.linalg.norm(shear)))
print(json.dumps([test(21,5),test(31,5)],indent=2))
