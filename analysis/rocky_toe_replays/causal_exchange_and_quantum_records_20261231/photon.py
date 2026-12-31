"""Finite quantum-link polarization records and all-orders acoustic sandwich."""
import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh,spsolve,cg,LinearOperator
from itertools import product
import json,math
def Qchain(l):
 D=np.zeros((l-1,l),int)
 for i in range(l-1):D[i,i]=1;D[i,i+1]=-1
 return np.eye(l,dtype=int)+D.T@D
def local_algebra():
 X=np.roll(np.eye(3),1,axis=0);w=np.exp(2j*np.pi/3);Z=np.diag([1,w,w*w]);P=[sum(w**(-j*k)*np.linalg.matrix_power(Z,k)for k in range(3))/3 for j in range(3)]
 R=P[2]-P[0];Splus=np.sqrt(2)*X@(np.eye(3)-P[2]);Sminus=Splus.conj().T
 assert np.max(abs(R@Splus-Splus@R-Splus))<1e-12
 assert np.max(abs(Splus@Sminus-Sminus@Splus-2*R))<1e-12
 J=np.array([[1,0,0],[0,2**-.5,0],[0,2**-.5,0],[0,0,1]])
 sX=np.array([[0,1],[1,0]]);sZ=np.diag([-1.,1.]);Rx=(np.kron(sZ,np.eye(2))+np.kron(np.eye(2),sZ))/2;Mx=np.kron(sX,np.eye(2))+np.kron(np.eye(2),sX)
 assert max(abs((Rx@J-J@R)).ravel())<1e-12 and max(abs((Mx@J-J@(Splus+Sminus))).ravel())<1e-12
 # full finite gauge capacitor with endpoint charges N_s=R,N_t=-R
 states=np.array(list(product((-1,0,1),repeat=3)));keep=states[(states[:,0]==states[:,1])&(states[:,2]==-states[:,1])]
 assert len(keep)==3
 checks=0
 for z in keep:
  for s in (-1,1):
   y=z+s*np.array([1,1,-1])
   if max(abs(y))<=1:assert any(np.all(keep==y,axis=1));checks+=1
 return dict(weyl_commutator_error=float(max(abs(R@Splus-Splus@R-Splus).ravel())),triplet_check_error=float(max(abs(Mx@J-J@(Splus+Sminus)).ravel())),Gauss_basis=len(keep),signed_shifts=checks,wrap_amplitude=float(abs(Splus[0,2])))
def spin_path(N,h,dt):
 # sum two independent symmetric spin histories to each integer r history
 hist=np.array(list(product((-1,1),repeat=N)),int);diff=hist!=np.roll(hist,1,axis=1)
 wt=np.prod(np.where(diff,np.sinh(dt*h),np.cosh(dt*h)),axis=1)
 records={}
 for i,a in enumerate(hist):
  for j,b in enumerate(hist):
   r=tuple(((a+b)//2).tolist());records[r]=records.get(r,0.)+wt[i]*wt[j]
 rows=np.array(list(records));weights=np.array(list(records.values()))
 # exact positivity of Fourier symbol by squared single-spin characteristic, plus controls
 rng=np.random.default_rng(N+4)
 res=[]
 for theta in rng.uniform(-np.pi,np.pi,(25,N)):
  c=np.dot(wt,np.exp(.5j*(hist@theta)));D=np.dot(weights,np.exp(1j*(rows@theta)))
  assert abs(c.imag)<1e-10 and abs(D-c*c)<1e-8 and D.real>=-1e-9
  res.append(D.real/weights.sum())
 return rows,weights,dict(N=N,h=h,paths=len(rows),min_normalized_Fourier=float(min(res)),one_time_triplet_trace_fourier_at_pi=-1,even_copy_trace_fourier_at_pi=0)
def trotter(N,l,lam,h,U=1.,K=1.,beta=1.5):
 dt=beta/N;I=np.eye(N);R=np.roll(I,1,axis=1);Lt=2*I-R-R.T;Q=Qchain(l);mu=U/np.linalg.inv(Q)[0,0]
 A=Lt/(U*dt)+dt*K*lam*I;P=np.zeros((N,N*l))
 for i in range(N):P[i,i*l]=1
 B=dt*2*np.pi*K*np.sqrt(lam)*P;D=dt*(U*np.kron(I,Q)+4*np.pi*np.pi*K*P.T@P)
 G0=np.linalg.inv(A);S=D-B.T@G0@B;Si=np.linalg.inv(S);G_eff=G0+G0@B@Si@B.T@G0
 ke=K*mu/(mu+4*np.pi*np.pi*K)
 assert max(abs(G_eff-np.linalg.inv(Lt/(U*dt)+dt*ke*lam*I)).ravel())<1e-9
 base,w0,fourier=spin_path(N,h,dt)
 ii=np.array(list(product(range(len(base)),repeat=l))); rows=base[ii].transpose(0,2,1).reshape(-1,N*l); w=np.prod(w0[ii],axis=1)*np.exp(-np.einsum('ni,ij,nj->n',rows,S,rows)/2);w/=w.sum()
 cov=(rows.T*w)@rows;actual=G0+G0@B@cov@B.T@G0
 assert np.linalg.eigvalsh(Si-cov)[0]>=-1e-9 and np.linalg.eigvalsh(G_eff-actual)[0]>=-1e-9
 rng=np.random.default_rng(69);out=[]
 for j in rng.normal(size=(8,N))*.4:
  t=-B.T@G0@j;m=float(w@np.exp(rows@t));cc=float(w@np.cos(rows@t));bb=float(np.exp(.5*t@Si@t));bare=np.exp(-j@G0@j/2);low=np.exp(-j@G_eff@j/2)
  assert m<=bb+1e-9 and cc>=1/bb-1e-9 and low<=bare*cc+1e-9
  out.append(dict(mgf=m,mgf_upper=bb,characteristic=cc,characteristic_lower=1/bb,Wilson_actual=float(bare*cc),Wilson_lower=float(low),Wilson_upper=float(bare)))
 return dict(N=N,length=l,record_paths=len(rows),spin_fourier=fourier,mu=float(mu),K_eff=float(ke),checks=out)
def grid(l,lam,h,U=1.,K=1.,dy=.065):
 Q=Qchain(l);mu=U/np.linalg.inv(Q)[0,0];ke=K*mu/(mu+4*np.pi*np.pi*K)
 ymax=2*np.pi+5;Ny=int(2*ymax/dy)//2*2+1;y=np.linspace(-ymax,ymax,Ny);dy=y[1]-y[0]
 rows=np.array(list(product((-1,0,1),repeat=l)));R=len(rows);idx={tuple(r):i for i,r in enumerate(rows)}
 diag=U*np.einsum('ni,ij,nj->n',rows,Q,rows)/2;z=np.repeat(rows[:,0],Ny);x=np.tile(y/np.sqrt(lam),R);N=R*Ny
 Hkin=sp.diags([-np.ones(Ny-1),2*np.ones(Ny),-np.ones(Ny-1)],[-1,0,1])*U*lam/(2*dy*dy)
 H=sp.kron(sp.eye(R),Hkin,format='csr')+sp.diags(K*(np.tile(y,R)+2*np.pi*z)**2/2+np.repeat(diag,Ny))
 rr=[];cc=[]
 for i,r in enumerate(rows):
  for j in range(l):
   for s in (-1,1):
    q=r.copy();q[j]+=s
    if tuple(q) in idx:rr.append(idx[tuple(q)]);cc.append(i)
 H-=h*np.sqrt(2)*sp.kron(sp.csr_matrix((np.ones(len(rr)),(rr,cc)),shape=(R,R)),sp.eye(Ny),format='csr')
 en,V=eigsh(H,k=1,which='SA',v0=np.exp(-x*x/20)+.01,tol=1e-12);v=V[:,0];v*=np.sign(v.sum());A=H-en[0]*sp.eye(N)
 s=x*v;s-=v*(v@s);p=(A@s)/U;m1x=s@(A@s);m0e=p@p
 vlo=.5*np.sqrt(ke*lam/U);vhi=.5*np.sqrt(K*lam/U)
 assert vlo*.99<=m0e<=vhi*1.01 and abs(m1x-U/2)<.006,(l,lam,h,m0e,vlo,vhi,m1x)
 out=[]
 for a in (.25,.5,1.,2.):
  nu=a*np.sqrt(U*K*lam);cx=2*np.real(s@spsolve(A+1j*nu*sp.eye(N),s));ce=2*m1x/U**2-nu*nu*cx/U**2
  low=ke*lam/(nu*nu+U*ke*lam);high=K*lam/(nu*nu+U*K*lam)
  assert low-.01/U<=ce<=high+.01/U
  out.append(dict(nu=nu,chi_E=float(ce),lower=float(low),upper=float(high)))
 return dict(length=l,lambda_=lam,h=h,mu=float(mu),grid_points=Ny,dimension=N,record_variance=float(v@(z*z*v)),electric_variance=float(m0e),variance_lower=float(vlo),variance_upper=float(vhi),m1_x=float(m1x),frequency=out)
def cell():
 out=[]
 for K,mu in ((1.,0.),(1.,1.),(.1,1.)):
  a=(mu+4*np.pi*np.pi*K)/2;R=np.diag([-1.,0.,1.]);M=np.sqrt(2)*(np.diag(np.ones(2),1)+np.diag(np.ones(2),-1));crit=a/4*np.sqrt((1+np.sqrt(2))**2-1);maxchi=2*(3-2*np.sqrt(2))/a
  for h in (0.01,0.1,1.,crit,10.,100.):
   H=a*R@R-h*M;ev,V=la.eigh(H);psi=V[:,0];chi=2*np.sum((V[:,1:].T@R@psi)**2/(ev[1:]-ev[0]));d=np.sqrt(a*a+16*h*h);theory=2*(d-a)/(d*(a+d))
   assert abs(chi-theory)<1e-12 and chi<=maxchi+1e-12
   ke=K-(2*np.pi*K)**2*chi;bound=K*(1-4*(3-2*np.sqrt(2)))
   assert ke>=bound-1e-12
   out.append(dict(K=K,mu=mu,h=float(h),chi=float(chi),max_chi=float(maxchi),relaxed_K=float(ke),K_bound=float(bound)))
 return out

def quantum_chain(l,h,U=1.):
 Q=Qchain(l);rows=np.array(list(product((-1,0,1),repeat=l)));D=len(rows);idx={tuple(z):i for i,z in enumerate(rows)}
 diag=U*np.einsum('ni,ij,nj->n',rows,Q,rows)/2
 rr=[];cc=[]
 for i,r in enumerate(rows):
  for j in range(l):
   for s in (-1,1):
    z=r.copy();z[j]+=s
    if tuple(z) in idx:rr.append(idx[tuple(z)]);cc.append(i)
 H=sp.diags(diag)-h*np.sqrt(2)*sp.csr_matrix((np.ones(len(rr)),(rr,cc)),shape=(D,D))
 ev,V=eigsh(H,k=1,which='SA',v0=np.arange(D,dtype=float)+1,tol=1e-11);v=V[:,0];v*=np.sign(v.sum());A=H-ev[0]*sp.eye(D)
 X=rows*v[:,None];X-=v[:,None]*(v@X)
 Ap=LinearOperator((D,D),matvec=lambda w:A@w+v*(v@w))
 xi=[]
 for j in range(l):
  z,info=cg(Ap,X[:,j],rtol=1e-10,maxiter=2000);assert info==0
  xi.append(2*X.T@z)
 xi=np.array(xi).T;cont=np.linalg.inv(U*Q);slack=np.linalg.eigvalsh(cont-xi)[0];assert slack>=-1e-8
 return dict(length=l,h=h,dimension=D,ground_energy=float(ev[0]),chi11=float(xi[0,0]),classical_cap=float(cont[0,0]),ratio=float(xi[0,0]/cont[0,0]),min_matrix_slack=float(slack),profile=xi[:,0].tolist(),classical_profile=cont[:,0].tolist())

if __name__=='__main__':
 out=dict(quantum_chain=[quantum_chain(l,h)for l in (1,2,3,4,6,8)for h in (.1,.5,1.,3.)],algebra=local_algebra(),path=[trotter(N,l,lam,h)for N,l in ((2,1),(3,1),(2,3),(3,3))for lam,h in ((.2,.4),(.05,2.))],grid=[grid(l,lam,h)for l in (1,3) for lam in (1.,.25)for h in (.4,2.)],cell=cell())
 print(json.dumps(out,indent=2))
