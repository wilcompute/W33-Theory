import numpy as np,json
def shell(m,R,G=1,base=0):
 M=base;u=np.zeros(0,dtype=np.result_type(m));K=np.zeros((0,0),dtype=np.result_type(m));rows=[]
 for mass,r in zip(m,R):
  a=np.sqrt(1-2*G*M/r);b=a-G*mass/r
  assert a.real>0 and b.real>0
  prev=M;M=M+mass*a-G*mass*mass/(2*r)
  Kn=np.empty((len(u)+1,len(u)+1),dtype=np.result_type(m))
  Kn[:-1,:-1]=b/a*K+mass*G**2/(r*r*a**3)*np.outer(u,u)
  Kn[:-1,-1]=Kn[-1,:-1]=G/(r*a)*u;Kn[-1,-1]=G/r
  u=np.r_[b/a*u,b];K=Kn
  rows.append((prev,M,a,b,r,mass))
 return M,u,K,rows
def recover(N,R):
 r=(N[:-1]/N[1:])**2
 M=np.r_[(1-r)/(2*(1/R[:-1]-r/R[1:])),R[-1]*(1-N[-1]**2)/2]
 assert np.min(np.diff(np.r_[0,M]))>0
 return R*(np.sqrt(1-2*np.r_[0,M[:-1]]/R)-np.sqrt(1-2*M/R))
def check(m,R):
 M,u,K,rows=shell(m,R);N=np.array([r[3] for r in rows])
 for i in range(len(N)):N[i]*=np.prod([r[3]/r[2] for r in rows[i+1:]])
 assert np.max(abs(u-N))<1e-13
 mm=np.asarray(m,dtype=complex);hess=np.column_stack([shell(mm+1e-25j*e,R)[1].imag/1e-25 for e in np.eye(len(m))])
 assert np.max(abs(hess+K))<1e-12
 inv=np.linalg.inv(K); assert np.max(abs(inv[np.abs(np.arange(len(m))[:,None]-np.arange(len(m)))>1]),initial=0)<1e-8
 assert np.linalg.eigvalsh(K)[0]>0
 # radial stationary pressure: from independent Israel junction extrinsic curvatures
 pe=[]
 for i,(prev,cur,a,b,r,mi) in enumerate(rows):
  p=( (1-cur/r)/b-(1-prev/r)/a )/(8*np.pi*r)
  dR=mi*prev/(r*r*a)+mi*mi/(2*r*r)
  pe.append(abs(dR-8*np.pi*r*p*b))
 assert max(pe)<1e-12
 rec=recover(N,R);recerr=np.max(abs(rec-m));assert recerr<1e-10
 nn=N.copy();j=len(N)//2;nn[j]+=1e-7;dr=recover(nn,R)-m
 off=np.max(abs(dr[abs(np.arange(len(N))-j)>1]),initial=0)
 assert off<1e-10
 return dict(recovery_error=recerr,nonlinear_recovery_offband=float(off),m=m.tolist(),R=R.tolist(),ADM=M,binding=float(sum(m)-M),laps=N.tolist(),min_K=float(np.linalg.eigvalsh(K)[0]),inverse_offband=float(np.max(abs(inv[np.abs(np.arange(len(m))[:,None]-np.arange(len(m)))>1]),initial=0)),pressure_error=max(pe),Hessian=K.tolist(),inverse=inv.tolist())
rng=np.random.default_rng(13161);out=[]
for n in (2,5,10,30):
 m=rng.uniform(.05,.2,n);R=2+np.cumsum(rng.uniform(.5,1.5,n))
 out.append(check(m,R))
data=check(np.array([.3,.4,.6]),np.array([1.4,2.7,5.]))
print(json.dumps(dict(example=data,random=out),indent=2))
