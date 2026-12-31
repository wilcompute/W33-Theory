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
 def solve(q):
  T=np.einsum('i,ijk->jk',q,basis);S=np.sum(T*T,axis=0)/8;psi=ones.copy()
  for i in range(20):
   res=L@psi-b-S*psi**-7;D0=L+diags(7*S*psi**-8)
   z,info=cg(D0,res,M=C,rtol=1e-12,atol=1e-13);assert info==0
   psi-=z
   if np.max(abs(res))<1e-10:break
  w,info=cg(D0,b,M=C,rtol=1e-12);assert info==0
  alpha=w/psi
  mass=d**3*np.sum(S*psi**-7)/(2*np.pi)
  g=d**3/(8*np.pi)*np.einsum('n,jn,ijn->i',w*psi**-7,T,basis)
  return mass,g,psi,w,alpha,S,np.max(abs(L@psi-b-S*psi**-7))
 q=np.array([.75,.5]);m,g,p,w,a,S,res=solve(q)
 hess=np.column_stack([(solve(q+1e-4*e)[1]-solve(q-1e-4*e)[1])/2e-4 for e in np.eye(2)])
 fd=np.array([(solve(q+1e-4*e)[0]-solve(q-1e-4*e)[0])/2e-4 for e in np.eye(2)])
 assert np.max(abs(g-fd))<1e-7 and np.max(abs(hess-hess.T))<1e-7
 # lapse-only inverse proof: L diag(a)+7 diag(a)L, boundary terms.
 J=L@diags(a)+7*diags(a)@L
 pr,info=bicgstab(J,(1+7*a)*b,M=C,rtol=1e-12);assert info==0
 sr=(L@pr-b)*pr**7
 assert np.max(abs(pr-p))<1e-8
 # opposite TT momentum exactly invisible to lapse and metric but opposite tensor.
 m2,g2,p2,w2,a2,S2,_=solve(-q)
 assert np.max(abs(a-a2))<1e-12 and np.max(abs(g+g2))<1e-12
 return dict(n=n,Lbox=Lbox,tt_div_relative=[d1,d2],mass=m,min_alpha=np.min(a),min_psi=np.min(p),mass_gradient=g.tolist(),gradient_fd=fd.tolist(),hessian=hess.tolist(),hamiltonian_res=res,lapse_recovery_psi_error=np.max(abs(pr-p)),source_recovery_relative=np.linalg.norm(sr-S)/np.linalg.norm(S),opposite_TT_lapse_difference=np.max(abs(a-a2)))
print(json.dumps([test(21,5),test(31,5)],indent=2))
