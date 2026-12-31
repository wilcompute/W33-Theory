"""Strong-coupling interacting boundary free-energy bounds and charge response."""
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
from scipy.special import logsumexp
# Uniform massive normal band bound, exact s²+(1-M)²>=1.
rng=np.random.default_rng(135);normal=[]
for L in [2,4,8,16,32]:
 for k in [np.pi*np.array(b) for b in it.product([0,1],repeat=3)]+[rng.uniform(-np.pi,np.pi,size=3) for _ in range(24)]:
  x=1-np.cos(k);s2=np.sum(np.sin(k)**2);M=sum(x)
  Tmat=np.zeros((L-1,L))
  for j in range(L-1):Tmat[j,j]=-M;Tmat[j,j+1]=1
  sv=np.linalg.svd(Tmat,compute_uv=False)
  lb=s2+(1-M)**2;identity=1+2*sum(x[i]*x[j] for i,j in it.combinations(range(3),2))
  assert abs(lb-identity)<1e-12 and lb>=1-1e-12 and min(sv)>=abs(1-M)-1e-12
  mg=float(np.sqrt(s2+min(sv)**2));assert mg>=1-1e-12
  normal.append(dict(L=L,k=k.tolist(),exact_lower=lb,massive_min=mg))
# Strong projected unpaired branch relocation and oriented chirality census.
relocate=[]
for L in [2,4,8,16,32]:
 for bits in it.product([0,1],repeat=3):
  r=sum(bits);M=2*r;z=np.zeros(L)
  if r==0:z[0]=1
  else:
   z=M**(-np.arange(L-1,-1,-1,dtype=float));z/=np.linalg.norm(z)
  assert max(abs(z[1:]-M*z[:-1]))<1e-12
  target=0. if r==0 else (1-M**-2)/(1-M**(-2*L))
  assert abs(z[-1]**2-target)<1e-12
  relocate.append(dict(L=L,corner=list(bits),chirality=(-1)**r,left_weight=float(z[0]**2),last_A_weight=float(z[-1]**2)))
assert sum(x['chirality'] for x in relocate if x['L']==2)==0
# Uniform operator inequality constants, no numerical thermodynamic limit claim.
W=90.;Jsum=75.;C=4*W*Jsum;assert C==27000
for G in [360.,500.,1000.,1e5]:
 kap=G/(2*W)-1
 assert kap>=G/(4*W)-1e-12 and Jsum/kap<=C/G+1e-12
# Charge-neutral free energy check: true CAR atom plus one complete external spinful q=-1 flavor (4096 states).
def make2(j):
 n=4;cols=[x for x in range(n) if x>>j&1];rows=[x^(1<<j) for x in cols]
 return csr_matrix(([(-1)**((x&((1<<j)-1)).bit_count()) for x in cols],(rows,cols)),shape=(n,n),dtype=float)
phys=[make2(j) for j in range(2)];I4=eye(4,format='csr')
H0=kron(H,I4,format='csr');Hop=None
for j in range(2):
 A=kron(par,phys[j],format='csr');B=kron(c[4+j],I4,format='csr');v=B.T@A
 Hop=v+v.T if Hop is None else Hop+v+v.T
fullQ=np.repeat(charge,4)+np.tile(np.array([0,-1,-1,-2]),n)
sectors=[(int(qq),np.where(fullQ==qq)[0]) for qq in np.unique(fullQ)]
t=.3;Wsmall=2*t;Csmall=4*Wsmall**2
ed=[]
for g in [10.,20.,50.,100.]:
 HH=g*H0+t*Hop
 E=[];Qvec=[]
 for qq,ids in sectors:
  e=eigh(HH[ids,:][:,ids].toarray(),eigvals_only=True)
  E.extend(e-g*E0);Qvec.extend([qq]*len(e))
 E=np.array(E);Qvec=np.array(Qvec)
 assert len(E)==4096
 for T in [.05,.1,.2]:
  m=.1
  press=lambda mu: float(T*logsumexp(-(E-mu*Qvec)/T))
  pref=lambda mu: float(2*T*np.logaddexp(0,-mu/T))
  G=g*gaplo-abs(m)*30
  assert G>=4*Wsmall
  b=Csmall/G+T*np.log1p(1023*np.exp(-G/(2*T)))
  vals=[press(mu)-pref(mu) for mu in [-m,0,m]]
  assert min(vals)>-1e-7 and max(vals)<b+1e-7
  chi=(press(m)+press(-m)-2*press(0))/m**2
  chiref=(pref(m)+pref(-m)-2*pref(0))/m**2
  assert abs(chi-chiref)<2*b/m**2+1e-6
  ed.append(dict(g=g,T=T,mu=m,pressure_errors=vals,bound=b,finite_difference_charge_response=chi,free_response=chiref,response_error=abs(chi-chiref)))
# Finite-difference pressure of full doubled unpaired Weyl band at small T, μ=η T.
# No auxiliary charged fields; this is actual strong-coupling projected rest spectrum.
eta=.05;q0=np.array(q0,float);q2=float(np.sum(q0*q0));q4=float(np.sum(q0**4))
target_one=q2/6+q4*eta*eta/(12*np.pi*np.pi);target_eight=8*target_one
Ngrid=160;ks=(np.arange(Ngrid)+.5)*2*np.pi/Ngrid-np.pi
s2=np.sin(ks)**2;ss=np.sqrt(s2[:,None,None]+s2[None,:,None]+s2[None,None,:])
thermal=[]
for T in [.16,.1,.06,.04,.03]:
 ans=0.
 for qj in q0:
  a=ss/T;b=qj*eta
  ans+=2*T*np.mean(np.logaddexp(0,-a+b)+np.logaddexp(0,-a-b)-2*np.logaddexp(0,-a))/(eta*T)**2
 ans/=T*T
 thermal.append(dict(T=T,eta=eta,chi_over_T_squared=ans,target_eight=target_eight,target_one=target_one))
assert abs(thermal[-1]['chi_over_T_squared']/target_eight-1)<.02
print(json.dumps(dict(atom_gap=gap,local_weight=W,local_coefficient_sum_per_cell=Jsum,pressure_bound_constant=C,normal_cases=normal,relocation=relocate,interacting_ED_cases=ed,finite_temperature_doubled_response=thermal,sum_q_squared=q2,sum_q_fourth=q4,scope="uniform pressure theorem for actual local interacting strong-g slab; joint g T^4→∞ or g μ^4→∞, not fixed-g infrared"),indent=2))
