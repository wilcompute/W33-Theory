"""Pure-quartic two-mirror cells: entangled gap, charge transfer and staggered particle-hole response."""
import numpy as np,itertools as it,json
from scipy.sparse import csr_matrix,eye,diags,kron
from scipy.linalg import eigh
N=10;n=1<<N;q0=(-9,-5,-1,7,8);q=np.repeat(q0,2)
def make(j,N):
 n=1<<N;cols=[x for x in range(n) if x>>j&1];rows=[x^(1<<j) for x in cols]
 return csr_matrix(([(-1)**((x&((1<<j)-1)).bit_count()) for x in cols],(rows,cols)),shape=(n,n),dtype=float)
c=[make(j,N) for j in range(N)];d=[x.T for x in c];I=eye(n,format='csr')
p=[d[2*i]@d[2*i+1] for i in range(5)]
B=lambda i,j:d[2*i]@d[2*j+1]-d[2*i+1]@d[2*j]
F=lambda i,j:d[2*i]@c[2*j]+d[2*i+1]@c[2*j+1]
T=[B(0,1)@p[3],p[4]@F(0,3),B(0,3)@p[2].T,B(0,2)@p[1].T,B(1,3)@p[2]]
E=[x+x.T for x in T];H4=-sum(E[1:],E[0]);n4=d[8]@c[8]+d[9]@c[9]-I;H6=n4@E[0]
charge=np.array([sum(q[j] for j in range(N) if x>>j&1) for x in range(n)]);Q=diags(charge.astype(float))
Splus=sum((d[2*i]@c[2*i+1] for i in range(5)),csr_matrix((n,n)))
Sz=np.array([sum((1 if j%2==0 else -1)/2 for j in range(N) if x>>j&1) for x in range(n)])
S2=Splus.T@Splus+diags(Sz*(Sz+1));par=diags([float((-1)**i.bit_count()) for i in range(n)])
H=H4+H6/2+40*(Q@Q+S2)
neutral=np.where(charge==0)[0];w,u=eigh(H[neutral,:][:,neutral].toarray());E0=float(w[0]);gap=float(w[1]-w[0]);psi=np.zeros(n);psi[neutral]=u[:,0]
gaplo=1010/1081;assert gap>gaplo and abs(E0+2.521459251)<1e-8
import sympy as sy
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import lobpcg,cg
# pure onsite quartic doublet
Hq=H4+40*(Q@Q+S2)
w,u=eigh(Hq[neutral,:][:,neutral].toarray());assert abs(w[0]+2)<1e-12 and abs(w[1]+2)<1e-12
assert w[2]-w[0]>1.267
U0=np.zeros((n,2));U0[neutral,:]=u[:,:2]
G0=sy.diag(1,2,2,2,2,1);A0=sy.Matrix([[0,-2,-2,0,0,0],[-1,0,1,-1,0,0],[-1,1,0,0,1,0],[0,-1,0,0,1,1],[0,0,1,1,0,1],[0,0,0,2,2,0]])
P0=sy.Matrix.hstack(*(A0+2*sy.eye(6)).nullspace())
occ=[(0,0,0,0,0),(0,1,2,1,0),(1,1,0,2,0),(1,1,2,0,2),(2,1,0,1,2),(2,2,2,2,2)]
def proj(j):
 D=sy.diag(*[x[j]-1 for x in occ]);return (P0.T*G0*P0).inv()*P0.T*G0*D*P0
X=proj(0);Y=proj(1)-X/2
assert X*Y+Y*X==sy.zeros(2) and X*X==sy.Rational(2,9)*sy.eye(2) and Y*Y==sy.Rational(1,18)*sy.eye(2)
eff=sy.kronecker_product(X,X)+4*sy.kronecker_product(Y,Y)
assert eff.eigenvals()=={-sy.Rational(4,9):1,0:2,sy.Rational(4,9):1}
d0=3-np.sqrt(3)
assert 4/9-100*.002/(d0-20*.002)>.25
# Build full CAR 20-mode relevant charge and Sz sector matrices; mirror density coupling diagonal.
Hc=Hq.tocsc();idxa={}
for a in range(n):idxa.setdefault((int(charge[a]),int(round(2*Sz[a]))),[]).append(a)
occ0=np.array([(x&1)+((x>>1)&1)-1 for x in range(n)],float)
occ1=np.array([((x>>2)&1)+((x>>3)&1)-1 for x in range(n)],float);occY=occ1-occ0/2
def sector(qtot,sz2):
 states=[a|(b<<N) for a in range(n) for b in idxa.get((qtot-int(charge[a]),sz2-int(round(2*Sz[a]))),[])]
 ix={x:i for i,x in enumerate(states)};dim=len(states)
 rows=[];cols=[];data=[];VR=[];VC=[];VD=[];ds=[];qa=[]
 for col,x in enumerate(states):
  a=x&(n-1);b=x>>N
  ds.append(occ0[a]*occ0[b]+4*occY[a]*occY[b]);qa.append(float(charge[a]))
  for site,y in [(0,a),(1,b)]:
   for pidx in range(Hc.indptr[y],Hc.indptr[y+1]):
    yp=Hc.indices[pidx];xp=(yp|(b<<N)) if site==0 else (a|(yp<<N))
    rows.append(ix[xp]);cols.append(col);data.append(Hc.data[pidx])
  for j in range(N):
   i=j;h=N+j;occ_i=(x>>i)&1;occ_h=(x>>h)&1
   if occ_i==occ_h:continue
   xp=x^(1<<i)^(1<<h);sgn=(-1)**((x&(((1<<h)-1)^((1<<(i+1))-1))).bit_count())
   VR.append(ix[xp]);VC.append(col);VD.append(sgn)
 A=coo_matrix((data,(rows,cols)),shape=(dim,dim)).tocsr()
 V=coo_matrix((VD,(VR,VC)),shape=(dim,dim)).tocsr()
 return A,V,diags(ds),states,ix,np.array(qa)
sec={(0,0):sector(0,0)}
A,V,D,states,ix,qa=sec[(0,0)]
Pprod=np.column_stack([np.array([U0[x&(n-1),i]*U0[x>>N,j] for x in states]) for i,j in it.product(range(2),repeat=2)])
assert np.linalg.norm(Pprod.T@Pprod-np.eye(4))<1e-12 and np.linalg.norm(A@Pprod+4*Pprod)<1e-12
controls=[];greens=[]
for J,t in [(.001,0.),(.002,0.),(.002,1e-5),(.002,.001),(.01,.01),(.02,.05),(.05,.1)]:
 HH=A+J*D+t*V
 lb=-4-10*J-10*abs(t)-.01
 pre=diags(1/(HH.diagonal()-lb));init=Pprod+1e-7*np.random.default_rng(123).normal(size=Pprod.shape)
 ev,U=lobpcg(HH,init,M=pre,largest=False,tol=1e-9,maxiter=350)
 order=np.argsort(ev);ev=ev[order];U=U[:,order];ground=U[:,0];res=float(np.linalg.norm(HH@ground-ev[0]*ground))
 assert res<1e-5
 var=float(np.sum(qa*qa*abs(ground)**2));mean=float(np.sum(qa*abs(ground)**2))
 assert abs(mean)<1e-4
 gap=float(ev[1]-ev[0]);assert gap>0
 rigorous=J/4-20*t if J<=.002 and t<J/80 else None
 if rigorous is not None:assert gap>=rigorous-1e-8
 # Bell singlet fidelity within atom ground doublets
 bell=np.array([0.,1.,-1.,0.])/np.sqrt(2);bell_fid=float(abs((Pprod@bell)@ground)**2)
 controls.append(dict(J=J,t=t,neutral_gap=gap,ground_energy=float(ev[0]),residual=res,local_charge_mean=mean,local_charge_variance=var,bell_fidelity=bell_fid,rigorous_global_gap_lb=rigorous))
 print("ground",J,t,gap,var,res,flush=True,file=__import__('sys').stderr)
 # normal Green 0 at small guaranteed gap and two intermediate cases, all five up spin channels
 if (J,t) not in [(.002,1e-5),(.01,.01),(.05,.1)]:continue
 for f in range(5):
  j=2*f;qp=int(q[j]);pkey=(qp,1);mkey=(-qp,-1)
  for key in [pkey,mkey]:
   if key not in sec:sec[key]=sector(*key)
  response=[]
  for key,addition in [(pkey,True),(mkey,False)]:
   a0,v0,d0mat,st0,ix0,_=sec[key];KK=a0+J*d0mat+t*v0-ev[0]*eye(len(st0),format='csr')
   pre=diags(1/KK.diagonal());vectors=[]
   for site in [0,1]:
    jj=j+site*N;vec=np.zeros(len(st0))
    for col,x in enumerate(states):
     occupied=bool(x>>jj&1)
     if occupied==addition:continue
     xp=x^(1<<jj);sg=(-1)**((x&((1<<jj)-1)).bit_count())
     vec[ix0[xp]]+=sg*ground[col]
    vectors.append(vec)
   solutions=[]
   for vec in vectors:
    z,info=cg(KK,vec,M=pre,rtol=1e-11,atol=1e-13,maxiter=5000)
    assert info==0 and np.linalg.norm(KK@z-vec)<1e-8
    solutions.append(z)
   response.append(np.array(vectors)@np.array(solutions).T)
  green=response[1]-response[0]
  assert np.max(abs(green-green.T))<1e-8
  greens.append(dict(J=J,t=t,flavor_charge=qp,green0=green.tolist(),diagonal_max=float(max(abs(np.diag(green)))),cross=float(green[0,1])))
assert max(x["diagonal_max"] for x in greens)<1e-9
va=next(x["local_charge_variance"] for x in controls if x["J"]==.002 and x["t"]==1e-5)
vb=next(x["local_charge_variance"] for x in controls if x["J"]==.002 and x["t"]==.001)
assert abs(vb/va/1e4-1)<.01
assert min(x["bell_fidelity"] for x in controls)>.99
print(json.dumps(dict(projected_X=str(X),projected_Y=str(Y),projected_interaction_spectrum={"-4/9":1,"0":2,"4/9":1},rigorous_dimer_gap="J/4 for 0<J<=.002",full_Fock_dimension=1<<(2*N),neutral_sector_dim=len(states),controls=controls,green_controls=greens,charge_variance_t_squared_ratio=vb/va/1e4,scope="actual two-cell pure-quartic interacting mirror cluster, staggered PH and charge transfer; not full 3D continuum"),indent=2))
