"""Positive-definite integer polarization records: all-orders photon and Wilson bounds."""
import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh,spsolve,cg,LinearOperator
from scipy.special import ive
from itertools import product
import json,math

def trotter(N,lam,U,K,mu,h,beta=1.5,M=6):
 dt=beta/N
 I=np.eye(N);R=np.roll(I,1,axis=1);Lt=2*I-R-R.T
 A=Lt/(U*dt)+dt*K*lam*I
 B=dt*(2*np.pi)*K*np.sqrt(lam)*I
 D=dt*(mu+4*np.pi*np.pi*K)*I
 G0=np.linalg.inv(A);Q=D-B.T@G0@B;Qi=np.linalg.inv(Q)
 assert np.linalg.eigvalsh(Q)[0]>=dt*mu-1e-10
 G_eff=G0+G0@B@Qi@B.T@G0
 k_eff=K*mu/(mu+4*np.pi*np.pi*K)
 assert max(abs(G_eff-np.linalg.inv(Lt/(U*dt)+dt*k_eff*lam*I)).ravel())<1e-10
 rows=np.array(list(product(range(-M,M+1),repeat=N)),float);dr=(rows-np.roll(rows,1,axis=1)).astype(int);weights=np.prod(ive(abs(dr),2*dt*h),axis=1)*np.exp(-np.einsum('ni,ij,nj->n',rows,Q,rows)/2);weights/=sum(weights)
 cov=(rows.T*weights)@rows;assert np.linalg.eigvalsh(Qi-cov)[0]>=-1e-9
 actual=G0+G0@B@cov@B.T@G0
 assert np.linalg.eigvalsh(actual-G0)[0]>=-1e-9 and np.linalg.eigvalsh(G_eff-actual)[0]>=-1e-9
 rng=np.random.default_rng(N+7);vals=[]
 for _ in range(8):
  j=rng.normal(size=N)*.25;s=-B.T@G0@j
  # positive real generating factor and positive characteristic function
  m=float(weights@np.exp(rows@s));mc=float(weights@np.cos(rows@s));bnd=float(np.exp(.5*s@Qi@s))
  assert m>=1-1e-10 and m<=bnd+1e-9 and mc>=1/bnd-1e-9 and mc<=1+1e-10
  bare=np.exp(-.5*j@G0@j);eff=np.exp(-.5*j@G_eff@j);actual_W=bare*mc
  assert eff-1e-9<=actual_W<=bare+1e-9
  vals.append(dict(real_mgf=m,real_upper=bnd,char=mc,char_lower=1/bnd,Wilson_actual=actual_W,Wilson_lower=eff,Wilson_upper=bare))
 return dict(N=N,lambda_=lam,h=h,mu=mu,record_paths=len(rows),min_covariance_slack=float(np.linalg.eigvalsh(Qi-cov)[0]),K_eff=k_eff,max_x_covariance=float(np.linalg.eigvalsh(actual)[-1]),checks=vals)
def grid(lam,h,mu=10.,U=1.,K=1.,M=2,dy=.09,matter=False):
 # p-space oscillator? y=sqrt(lambda)*x direct position-grid, record r∈[-M,M]
 xmax=2*np.pi*M+6;Ny=int(2*xmax/dy)//2*2+1;y=np.linspace(-xmax,xmax,Ny);dy=y[1]-y[0]
 r=np.arange(-M,M+1);R=len(r);N=R*Ny
 x=np.tile(y/np.sqrt(lam),R);rv=np.repeat(r,Ny)
 Hkin=sp.diags([-np.ones(Ny-1),2*np.ones(Ny),-np.ones(Ny-1)],[-1,0,1])*U*lam/(2*dy*dy)
 H=sp.kron(sp.eye(R),Hkin,format='csr')+sp.diags(K*(np.tile(y,R)+2*np.pi*rv)**2/2+mu*rv*rv/2)
 H-=h*sp.kron(sp.diags([np.ones(R-1),np.ones(R-1)],[-1,1]),sp.eye(Ny),format='csr')
 en,V=eigsh(H,k=1,which='SA',v0=np.exp(-x*x/20)+.01,tol=1e-12);v=V[:,0];v*=np.sign(v.sum());A=H-en[0]*sp.eye(N)
 s=x*v;s-=v*(v@s);p=(A@s)/U
 m1x=s@(A@s);m0e=p@p;m1e=p@(A@p)
 # expected continuum bounds and finite-grid tolerance
 klo=K*mu/(mu+4*np.pi*np.pi*K);vlo=.5*np.sqrt(klo*lam/U);vhi=.5*np.sqrt(K*lam/U)
 assert vlo*.993<=m0e<=vhi*1.007 and abs(m1x-U/2)<.003,(lam,h,m0e,vlo,vhi,m1x)
 f=[]
 for a in (.25,.5,1.,2.):
  nu=a*np.sqrt(U*K*lam)
  z=spsolve(A+1j*nu*sp.eye(N),s)
  cx=2*np.real(s@z);ce=2*m1x/U**2-nu*nu*cx/U**2
  low=klo*lam/(nu*nu+U*klo*lam);high=K*lam/(nu*nu+U*K*lam)
  # numerical finite grid sum identity and oscillator bounds
  assert low-.006/U<=ce<=high+.006/U
  assert 1/(nu*nu/U+K*lam)-.006/lam<=cx<=1/(nu*nu/U+klo*lam)+.006/lam
  f.append(dict(nu=nu,chi_E=float(ce),lower=low,upper=high,chi_x=float(cx)))
 ret=dict(lambda_=lam,h=h,mu=mu,M=M,grid_points=Ny,dimension=N,record_variance=float(v@(rv*rv*v)),m1_x=float(m1x),electric_variance=float(m0e),variance_lower=vlo,variance_upper=vhi,frequency=f)
 if matter:
  # one charged hop dressed by projected link oscillator W=e^{i c x}; parity exchanges endpoints.
  c=.35;W=np.exp(1j*c*x);wg=W*v;w=float(np.real(v@wg));b=wg-v*np.vdot(v,wg)
  Op=LinearOperator((N,N),matvec=lambda u:A@u+v*(v@u),dtype=complex)
  z,info=cg(Op,b,rtol=1e-10,maxiter=4000);assert info==0
  selfE=float(np.real(np.vdot(b,z)))
  # H+/− = H0 ∓ t W parity, because P W P = W†
  parity=np.arange(N)[::-1];Wp=sp.csr_matrix((W,(np.arange(N),parity)),shape=(N,N))
  assert max(abs((Wp-Wp.getH()).data),default=0)<1e-10
  checked=[]
  for t in (.02,.01,.005):
   es=[]
   for sign in (-1,1):
    ea=eigsh(H+sign*t*Wp,k=1,which='SA',v0=v.astype(complex),tol=1e-11,return_eigenvectors=False)[0];es.append(ea)
   band=(es[1]-es[0])/(2*t);diag=(en[0]-(es[0]+es[1])/2)/t**2
   checked.append(dict(hop=t,dressed_hopping=band,self_energy_coeff=diag))
  assert abs(checked[-1]['dressed_hopping']-w)<1e-4 and abs(checked[-1]['self_energy_coeff']-selfE)<1e-4
  ret['matter']=dict(link_coefficient=c,Wilson_overlap=w,second_order_self_energy=selfE,finite_t=checked)
 return ret
def full_lattice(L,U,K,mu):
 x=4*np.sin(np.pi*np.arange(L)/L)**2;lam=(x[:,None,None]+x[None,:,None]+x[None,None,:]).ravel();lam=lam[lam>0];V=L**3
 kap=np.sqrt(lam);ke=K*mu/(mu+4*np.pi*np.pi*K)
 sig0=np.sqrt(U/K)*sum(1/kap)/(3*V);sig1=np.sqrt(U/ke)*sum(1/kap)/(3*V)
 k0=2*np.sin(np.pi/L);omega=k0*np.sqrt(U*K)
 return dict(L=L,U=U,K=K,mu=mu,K_eff=ke,Fisher_lower_over_sqrt_lambda=2*np.sqrt(ke/U),Fisher_upper_over_sqrt_lambda=2*np.sqrt(K/U),scaled_chi_lower=ke/(U*K+U*ke),scaled_chi_upper=1/(2*U),Wilson_overlap_lower=np.exp(-sig1/2),Wilson_overlap_upper=np.exp(-sig0/2),bare_min_omega=omega,spectral_residue_ratio_lower=np.sqrt(ke/K))
if __name__=='__main__':
 out=dict(trotter=[trotter(N,lam,1.,1.,mu,h)for N in (2,3,4)for lam,mu,h in ((.2,3.,.3),(.05,10.,2.))],grid=[grid(lam,h,M=2,dy=.05,matter=(lam==.25 and h==1.))for lam in (1.,.25,.0625)for h in (.25,1.,3.)],lattices=[full_lattice(L,U,K,mu)for L in (4,8,16,32,64)for U,K,mu in ((1.,1.,3.),(1.,1.,30.),(.5,2.,15.))])
 print(json.dumps(out,indent=2))
