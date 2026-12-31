"""Odd-cylinder projective LSM with genuine local spin-singlet pair transfer."""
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
# Exact even spin-singlet dimension (allow ALL local charges).
from math import comb
counts=[comb(5,m)*2**(5-m)*comb(m,m//2)//(m//2+1) for m in [0,2,4]]
assert counts==[32,80,20]
even_ids=[i for i in range(n) if i.bit_count()%2==0]
se=np.linalg.eigvalsh(S2[even_ids,:][:,even_ids].toarray());assert sum(abs(se)<1e-10)==132
# Explicit matching of local antiunitary C^2=-I on the even-singlet subspace.
Cmat=I
for j in range(N):Cmat=Cmat@(c[j]-d[j])
assert np.max(abs((Cmat@Cmat+I).data),initial=0)==0
assert np.max(abs((Cmat@Hq@Cmat.T-Hq).data),initial=0)==0
assert np.max(abs((Cmat@S2@Cmat.T-S2).data),initial=0)==0
# Pair hopping sign certificate for arbitrary occupation inputs, adjacent spin pair per cell.
def car(x,j,creation):
 bit=(x>>j)&1
 if bit==creation:return None
 return x^(1<<j),(-1)**((x&((1<<j)-1)).bit_count())
def prodcar(x,ops):
 sgn=1
 for j,cr in reversed(ops):
  z=car(x,j,cr)
  if z is None:return None
  x,f=z;sgn*=f
 return x,sgn
# full two-cell CAR occupation sectors, even parity on both sites (or other specified parities).
Hc=Hq.tocsc();idxa={}
for a in range(n):idxa.setdefault((int(charge[a]),int(round(2*Sz[a])),a.bit_count()%2),[]).append(a)
occ0=np.array([(x&1)+((x>>1)&1)-1 for x in range(n)],float)
occ1=np.array([((x>>2)&1)+((x>>3)&1)-1 for x in range(n)],float);occY=occ1-occ0/2
def sector(qtot,sz2,pa=0,pb=0):
 states=[a|(b<<N) for a in range(n) if a.bit_count()%2==pa for b in idxa.get((qtot-int(charge[a]),sz2-int(round(2*Sz[a])),pb),[])]
 ix={x:i for i,x in enumerate(states)};dim=len(states)
 rows=[];cols=[];data=[];VR=[];VC=[];VD=[];ds=[];qa=[]
 for col,x in enumerate(states):
  a=x&(n-1);b=x>>N
  ds.append(occ0[a]*occ0[b]+4*occY[a]*occY[b]);qa.append(float(charge[a]))
  for site,y in [(0,a),(1,b)]:
   for pidx in range(Hc.indptr[y],Hc.indptr[y+1]):
    yp=Hc.indices[pidx];xp=(yp|(b<<N)) if site==0 else (a|(yp<<N))
    rows.append(ix[xp]);cols.append(col);data.append(Hc.data[pidx])
  for f in range(5):
   i=2*f;j=N+i; oa=(x>>i)&3;ob=(x>>j)&3
   if (oa,ob) not in [(0,3),(3,0)]:continue
   ops=[(i,True),(i+1,True),(j+1,False),(j,False)] if oa==0 else [(j,True),(j+1,True),(i+1,False),(i,False)]
   xp,sgn=prodcar(x,ops);assert sgn==1
   VR.append(ix[xp]);VC.append(col);VD.append(sgn)
 A=coo_matrix((data,(rows,cols)),shape=(dim,dim)).tocsr()
 V=coo_matrix((VD,(VR,VC)),shape=(dim,dim)).tocsr()
 return A,V,diags(ds),states,ix,np.array(qa)
sec={(0,0,0,0):sector(0,0,0,0)}
A,V,D,states,ix,qa=sec[(0,0,0,0)]
Pprod=np.column_stack([np.array([U0[x&(n-1),i]*U0[x>>N,j] for x in states]) for i,j in it.product(range(2),repeat=2)])
assert np.linalg.norm(Pprod.T@Pprod-np.eye(4))<1e-12 and np.linalg.norm(A@Pprod+4*Pprod)<1e-12
controls=[];pairgreens=[];single=[]
for J,t in [(.002,0.),(.002,1e-5),(.002,.001),(.01,.01),(.05,.1),(.05,.5)]:
 HH=A+J*D+t*V
 lb=-4-10*J-5*abs(t)-.01
 pre=diags(1/(HH.diagonal()-lb));init=Pprod+1e-7*np.random.default_rng(123).normal(size=Pprod.shape)
 ev,U=lobpcg(HH,init,M=pre,largest=False,tol=1e-9,maxiter=350)
 order=np.argsort(ev);ev=ev[order];U=U[:,order];ground=U[:,0];res=float(np.linalg.norm(HH@ground-ev[0]*ground))
 assert res<1e-5
 var=float(np.sum(qa*qa*abs(ground)**2));mean=float(np.sum(qa*abs(ground)**2));pair_coherence=float(ground@V@ground)
 assert abs(mean)<1e-4
 gap=float(ev[1]-ev[0]);assert gap>0
 rigorous=J/4-10*t if J<=.002 and t<J/40 else None
 if rigorous is not None:assert gap>=rigorous-1e-8
 bell=np.array([0.,1.,-1.,0.])/np.sqrt(2);bell_fid=float(abs((Pprod@bell)@ground)**2)
 controls.append(dict(J=J,t=t,neutral_even_sector_gap=gap,ground_energy=float(ev[0]),residual=res,local_charge_mean=mean,local_charge_variance=var,pair_hopping_expectation=pair_coherence,bell_fidelity=bell_fid,rigorous_global_gap_lb=rigorous))
 print("ground",J,t,gap,var,pair_coherence,res,flush=True,file=__import__('sys').stderr)
 if (J,t) not in [(.002,1e-5),(.01,.01),(.05,.1)]:continue
 # pair addition/removal resolvent matrices (coherent charge-2q response).
 for f in range(5):
  j=2*f;qp=int(q[j]);response=[]
  for addition in [True,False]:
   key=(2*qp if addition else -2*qp,0,0,0)
   if key not in sec:sec[key]=sector(*key)
   a0,v0,d0mat,st0,ix0,_=sec[key];KK=a0+J*d0mat+t*v0-ev[0]*eye(len(st0),format='csr')
   pre=diags(1/KK.diagonal());vectors=[]
   for site in [0,1]:
    jj=j+site*N;vec=np.zeros(len(st0));ops=[(jj,True),(jj+1,True)] if addition else [(jj+1,False),(jj,False)]
    for col,x in enumerate(states):
     zz=prodcar(x,ops)
     if zz is not None:
      xp,sg=zz;vec[ix0[xp]]+=sg*ground[col]
    vectors.append(vec)
   solutions=[]
   for vec in vectors:
    z,info=cg(KK,vec,M=pre,rtol=1e-11,atol=1e-13,maxiter=5000)
    assert info==0 and np.linalg.norm(KK@z-vec)<1e-8
    solutions.append(z)
   response.append(np.array(vectors)@np.array(solutions).T)
  # Bosonic static pair susceptibility is sum of addition and removal; unlike normal fermion G.
  pairchi=response[0]+response[1]
  pairgreens.append(dict(J=J,t=t,flavor_charge=qp,pair_response=pairchi.tolist(),cross=float(pairchi[0,1])))
 # Single-electron Green same site (q=-1 spin up only); offsite identically zero by independent parity sectors.
 j=4;qp=int(q[j]);resps=[]
 for addition in [True,False]:
  key=(qp if addition else -qp,1 if addition else -1,1,0)
  if key not in sec:sec[key]=sector(*key)
  a0,v0,d0mat,st0,ix0,_=sec[key];KK=a0+J*d0mat+t*v0-ev[0]*eye(len(st0),format='csr')
  vec=np.zeros(len(st0))
  for col,xx in enumerate(states):
   zz=car(xx,j,addition)
   if zz is not None:
    xp,sg=zz;vec[ix0[xp]]+=sg*ground[col]
  z,info=cg(KK,vec,M=diags(1/KK.diagonal()),rtol=1e-11,atol=1e-13,maxiter=5000);assert info==0
  resps.append(float(vec@z))
 single.append(dict(J=J,t=t,normal_diagonal=resps[1]-resps[0],normal_cross_exact=0.))
 assert abs(resps[1]-resps[0])<1e-9
va=next(x["local_charge_variance"] for x in controls if x["J"]==.002 and x["t"]==1e-5)
vb=next(x["local_charge_variance"] for x in controls if x["J"]==.002 and x["t"]==.001)
assert abs(vb/va/1e4-1)<.01
# Independent higher-dimensional construction: exact local doublet-projected Wen plaquette.
# Global operators vanish on complement of the onsite doublet.
P=U0@U0.T;Xd=3/np.sqrt(2)*U0@(U0.T@np.diag(occ0)@U0)@U0.T
Zd=6/np.sqrt(2)*U0@(U0.T@np.diag(occY)@U0)@U0.T
assert np.linalg.norm(Xd@Xd-P)<1e-12 and np.linalg.norm(Zd@Zd-P)<1e-12 and np.linalg.norm(Xd@Zd+Zd@Xd)<1e-12
assert np.linalg.norm(Hq@Xd-Xd@Hq)<1e-10 and np.linalg.norm(Hq@Zd-Zd@Hq)<1e-10
# Pauli binary rank and relation signs, all full plaquette products.
wen=[]
for Lx in range(3,9):
 for Ly in range(3,9):
  ns=Lx*Ly
  def idx(i,j):return (i%Lx)*Ly+(j%Ly)
  terms=[]
  for i,j in it.product(range(Lx),range(Ly)):
   xx=(1<<idx(i,j))|(1<<idx(i+1,j+1));zz=(1<<idx(i+1,j))|(1<<idx(i,j+1));terms.append((xx,zz))
  for (x1,z1),(x2,z2) in it.combinations(terms,2):assert ((x1&z2).bit_count()+(z1&x2).bit_count())%2==0
  basis={};rank=0;rels=[]
  for iterm,(xx,zz) in enumerate(terms):
   sign=0;tag=1<<iterm
   while xx or zz:
    v=xx|(zz<<ns);p=v.bit_length()-1
    if p not in basis:basis[p]=(xx,zz,sign,tag);rank+=1;break
    x1,z1,s1,t1=basis[p];sign^=s1^((zz&x1).bit_count()%2);xx^=x1;zz^=z1;tag^=t1
   else:assert sign==0;rels.append(tag.bit_count())
  gsd=4 if (Lx%2==Ly%2==0) else 2
  assert 2**(ns-rank)==gsd
  wen.append(dict(Lx=Lx,Ly=Ly,stabilizer_rank=rank,ground_deg=gsd,positive_relation_weights=rels))
print(json.dumps(dict(even_spin_singlet_counts=counts,local_dim=132,canonical_PH_square=-1,odd_cylinder_widths=[{"Ly":y,"Lz":z,"supersite_dim":str(132**(y*z)),"PH_square":(-1)**(y*z)} for y,z in [(1,1),(2,3),(3,3),(3,5),(5,5)]],full_Fock_dimension=1<<(2*N),neutral_even_sector_dim=len(states),controls=controls,pair_response_controls=pairgreens,single_electron_green=single,charge_variance_t_squared_ratio=vb/va/1e4,wen_plaquette=wen,scope="full interacting two-cell pair transfer; odd-cylinder exact LSM for density and pair hopping, not full Wilson surface"),indent=2))
