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
 F,C,Cc=transform(p);qc=2*np.sin(p/2);qc[0]/=2;tc=TT(qc);phasec=np.exp(1j*np.array([(p[i]+p[j])/2 for i,j in P]));cols=[];freq=[]
 for alias in [0,1]:
  k=p.copy();k[0]=p[0]/2+alias*np.pi;q=2*np.sin(k/2);tf=TT(q);phase=np.exp(1j*np.array([(k[i]+k[j])/2 for i,j in P]));hf=np.zeros((12,2),complex);hf[::2]=phase[:,None]*tf/np.sqrt(2);hf[1::2]=np.exp(1j*k[0])*hf[::2]
  new=F@hf;J=np.vstack([np.sqrt(2)*tc.T@M@(new[:6]/phasec[:,None]),new[9:11]])
  cols.append(J);freq.extend([np.sqrt(2*(q@q))]*2)
 J=np.hstack(cols);ji=np.linalg.inv(J);K=ji.conj().T@np.diag(np.array(freq)**2)@ji;A=ji.conj().T@ji
 lo,hi=J[:2,:2],J[:2,2:];RL=lo@lo.conj().T;RH=hi@hi.conj().T;l,h=freq[0],freq[2]
 # G(s)=R_l/(s+l²)+R_h/(s+h²). K_eff=G^-1, Schur of K+s A.
 def schur(s):
  B=K+s*A;return B[:2,:2]-B[:2,2:]@np.linalg.solve(B[2:,2:],B[2:,:2])
 def cov(s):return RL/(s+l*l)+RH/(s+h*h)
 B0=cov(0);B1=RL/l**4+RH/h**4;B2=RL/l**6+RH/h**6
 E0=np.linalg.inv(B0);E1=E0@B1@E0;E2=E0@B1@E0@B1@E0-E0@B2@E0
 # normal mode gap of static plus kinetic derivative approximation
 from scipy.linalg import eigh
 eff=np.sqrt(eigh(E0,E1,eigvals_only=True));res=[]
 for a in [0,.25,1,4,16]:
  s=a*l*l;exact=np.linalg.inv(cov(s));approx=E0+s*E1;res.append(float(np.linalg.norm(exact-approx)/np.linalg.norm(exact)))
 errors=[]
 for s in [0,l*l,1,10]:
  exact=np.linalg.inv(cov(s));errors.append(np.linalg.norm(schur(s)-exact)/np.linalg.norm(exact))
 # matrix-valued spectral variance: normalized high residue is rank2 generically.
 ev=np.linalg.eigvalsh(E2)
 return dict(p=p.tolist(),low=l,high=h,approx_gaps=eff.tolist(),relative_gap_error=float(max(abs(eff-l))/l),max_schur_relative=float(max(errors)),high_residue=float(np.linalg.norm(RH)),derivative_errors=res,memory_E2_eigs=ev.tolist())
rows=[]
for ray in [[1,0,0],[1,1,0],[1,2,3]]:
 v=np.array(ray,dtype=float);v/=np.linalg.norm(v)
 for a in [.8,.4,.2,.1,.05,.025]:rows.append(calc(a*v))
rng=np.random.default_rng(20261202);random=[calc(rng.uniform(-np.pi,np.pi,3)) for _ in range(80)]
print('RESULT '+json.dumps(dict(rows=rows,random_max_gap_error=max(r['relative_gap_error'] for r in random),random_max_schur_residual=max(r['max_schur_relative'] for r in random),random_max_E2_eigenvalue=max(max(r['memory_E2_eigs']) for r in random),scope='Exact free TT Gaussian alias propagator and frequency-dependent Schur complement; derivative expansion tested. Supplied free dynamics, not interacting gravity or strict temporal locality.')),flush=True)
