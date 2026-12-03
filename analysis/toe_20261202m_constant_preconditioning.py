import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,json
from itertools import product
P=[(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]
M=np.diag([1,2,2,1,2,1]);Mi=np.diag(1/np.sqrt(np.diag(M)))
B=[]
for i,j in P:
 a=np.zeros((3,3));a[i,j]=a[j,i]=1;B.append(a)
def TT(q):
 G=np.array([[q[i]*(j==a)+q[j]*(i==a) for a in range(3)] for i,j in P]);C=np.array([q@q*np.trace(h)-q@h@q for h in B])[None,:]
 _,_,v=np.linalg.svd(np.vstack([G.T@M,C])@Mi,full_matrices=True);return Mi@v[-2:].T
def transform(p):
 x,y,z=np.exp(1j*p);I=np.eye(2);D=np.array([[-1,1],[x,-1]]);T=D+I;dy=y-1;dz=z-1;dx=(x-1)/2;Ds=[D,dy*I,dz*I];Ts=[T,y*I,z*I]
 C=np.zeros((2,12),complex)
 for a,(i,j) in enumerate(P):
  if i==j:C[:,2*a:2*a+2]=-sum(Ds[k]@Ds[k]@np.linalg.inv(Ts[k])@np.linalg.inv(Ts[i]) for k in range(3) if k!=i)
  else:C[:,2*a:2*a+2]=2*Ds[i]@Ds[j]@np.linalg.inv(Ts[i])@np.linalg.inv(Ts[j])
 R=np.zeros((12,12),complex);R[0,:2]=.5;R[1,2:4]=.5;R[1,0]=-dy/4;R[2,4:6]=.5;R[2,0]=-dz/4
 for a in range(3,6):R[a,2*a]=1
 R[6,0]=.5;R[7,2]=1;R[8,4]=1
 for a,(i,j) in enumerate(P[3:],3):
  r=2*a;R[a+6,r+1]=1;R[a+6,r]=-1
  for k,l in [(i,j),(j,i)]:
   t=1 if l==1 else 2;dd=dy if k==1 else dz;R[a+6,2*t]-=dd;R[a+6,:]+=dd*R[t,:]
  R[a+6,:]-=dx*R[a,:]
 c=C@np.linalg.inv(R);ey=dy*dy/y;ez=dz*dz/z;sig=ey+ez
 va=np.array([y*ey/4,dy*dz/8,z/2]);vn=np.array([y*(.25+ey/8),dy*dz/8,z*(.25+ez/8)])
 T2=np.eye(12,dtype=complex)
 for j in range(9):T2[9:12,j]=-vn*c[1,j]
 for j in range(9,11):T2[9:12,j]=np.eye(3)[:,j-9]-va*c[1,j]
 T2[9:12,11]=vn
 tc=[x,y,z];dc=[dx,dy,dz];Bc=np.zeros((6,6),complex);Cc=np.zeros(6,complex)
 for a,(i,j) in enumerate(P):
  if i==j:
   for k in range(3):
    if k!=i:Bc[a,P.index((k,k))]=1/tc[k]
   Cc[a]=-sum(dc[k]**2/tc[k]/tc[i] for k in range(3) if k!=i)
  else:Bc[a,a]=-2/(tc[i]*tc[j]);Cc[a]=2*dc[i]*dc[j]/tc[i]/tc[j]
 E=np.array([0,0,0,-dz**2/(y*z),2*dy*dz/(y*z),-dy**2/(y*z)])
 L=np.zeros((6,12),complex);L[:,:6]=Bc;L[0,:6]-=E/2;k=(x+1)/(4*x);L[3,11]=k/z;L[4,10]=-2*k/(y*z);L[5,9]=k/y
 F=np.linalg.solve(Bc,L@T2);v=np.linalg.inv(Bc)[:,0];u=-v/2-(x+1)/2*np.linalg.solve(Bc,L[:,9:12]@vn)
 alpha=.25-(x+1)**2*sig/(128*x);det=1+sig*alpha;e=np.eye(6)[:,0];sy=(Cc@e)*v-(Cc@v)*e
 w0,w2=F[:,9],F[:,10];ew=E@w0;w=w0+sy*2*x*alpha**2*(1-ew);beta=(det-2)*(1-ew)
 N=np.eye(12,dtype=complex);N[:6,:6]=np.eye(6)+np.outer(u,E);N[:6,9]=w;N[:6,10]=w2;N[9,:6]=E;N[9,9]=beta
 return N@np.linalg.solve(T2,R),C,Cc,sy,E,x
def sample(p):
 F,C,Cc,sy,E,x=transform(p);qc=2*np.sin(p/2);qc[0]/=2;tc=TT(qc);phasec=np.exp(1j*np.array([(p[i]+p[j])/2 for i,j in P]));cols=[]
 for alias in [0,1]:
  k=p.copy();k[0]=p[0]/2+alias*np.pi;q=2*np.sin(k/2);tf=TT(q);phase=np.exp(1j*np.array([(k[i]+k[j])/2 for i,j in P]));hf=np.zeros((12,2),complex);hf[::2]=phase[:,None]*tf/np.sqrt(2);hf[1::2]=np.exp(1j*k[0])*hf[::2]
  new=F@hf;cols.append(np.vstack([np.sqrt(2)*tc.T@M@(new[:6]/phasec[:,None]),new[9:11]]))
 return np.hstack(cols),np.sqrt(2)*tc.T@M@(sy/phasec)*x,E@(phasec[:,None]*tc)/np.sqrt(2)
def stack(points):
 z=[sample(p) for p in points];return tuple(np.stack(v) for v in zip(*z))
rng=np.random.default_rng(20261202);train=stack(rng.uniform(-np.pi,np.pi,(400,3)));test=stack(rng.uniform(-np.pi,np.pi,(1500,3)))
def evaluate(data,a,b,s1,s2):
 J,U,E=data;X=J.copy()
 X[:,:2,:]-=a*U[:,:,None]*X[:,2:3,:]
 X[:,2,:]+=b*np.einsum('ni,nij->nj',E,X[:,:2,:])
 X[:,2,:]*=s1;X[:,3,:]*=s2
 sv=np.linalg.svd(X,compute_uv=False);conds=sv[:,0]/sv[:,-1]
 return dict(max_condition=float(max(conds)),p95_condition=float(np.quantile(conds,.95)),median_condition=float(np.median(conds)),min_singular=float(sv[:,-1].min()),max_singular=float(sv[:,0].max()))
best=None
for a in np.arange(-16,5)/64:
 for b in np.arange(-8,9)/8:
  for s1 in [.25,.5,1,2]:
   for s2 in [.5,1,2]:
    r=evaluate(train,a,b,s1,s2)
    score=r['max_condition']
    if best is None or score<best[0]:best=(score,[float(a),float(b),s1,s2],r)
params=best[1]
print('RESULT '+json.dumps(dict(parameters=params,train_baseline=evaluate(train,0,0,1,1),train_optimized=best[2],test_baseline=evaluate(test,0,0,1,1),test_optimized=evaluate(test,*params),training=400,holdout=1500,scope='Two exact constraint-compatible Laurent shears plus dyadic detail rescalings; grid search for real TT conditioning. No uniform bound or optimality; conditioning depends on chosen physical coordinates.')),flush=True)
