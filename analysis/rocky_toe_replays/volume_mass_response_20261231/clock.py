"""Stationary matched-bank preparation, exact heralded relative phase readout and clock-gate dynamics."""
import numpy as np,itertools as it,math,json
from scipy.linalg import expm,eigh,eigvalsh
from collections import Counter
phi=(1+math.sqrt(5))/2
def graph(n):return np.diag(np.ones(n-1,dtype=int),1)+np.diag(np.ones(n-1,dtype=int),-1)
# Exact rational zero-energy projectors for two matched copies.
preps=[]
for n in [2,4]:
 A=graph(n);I=np.eye(n*n,dtype=np.int64);L=np.kron(A,np.eye(n,dtype=np.int64))+np.kron(np.eye(n,dtype=np.int64),A);M=L@L
 if n==2:P=4*I-M;den=4
 else:P=(M@M-12*M+16*I)@(M-5*I)@(M-I);den=80
 Q=np.diag([(-1)**i for i in range(n)]);R=np.kron(Q,Q);K=R@P
 assert np.array_equal(P@P,den*P) and np.array_equal(L@P,np.zeros_like(P))
 assert np.array_equal(K,K.T) and np.array_equal(K@L,L@K) and np.array_equal(K@K,den*P)
 vals,V=eigh(A);v=V[:,-1];w=Q@v
 a=np.kron(v,w);b=np.kron(w,v)
 assert np.max(abs(L@a))<1e-13 and np.max(abs(K@a/den-b))<1e-13
 U=expm(-1j*math.pi*K/(4*den));out=U@a;expected=(a-1j*b)/math.sqrt(2)
 residual=np.max(abs(out-expected));assert residual<1e-13
 assert np.max(abs(L@out))<1e-13
 preps.append(dict(n=n,zero_sector_rank=int(np.trace(P)//den),denominator=den,preparation_error=float(residual)))
# Pure diagonal cross terms on the connected product commute with bare H iff constant.
# Verify exact rank of commutation constraints (one edge incidence row per offdiagonal difference).
for n in [2,4]:
 L=np.kron(graph(n),np.eye(n))+np.kron(np.eye(n),graph(n))
 G=np.zeros((np.count_nonzero(np.triu(L)),n*n));k=0
 for i,j in it.combinations(range(n*n),2):
  if L[i,j]:G[k,i]=1;G[k,j]=-1;k+=1
 assert np.linalg.matrix_rank(G)==n*n-1
# Heralded sign discrimination via exact charge-sector filter: all four signs orthogonal iff equal amplitudes.
signs=list(it.product(range(2),repeat=2));F=np.array([[(-1)**(a*s+b*t)/2 for a,b in signs] for s,t in signs],float)
assert np.array_equal(F@F.T,np.eye(4))
def full_squares(S):return sum(all((x+a,y+b) in S for a,b in signs) for x,y in S)
def exact_bound(m):return m-math.ceil(2*math.sqrt(m))+1
# Exhaustive all subsets on 4x4 for Ferrers extremum (some bounds realized by near-square Ferrers).
hist={m:0 for m in range(1,17)};pts=list(it.product(range(4),repeat=2))
for mask in range(1,1<<16):
 S={p for i,p in enumerate(pts) if mask>>i&1};m=len(S);q=full_squares(S)
 assert q<=exact_bound(m);hist[m]=max(hist[m],q)
assert all(hist[m]==exact_bound(m) for m in hist)
def ferrers(m):
 r,c=min(((r,c) for r in range(1,m+1) for c in range(1,m+1) if r*c>=m and r+c-1<=m),key=lambda t:sum(t))
 widths=[c]+[1]*(r-1);left=m-sum(widths)
 for i in range(1,r):
  k=min(c-1,left);widths[i]+=k;left-=k
 assert left==0 and all(widths[i]>=widths[i+1] for i in range(r-1))
 S={(i,j) for i,w in enumerate(widths) for j in range(w)}
 return S
herald=[]
for D in [1,2,3,4,5,9,10,16,17,25,32,64,100,1024]:
 m=max(range(1,D+1),key=lambda m:exact_bound(m)/m)
 if m<=100:
  S=ferrers(m);assert len(S)==m and full_squares(S)==exact_bound(m)
 p=exact_bound(m)/m;herald.append(dict(D=D,optimal_support=m,p_success=p,scaled_failure=(1-p)*math.sqrt(D)))
# Arbitrary irregular reference intensity arrays. Sum min equals layer-cake count.
rng=np.random.default_rng(23145);randcheck=0
for _ in range(150):
 m=int(rng.integers(1,65));ids=rng.choice(100,size=m,replace=False);w=rng.exponential(size=m);w/=sum(w)
 c={(int(k//10),int(k%10)):v for k,v in zip(ids,w)}
 possible=sum(min(c.get((x+a,y+b),0) for a,b in signs) for x,y in c)
 levels=sorted(set(w));old=0.;layer=0.
 for u in levels:
  S={s for s,v in c.items() if v>=u};layer+=(u-old)*full_squares(S);old=u
 assert abs(possible-layer)<1e-12 and possible<=max(exact_bound(k)/k for k in range(1,m+1))+1e-12
 # filtering arbitrary sector: vectors normalized by equalization, unambiguous transformation.
 for x,y in c:
  p=np.array([c.get((x+a,y+b),0) for a,b in signs])
  if min(p)<=0:continue
  inp=F*np.sqrt(p)[None,:]
  filt=np.sqrt(min(p)/p)
  out=inp*filt[None,:]
  assert np.max(abs(out@out.T-min(p)*np.eye(4)))<1e-12
 randcheck+=1
# Decorated actual clock path exchange: gate on transition even -> odd, adjoint reverse.
X=np.array([[0,1],[1,0]],complex);Z=np.diag([1,-1]).astype(complex);Y=np.array([[0,-1j],[1j,0]])
def clock_stage(n):
 A=graph(n);v=eigh(A)[1][:,-1];Q=np.diag([(-1)**i for i in range(n)])
 return np.column_stack(((v+Q@v)/math.sqrt(2),(v-Q@v)/math.sqrt(2)))
def deco(U):
 return np.block([[np.zeros_like(U),U.conj().T],[U,np.zeros_like(U)]])
def lift(U,V):
 # effective indices A_stage, B_stage, matter; lift A on A-stage and matter.
 A=np.zeros((8,8),complex);B=np.zeros((8,8),complex)
 for a,b in signs:
  A[(1-a)*4+b*2:(1-a)*4+b*2+2,a*4+b*2:a*4+b*2+2]=U if a==0 else U.conj().T
  B[a*4+(1-b)*2:a*4+(1-b)*2+2,a*4+b*2:a*4+b*2+2]=V if b==0 else V.conj().T
 return A,B
# Exact decorated stage subspaces through physical P2/P4 path.
for n,U0 in [(2,X),(4,Z),(4,expm(-.4j*Y))]:
 G=graph(n);W=clock_stage(n);M=np.zeros((2*n,2*n),complex)
 for i in range(n-1):
  a,b=(i,i+1) if i%2==0 else (i+1,i)
  M[b*2:b*2+2,a*2:a*2+2]=U0;M[a*2:a*2+2,b*2:b*2+2]=U0.conj().T
 v=np.kron(W,np.eye(2));assert np.max(abs(M@v-(1 if n==2 else phi)*(v@deco(U0))))<1e-12
res=[]
for angle in [0.,.1,.3,.5,math.pi/4,math.pi/2]:
 U=X;V=math.cos(angle)*X+math.sin(angle)*Z
 A,B=lift(U,V);I=np.eye(8);H=A+phi*B;Q=A@B
 assert np.max(abs(A@A-I))+np.max(abs(B@B-I))<1e-12
 assert np.max(abs(H@H-((1+phi*phi)*I+phi*(Q+Q.conj().T))))<1e-12
 assert np.max(abs(H@H@Q-Q@H@H))<1e-12
 # Hermitian U,V ensure commuting with bare clock generators independently.
 C1=np.kron(X,np.eye(4));C2=np.kron(np.eye(2),np.kron(X,np.eye(2)))
 assert np.max(abs(H@C1-C1@H))+np.max(abs(H@C2-C2@H))<1e-12
 ev=eigvalsh(H)
 res.append(dict(angle=angle,spectrum=ev.tolist(),clock_holonomy_residual=float(np.linalg.norm(Q@Q-I))))
A,B=lift(X,Z);H=A+phi*B
assert np.max(abs(H@H-(1+phi**2)*np.eye(8)))<1e-12
A,B=lift(X,X);H=A+phi*B
assert np.max(abs(A@B-B@A))==0
# Recurrent single-direction flip applies same Hermitian gate each half-cycle,
# and exactly returns clock and data after two flips.
G=deco(X);P=np.eye(4)[:,:2]
for n in range(1,13):
 Out=expm(-1j*n*math.pi/2*G)@P
 expected=(-1j)**n*np.linalg.matrix_power(G,n)@P
 assert np.max(abs(Out-expected))<1e-12
print(json.dumps(dict(matched_preparations=preps,heralded_ferrers_census=hist,supports_tested=65535,optimal_heralded_reference=herald,random_filter_checks=randcheck,decorated_joint_spectra=res,recurrent_trigger_ticks=12),indent=2))
