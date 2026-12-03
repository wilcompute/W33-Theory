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
 return N@np.linalg.solve(T2,R),C,Cc
def calc(p):
 F,C,Cc=transform(p);qc=2*np.sin(p/2);qc[0]/=2;tc=TT(qc);phasec=np.exp(1j*np.array([(p[i]+p[j])/2 for i,j in P]));cols=[];freq=[];cres=0
 for alias in [0,1]:
  k=p.copy();k[0]=p[0]/2+alias*np.pi;q=2*np.sin(k/2);tf=TT(q);phase=np.exp(1j*np.array([(k[i]+k[j])/2 for i,j in P]));hf=np.zeros((12,2),complex);hf[::2]=phase[:,None]*tf/np.sqrt(2);hf[1::2]=np.exp(1j*k[0])*hf[::2]
  new=F@hf;cres=max(cres,np.max(abs(C@hf)),np.max(abs(Cc@new[:6])),np.max(abs(new[11])))
  # Physical coarse TT pair (project away any gauge part), two free detail coordinates.
  J=np.vstack([np.sqrt(2)*tc.T@M@(new[:6]/phasec[:,None]),new[9:11]])
  cols.append(J);freq.extend([np.sqrt(2*(q@q))]*2)
 J=np.hstack(cols);sv=np.linalg.svd(J,compute_uv=False);ji=np.linalg.inv(J);A=J@J.conj().T;K=ji.conj().T@np.diag(np.array(freq)**2)@ji
 lo=J[:2,:2];hi=J[:2,2:];RL=lo@lo.conj().T;RH=hi@hi.conj().T
 return dict(p=p.tolist(),low_frequency=freq[0],coarse_target=float(np.sqrt(2*(qc@qc))),high_frequency=freq[2],low_residue_eigs=np.linalg.eigvalsh(RL).tolist(),high_residue_eigs=np.linalg.eigvalsh(RH).tolist(),physical_min_singular=float(sv[-1]),physical_max_singular=float(sv[0]),kinetic_mix=float(np.linalg.norm(A[:2,2:])),stiffness_mix=float(np.linalg.norm(K[:2,2:])),constraint_residual=float(cres))
rows=[]
for ray in [[1,0,0],[1,1,0],[1,2,3]]:
 v=np.array(ray,dtype=float);v/=np.linalg.norm(v)
 for a in [.4,.2,.1,.05,.025,.0125]:rows.append(calc(a*v))
# generic sampled momenta
rng=np.random.default_rng(20261202);samples=[calc(rng.uniform(-np.pi,np.pi,3)) for _ in range(120)]
print('RESULT '+json.dumps(dict(rows=rows,random_samples=len(samples),random_min_singular=min(r['physical_min_singular'] for r in samples),random_max_singular=max(r['physical_max_singular'] for r in samples),max_constraint_residual=max(r['constraint_residual'] for r in rows+samples),scope='Actual full local canonical split applied to supplied free real TT comparator; normalized coarse field sqrt2, detail coordinates as constructed. Exact pole decomposition for each fixed momentum from linear transformation; numerical sample, not interacting fixed point or uniform norm certificate.')),flush=True)
