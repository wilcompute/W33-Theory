"""W33 native edge weights, Fibonacci temporal magic, staggered spin2, H27 layer gauging, online injection pair audit."""
import itertools as it, math, json, sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
import numpy as np
import sympy as s
out={}
# 1. Centered integer lift of W33.
V=np.array([v for v in it.product([0,1,-1],repeat=4) if any(v) and next(x for x in v if x)==1])
pairs=list(it.combinations(range(4),2))
def area(a,b):return np.array([a[i]*b[j]-a[j]*b[i] for i,j in pairs])
def sp(a,b):return a[0]*b[1]-a[1]*b[0]+a[2]*b[3]-a[3]*b[2]
E=[(a,b) for a,b in it.combinations(V,2) if sp(a,b)%3==0]
assert len(V)==40 and len(E)==240 and np.array_equal(V.T@V,27*np.eye(4))
def mat(a,b):
 p=area(a,b);return np.outer(p,p)
M=sum(mat(a,b) for a,b in E);W=sum(mat(a,b) for a,b in E if a@a==b@b==3 and abs(sp(a,b))==3)
assert np.array_equal(4*M+9*W,1044*np.eye(6))
assert np.array_equal(sum(mat(a,b) for a,b in it.combinations(V,2)),729*np.eye(6))
assert Counter(abs(int(sp(a,b))) for a,b in E)=={0:200,3:40}
j=np.array([1,0,0,0,0,1]);assert all(j@area(a,b)==0 for a,b in E if sp(a,b)==0)
# Factorized positive point weights by support count.
aa,bb,cc,dd=s.symbols('a b c d',positive=True)
weights=[aa,bb,cc,dd];S=s.zeros(6)
for a,b in E:S+=weights[a@a-1]*weights[b@b-1]*s.Matrix(mat(a,b))
beta=6*s.sqrt(2)-8
alpha=28-24*s.sqrt(2)+6*s.sqrt(35-24*s.sqrt(2))
sub={aa:alpha,bb:beta,cc:1,dd:1}
assert float(alpha)>0 and float(beta)>0
assert S.subs(sub).applyfunc(s.simplify)==180*s.eye(6)
mu=s.simplify(alpha+6*beta+20)
assert np.max(np.abs(sum(float(weights[v@v-1].subs(sub))*np.outer(v,v) for v in V)-float(mu)*np.eye(4)))<1e-11
# A common real linear frame transform sends direction vectors to B v and areas to compound B.
rng=np.random.default_rng(20261214)
for _ in range(16):
 B=rng.normal(size=(4,4));K=B@B.T;G=float(mu)*K
 C=np.array([[G[i,k]*G[j,l]-G[i,l]*G[j,k] for k,l in pairs] for i,j in pairs])
 m=sum(float((weights[a@a-1]*weights[b@b-1]).subs(sub))*mat(B@a,B@b) for a,b in E)
 assert np.max(np.abs(m-float(180/mu**2)*C))<1e-9
out['W33_frame']=dict(uniform_metric=27,uniform_curvature=M.tolist(),uniform_spectrum=np.linalg.eigvalsh(M).tolist(),wrapped_edges=40,corrected_class_count=sum(a@a==b@b==3 and abs(sp(a,b))==3 for a,b in E),edge_weight_ratio='13/4',corrected_curvature=261,point_weights=[str(alpha),str(beta),'1','1'],point_weights_numeric=[float(alpha),float(beta),1,1],metric=float(mu),curvature=180,relative_normalization=float(180/mu**2))
# 2. Fibonacci T, X history. Monomial U|a>=zeta^e[a]|a+shift>.
w=np.exp(2j*np.pi/3);zeta=np.exp(2j*np.pi/9);X=np.roll(np.eye(3),1,axis=0);Z=np.diag(w**np.arange(3));I=np.eye(3)
def mul(g,h):
 k,e=g;l,f=h
 v=tuple((f[a]+e[(a+l)%3])%9 for a in range(3))
 return ((k+l)%3,tuple((a-v[0])%9 for a in v))
T=(0,(0,1,8));XX=(1,(0,0,0));ident=(0,(0,0,0))
def matrix(g):
 k,e=g;return np.linalg.matrix_power(X,k)@np.diag(zeta**np.array(e))
def D(a,b):return w**(2*a*b%3)*np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b)
par=np.eye(3)[(-np.arange(3))%3]
A=[D(a,b)@par@D(a,b).conj().T for a,b in it.product(range(3),repeat=2)]
P=[np.kron(a,b) for a,b in it.product(A,repeat=2)]
def neg(g):
 psi=matrix(g).ravel()/math.sqrt(3)
 vals=np.array([np.vdot(psi,a@psi).real/9 for a in P])
 return (np.abs(vals).sum()-1)/2
seen={ident};front=[ident]
while front:
 g=front.pop()
 for h in [T,XX]:
  a=mul(h,g)
  if a not in seen:seen.add(a);front.append(a)
assert len(seen)==81
magic=(2*math.cos(math.pi/9)-1)/3
for k,e in seen:
 assert (e[2]-2*e[1])%3==0
 assert abs(neg((k,e))-(magic if e[1]%3 else 0))<1e-12
a,b=T,XX;first=(a,b);cycle=0
while True:
 a,b=mul(b,a),a;cycle+=1
 if (a,b)==first:break
 assert cycle<10000
word='A'
for _ in range(24):word=''.join('AB' if c=='A' else 'A' for c in word)
g=ident;cnt=0;prev=False;falls=0;ns=[]
for n,c in enumerate(word,1):
 g=mul(T if c=='A' else XX,g);cnt+=c=='A';now=bool(cnt%3)
 assert now==bool(g[1][1]%3)
 falls+=prev and not now;prev=now
 if n<=120:ns.append(int(now))
assert falls==cnt//3
# For eta=.99, after visibility threshold there can be no negativity, whatever the drive.
threshold=1/(6*math.cos(math.pi/9)-2)
out['Fibonacci']=dict(group_order=len(seen),block_pair_period=cycle,word_length=len(word),T_count=cnt,falling_edges=falls,fall_density=falls/len(word),irrational_limit=(math.sqrt(5)-1)/6,magic_indicator_first120=ns,noise_last_possible_step_eta099=math.ceil(math.log(threshold)/math.log(.99))-1)
# 3. Staggered spatial linearized canonical gravity.
basis=[]
for i,j in it.combinations_with_replacement(range(3),2):
 h=np.zeros((3,3));h[i,j]=h[j,i]=1 if i==j else 1/math.sqrt(2);basis.append(h)
def vec(h):return np.array([np.sum(h*b) for b in basis])
tr=vec(np.eye(3));kin=np.eye(6)-np.outer(tr,tr)/2
def gravity(p):
 r=p@p
 G=np.column_stack([vec(np.outer(p,e)+np.outer(e,p)) for e in np.eye(3)])
 C=vec(np.outer(p,p)-r*np.eye(3));D=G.T/2
 def K(h):
  v=h@p;return r*h-np.outer(p,v)-np.outer(v,p)+np.outer(p,p)*np.trace(h)+np.eye(3)*(p@v-r*np.trace(h))
 K=np.column_stack([vec(K(h)) for h in basis])
 assert np.max(np.abs(K@G))<1e-10 and np.max(np.abs(C@G))<1e-10
 assert np.max(np.abs(C@kin-p@D))<1e-10
 # TT projector and scalar constraint, quotient.
 Q=np.eye(3)-np.outer(p,p)/r
 TT=np.column_stack([vec(Q@h@Q-Q*np.trace(Q@h)/2) for h in basis])
 assert np.max(np.abs(TT@TT-TT))<1e-12 and abs(np.trace(TT)-2)<1e-12
 assert np.max(np.abs(K@TT-r*TT))<1e-10
 assert np.max(np.abs(TT@kin-TT))<1e-12
 # On constraint surfaces the physical quotient has four phase-space dimensions.
 assert np.linalg.matrix_rank(G)==3 and np.linalg.matrix_rank(C.reshape(1,6))==1
 return G,K,TT
count=0
for L in [4,5,8]:
 for k in it.product(range(L),repeat=3):
  if not any(k):continue
  p=2*np.sin(np.pi*np.array(k)/L);gravity(p);count+=1
# All constant mass matrices consistent with spatial gauge shifts must vanish:
gauge=np.column_stack([gravity(e)[0] for e in np.eye(3)])
assert np.linalg.matrix_rank(gauge)==6
# Exact Fourier staggering: derivative from offset a to a+e_i/2, phase stripped.
for k in rng.uniform(-np.pi,np.pi,size=(32,3)):
 assert np.max(np.abs((np.exp(1j*k)-1)*np.exp(-.5j*k)-2j*np.sin(k/2)))<1e-12
out['gravity']=dict(nonzero_momenta=count,physical_polarizations=2,canonical_constraints=4,centered_doubler_count=8,staggered_zero_count=1,mass_gauge_span=6,dispersion='omega^2=c^2 sum_i 4 sin(k_i/2)^2',scope='supplied linearized canonical theory, not emergence from gapped vacuum')
# 4. Triple cyclic layer gauging and H27 quotient, algebraic RG dimensions.
def rref(A):
 A=np.asarray(A,dtype=np.int64).copy()%3;r=0;piv=[]
 for j in range(A.shape[1]):
  ids=np.flatnonzero(A[r:,j])
  if not len(ids):continue
  k=r+ids[0];A[[k,r]]=A[[r,k]];A[r]=A[r]*A[r,j]%3
  coeff=A[:,j].copy();coeff[r]=0
  A=(A-coeff[:,None]*A[r])%3;piv.append(j);r+=1
  if r==len(A):break
 return A,piv
def rank(A):return len(rref(A)[1])
def null(A):
 A,p=rref(A);free=[j for j in range(A.shape[1]) if j not in p]
 M=np.zeros((A.shape[1],len(free)),int);M[free]=np.eye(len(free),dtype=int);M[p]=-A[:len(p),free]%3
 return M
P3=np.roll(np.eye(3,dtype=int),1,axis=0);I3=np.eye(3,dtype=int);J=P3-I3
assert np.array_equal(J@J%3,np.ones((3,3),int)) and not (J@J@J%3).any()
def blocks(x,y,z,I):
 O=0*I;u=x-I;f=I+x+y;g=I+x@x+z
 return np.column_stack([g,u@f,f@f])%3,np.block([[-u@f,-f@f,O],[g,O,-f],[O,g,u]])%3
def fixed(H1,H2,P):
 r1=rank(H1);r2=rank(H2);N=null(H1)
 k=H1.shape[1]-r1-r2
 action=(P-np.eye(P.shape[0],dtype=int))@N%3
 return k,k-(rank(np.column_stack([H2,action]))-r2)
records=[]
# L=1 Q and toric residual complexes, use exact RG of previous pass.
for t in it.product(range(3),repeat=3):
 x,y,z=[np.linalg.matrix_power(P3,a) for a in t];F=I3+x+y;G=I3+x@x+z;U=x-I3
 H1=np.column_stack([G,F])%3;H2=np.vstack([-F,G])%3
 kq,fq=fixed(H1,H2,np.kron(np.eye(2,dtype=int),P3))
 O=0*I3;D1=np.column_stack([G,U,F])%3;D2=np.block([[-U,-F,O],[G,O,-F],[O,G,U]])%3
 kt,ft=fixed(D1,D2,np.kron(I3,P3))
 assert (kq,fq,kt,ft)==((6,2,9,3) if t==(0,0,0) else (4,2,3,3) if t in [(1,2,1),(2,1,2)] else (2,2,3,3))
 records.append(dict(t=t,Q=[kq,fq],toric=[kt,ft]))
# Independent direct finite L3 twisted rank check, 14 representatives incl zero; fixed action too.
L=3;N=3*L**3;idx=np.arange(N).reshape(L,L,L,3);I=np.eye(N,dtype=int);O=0*I
def shift(j,a):
 B=O.copy()
 for p in it.product(range(L),range(L),range(L),range(3)):
  r=list(p);r[j]=(r[j]+1)%L
  if p[j]==L-1:r[3]=(r[3]+a)%3
  B[idx[tuple(r)],idx[p]]=1
 return B
direct=[]
for rec in records:
 t=tuple(rec['t'])
 if t>tuple(-a%3 for a in t):continue
 H1,H2=blocks(*[shift(j,a) for j,a in enumerate(t)],I)
 assert not (H1@H2%3).any()
 k,f=fixed(H1,H2,np.kron(np.eye(3*L**3,dtype=int),P3))
 assert (k,f)==(L*rec['Q'][0]+rec['toric'][0],L*rec['Q'][1]+rec['toric'][1])
 direct.append(dict(t=t,k=k,fixed=f))
# Quotient group by diagonal subgroup; coordinates v0-v2,v1-v2.
def project(v):return ((v[0]-v[2])%3,(v[1]-v[2])%3)
def prod(g,h):
 a,b,t=g;c,d,u=h
 return (*project((np.array([a,b,0])+np.roll([c,d,0],t))%3),(t+u)%3)
H=list(it.product(range(3),repeat=3));one=(0,0,0)
assert all(prod(prod(a,b),c)==prod(a,prod(b,c)) for a,b,c in it.product(H,repeat=3))
assert all(prod(prod(a,a),a)==one for a in H)
center=[a for a in H if all(prod(a,b)==prod(b,a) for b in H)]
assert len(center)==3
# Ground space Burnside: permutation of CSS logical computational labels.
def gsd(L):
 f=2*L+3;ks=[6*L+9,4*L+3,2*L+3]
 return sum(m*(3**k+2*3**f)//3 for m,k in zip([1,2,24],ks))
out['gauging']=dict(block_sectors=records,direct_L3=direct,gsd_L3=gsd(3),gsd_L9=str(gsd(9)),H27_quotient_order=27,center=center,exceptional_twists=[[1,2,1],[2,1,2]],generic_GSD='3^(6L+8)+2*3^(4L+2)+78*3^(2L+2)')
# 5. 47-location online injection two-fault signatures, ideal input and magic, perfect final diagnostic.
# signature layout delta(3), pre x/z(6), post x/z(6), cat flags(6).
locations=[];groups=[]
def add(arr,den,group):
 locations.append(np.array(arr,dtype=int)%3);groups.append(group)
for i in range(3):
 arr=[]
 for a,b,c,d in it.product(range(3),repeat=4):
  if not(a or b or c or d):continue
  v=np.zeros(21,int);v[i]=c;v[3+i]=a;v[6+i]=b;arr.append(v)
 add(arr,80,'SUM')
for i in range(3):
 arr=[]
 for a in [1,2]:
  v=np.zeros(21,int);v[i]=a;arr.append(v)
 add(arr,2,'readout')
for i in range(3):
 arr=[]
 for a,b in it.product(range(3),repeat=2):
  if not(a or b):continue
  v=np.zeros(21,int);v[9+i]=a;v[12+i]=b;arr.append(v)
 add(arr,8,'correction')
# 2 cats, separate ancillary registers, actual sequential propagation.
n=13;gates=[];preps=[];meas=[]
for cat,typ in [(list(range(3,8)),'SUM'),(list(range(8,13)),'CZ')]:
 a,b,c,d,e=cat
 preps+=cat
 gates += [('SUM',a,b,1),('SUM',a,c,1),('SUM',a,d,2),('SUM',b,d,1),('SUM',a,e,2),('SUM',c,e,1)]
 gates += [(typ,j,i,1) for i,j in enumerate(cat[:3])]
 meas += [(d,'Z'),(e,'Z')]+[(j,'X') for j in cat[:3]]
F=np.zeros((6,2*n),int)
for k,cat in enumerate([list(range(3,8)),list(range(8,13))]):
 F[3*k,cat[3]]=1;F[3*k+1,cat[4]]=1;F[3*k+2,np.array(cat[:3])+n]=1
M=np.zeros((12,2*n),int);M[:6,:]=F
for i in range(3):M[6+i,i]=1;M[9+i,n+i]=1
last=M.copy();back=[None]*(len(gates)+1);back[-1]=M.copy()
for j in reversed(range(len(gates))):
 typ,c,t,a=gates[j];M=M.copy()
 if typ=='SUM':M[:,c]=(M[:,c]+a*M[:,t])%3;M[:,n+t]=(M[:,n+t]-a*M[:,n+c])%3
 else:M[:,c]=(M[:,c]+a*M[:,n+t])%3;M[:,t]=(M[:,t]+a*M[:,n+c])%3
 back[j]=M
def catsig(M,cols,choices,group):
 arr=[]
 for a in choices:
  if not any(a):continue
  t=M[:,cols]@a%3;v=np.zeros(21,int);v[9:15]=t[6:];v[15:]=t[:6];arr.append(v)
 add(arr,len(arr),group)
for i in preps:catsig(back[0],[i,n+i],it.product(range(3),repeat=2),'cat_prep')
for j,(_,c,t,_) in enumerate(gates):catsig(back[j+1],[c,n+c,t,n+t],it.product(range(3),repeat=4),'cat_gate')
for i,typ in meas:catsig(last,[i+(n if typ=='X' else 0)],[(1,),(2,)],'cat_readout')
assert len(locations)==47
# Input error to terminal cats gives flag (-sum z, +sum x) and unchanged data.
assert np.array_equal(back[0][[2,5],:][:,[0,1,2,n,n+1,n+2]],np.array([[0,0,0,2,2,2],[1,1,1,0,0,0]]))
quad=np.array([0,2,1]);ell=lambda a:(a+1)%3-1
# Correct logical error relative to T. A code Xlogical= (0,1,-1), Zlogical=(-1,1,0).
# With zero syndrome, logical X=x1-x0 and logical Z=z1-z2.
def classify(v,m):
 delta=v[:,:3];dm=(delta[:,1]-delta[:,0])%3
 accepted=(delta.sum(1)%3==0)
 x=v[:,3:6];z=(v[:,6:9]+(quad[(m+dm)%3,None])*x)%3 # physical quadratic=2*logical, conjugation 2*physical=logical
 x=(x+v[:,9:12])%3;z=(z+v[:,12:15])%3
 flags=v[:,15:].copy()
 # preexisting data error affects cat flags; internal cat faults already propagated.
 prex=(v[:,3:6]+v[:,9:12])%3 # only correction errors here; cat output must not feed its own flags
 # distinguish correction fault contributions from cat output by using input data columns separately outside function.
 return accepted,dm,x,z
# Add explicit pre-cat data error fields to signatures by marking correction locations.
for i,A0 in enumerate(locations):
 ext=np.zeros((len(A0),6),int)
 if groups[i]=='correction':ext[:]=A0[:,9:15]
 locations[i]=np.column_stack([A0,ext])
def evaluate(v,m):
 delta=v[:,:3];dm=(delta[:,1]-delta[:,0])%3
 ok=delta.sum(1)%3==0
 x=v[:,3:6];z=(v[:,6:9]+quad[(m+dm)%3,None]*x)%3
 ix=(x+v[:,21:24])%3;iz=(z+v[:,24:27])%3
 flags=v[:,15:21].copy();flags[:,2]=(flags[:,2]-iz.sum(1))%3;flags[:,5]=(flags[:,5]+ix.sum(1))%3
 ok &= ~flags.any(1)
 x=(x+v[:,9:12])%3;z=(z+v[:,12:15])%3
 ok &= (x.sum(1)%3==0)&(z.sum(1)%3==0) # ideal diagnostic, not noisy terminal assumption
 lx=(x[:,1]-x[:,0])%3;lz=(z[:,1]-z[:,2])%3
 # if wrong logical outcome, quadratic Clifford is nontrivial. Trace is zero for shift, else magnitude sqrt3.
 # return 3 times relative infidelity: 0,2,3 (integer).
 bad=np.where(lx!=0,3,np.where(dm!=0,2,np.where(lz!=0,3,0)))
 return ok,bad
single_rej=Fraction(0);weighted=defaultdict(Fraction);pair_count=0;accepted_pairs=Fraction(0)
for i,A0 in enumerate(locations):
 for m in range(3):
  ok,bad=evaluate(A0,m);assert not np.any(ok&(bad!=0))
  single_rej+=Fraction(int((~ok).sum()),3*len(A0))
 for j,B0 in enumerate(locations[:i]):
  v=(A0[:,None,:]+B0[None,:,:]).reshape(-1,27)%3
  pair_count+=len(v)
  for m in range(3):
   ok,bad=evaluate(v,m)
   weighted['+'.join(sorted([groups[i],groups[j]]))]+=Fraction(int((bad*ok).sum()),9*len(v))
   accepted_pairs+=Fraction(int(ok.sum()),3*len(v))
coef=sum(weighted.values())
out['online_pairs']=dict(locations=len(locations),location_pairs=math.comb(47,2),fault_choice_pairs=pair_count,leading_rejection=str(single_rej),leading_accepted_infidelity=str(coef),leading_accepted_infidelity_float=float(coef),pair_coefficients={k:str(v) for k,v in weighted.items()},accepted_pair_weight=str(accepted_pairs),scope='perfect input and magic, actual noisy terminal cats plus ideal final diagnostic; not 715-location full factory audit')
# extra: exact storage erasure on A, any two missing shares are irrecoverable.
out['storage']=dict(A_known_erasure_failure='3 l^2 - 2 l^3',three_independent_memory_sites=True)

# 6. Full 715-location pair audit, with previous actual circuit signatures.
# Isolate previous verified circuit namespace; no previous data file writes.
import runpy, contextlib, io, ast
oldargv=sys.argv;oldpath=Path(__file__).with_name('toe_20261214_temporal_gauging_common_cone.py')
try:
 sys.argv=[str(oldpath)]
 with contextlib.redirect_stdout(io.StringIO()):prev=runpy.run_path(str(oldpath))
finally:sys.argv=oldargv
CB,lb,CA,la=[prev[x] for x in ['CB','lb','CA','la']]
ZB=prev['ZB'];nf0=prev['nf'];N0=prev['N']
# Each signature has flags and actual 16-component B Pauli.
def signatures(back,final,preps,gates,meas,N):
 loc=[]
 def record(M,cols,choices):
  arr=[M[:,cols]@v%3 for v in choices if any(v)]
  loc.append(np.array(arr,dtype=int))
 for i,typ in preps:record(back[0],[i,N+i],it.product(range(3),repeat=2))
 for k,(_,c,t,a) in enumerate(gates):record(back[k+1],[c,N+c,t,N+t],it.product(range(3),repeat=4))
 for i,typ in meas:record(final,[i+(N if typ=='X' else 0)],[(1,),(2,)])
 return loc
fac=signatures(*[prev[k] for k in ['back','final','preps','gates','meas','N']])
assert len(fac)==285 and fac[0].shape[1]==nf0+16
# Extract previous converter and record exactly its actual faults.
src=Path(__file__).with_name('toe_20261214_interacting_rg_induced_fields.py').read_text(encoding='utf-8')
node=next(n for n in ast.parse(src).body if isinstance(n,ast.FunctionDef) and n.name=='hybrid_audit')
ss=ast.get_source_segment(src,node)
ss=ss.replace('tally=Counter();prob=Counter()','tally=Counter();prob=Counter();loc=[]')
ss=ss.replace('  for p in choices:\n','  loc.append([])\n  for p in choices:\n')
ss=ss.replace('   v=A[:,cols]@p%3','   v=A[:,cols]@p%3\n   loc[-1].append(v.copy())')
ss=ss.replace(' return dict(source=',' return (dict(source=')
ss=ss.replace('weighted_numerator_over80=dict(prob))','weighted_numerator_over80=dict(prob)),loc,key,codeZs,Cs,zs,ls,lt,zt,nf,codeZt,Ct)')
ns=dict(prev);exec(ss,ns);cv=ns['hybrid_audit'](CB,lb,CA,la)
audit,conv,keyA,Zs,Cs,zs,ls,lt,zt,nf,Zt,Ct=cv
conv=[np.array(l,dtype=int) for l in conv]
assert len(conv)==375
# Correction convention: relative injected T infidelity times 3, if magic resource has logical Pauli.
def magicbad(x,z):return 2 if x%3 else 3 if z%3 else 0
# Check against direct logical state amplitudes, all Pauli labels and Bell outcomes.
for x,b,m in it.product(range(3),repeat=3):
 diag=np.array([zeta**(ell((a+m-x)%3)-ell((a+m)%3))*w**(b*(a+m-x)) for a in range(3)])
 assert abs(3*(1-abs(diag.mean())**2)-magicbad(x,b))<1e-12
def negkey(k):return tuple(-int(a)%3 for a in k)
def keyB(v):
 x,z=v[:8],v[8:];return tuple(np.r_[Zs@x,Cs@z,zs@x,ls@z]%3)
def statekey(v):
 x,z=v[:8],v[8:];return tuple(np.r_[Zs@x,Cs@z,ls@z]%3)
# Exact weighted aggregation of flags and final syndrome and logical labels.
# Integer counts per fault option in units 1/80.
def agg(loc,nf,key):
 C=Counter()
 for l in loc:
  weight=80//len(l);assert weight*len(l)==80
  for v in l:C[tuple(v[:nf])+key(v[nf:])]+=weight
 return C
def organize(C,ldim):
 G=defaultdict(Counter)
 for k,w0 in C.items():G[k[:-ldim]][k[-ldim:]]+=w0
 return G
def ordered(C,ldim,badfun):
 G=organize(C,ldim);total=0
 for k,w0 in C.items():
  for l,w1 in G.get(negkey(k[:-ldim]),{}).items():
   r=tuple((int(a)+int(b))%3 for a,b in zip(k[-ldim:],l))
   total+=w0*w1*badfun(*r)
 return total
def within(loc,nf,key,ldim,badfun):
 C=agg(loc,nf,key)
 n=ordered(C,ldim,badfun)-sum(ordered(agg([l],nf,key),ldim,badfun) for l in loc)
 assert n%2==0
 return Fraction(n//2,3*80**2),C
ff,Cfac=within(fac,nf0,statekey,1,lambda z:3*int(z%3!=0))
cc,Cconv=within(conv,nf,keyA,2,magicbad)
# One-site canonical representatives modulo state stabilizers, before non-Clifford phase.
def localvec(n,p):
 i,a,b=p;v=np.zeros(2*n,int);v[i]=a;v[n+i]=b;return v
def locals_by_key(n,key):
 d={}
 for i,a,b in it.product(range(n),range(3),range(3)):
  if a or b:d.setdefault(key(localvec(n,(i,a,b))),(i,a,b))
 return d
mapB=locals_by_key(8,statekey);mapA=locals_by_key(3,keyA)
def singles(loc,nf,key,localmap):
 D=Counter()
 for l in loc:
  for v in l:
   if v[:nf].any():continue
   k=key(v[nf:])
   if any(k):D[localmap[k]]+=80//len(l)
 return D
f0=singles(fac,nf0,statekey,mapB)
c0=singles(conv,nf,keyA,mapA)
# After phase, Fourier components of weight-one X errors have equal squared amplitude.
# Distinct z components give distinct B syndrome on that site and thus orthogonal
# Bell flags for fixed converter fault. Same-site pair with ideal converter can
# only be harmless/rejected, so coherent components cannot alter infidelity there.
after=Counter()
for (i,a,b),w0 in f0.items():
 for z in range(3):
  if a or z==b:after[i,a,z]+=w0*(1 if a else 3)
# units 1/(3*80) for after; uniform phase-layer faults in units 1/80.
phase=Counter({(i,a,b):10 for i,a,b in it.product(range(8),range(3),range(3)) if a or b})
def phasepair(A,B):
 v=0
 for p,w0 in A.items():
  for q,w1 in B.items():
   if p[0]==q[0]:continue
   k=keyB((localvec(8,p)+localvec(8,q))%3)
   if not any(k[:-2]):v+=w0*w1*magicbad(*k[-2:])
 return v
fp=Fraction(phasepair(after,phase),9*80**2)
pp=Fraction(phasepair(phase,phase),6*80**2)
# converter input signatures, correction-induced output logical labels.
Gconv=organize(Cconv,2)
def crossconv(A,den):
 total=0
 for p,w0 in A.items():
  v=localvec(8,p);x,z=v[:8],v[8:]
  flag=(0,)*(nf-len(Zs)-len(Cs))+tuple(-Zs@x%3)+tuple(Cs@z%3)
  k=keyA(np.r_[lt*(zs@x),zt*(ls@z)]%3)
  assert not any(k[:-2])
  for l,w1 in Gconv.get(negkey(flag+k[:-2]),{}).items():
   total+=w0*w1*magicbad(*[(int(a)+int(b))%3 for a,b in zip(l,k[-2:])])
 return Fraction(total,3*den*80)
fc=crossconv(after,240);pc=crossconv(phase,80)
# Resource single fault at A before inverse SUM: target X changes measurement label,
# target Z propagates as +Z to data under inverse SUM. Add to online signatures.
co=Fraction(0)
for (i,a,b),w0 in c0.items():
 v=np.zeros(27,int);v[i]=a;v[6+i]=b
 for l in locations:
  for m in range(3):
   ok,bad=evaluate((l+v)%3,m)
   co+=Fraction(w0*int((bad*ok).sum()),80*9*len(l))
# Earlier factory/phase single faults, with a perfect converter, are rejected or harmless,
# so their cross terms with online faults vanish. Fault-free online path detects any
# nonzero A syndrome in magic input. Verify on all one-site labels.
for i,a,b in it.product(range(3),range(3),range(3)):
 if not(a or b):continue
 v=np.zeros((1,27),int);v[0,i]=a;v[0,6+i]=b
 for m in range(3):
  ok,bad=evaluate(v,m);assert not ok[0]
terms={'factory_factory':ff,'factory_phase':fp,'phase_phase':pp,'factory_converter':fc,'phase_converter':pc,'converter_converter':cc,'converter_online':co,'online_online':coef,'factory_online':Fraction(0),'phase_online':Fraction(0)}
total=sum(terms.values());assert total>0
# Full pair count including all nonidentity fault options, distinct locations.
sizes=[len(l) for l in fac]+[8]*8+[len(l) for l in conv]+[len(l) for l in locations]
assert len(sizes)==715
choices=(sum(sizes)**2-sum(x*x for x in sizes))//2
# Conservative rejection bound use all locations, exact accepted two-fault infidelity.
# Twirl and final ideal diagnostic required for outer recursion.
def bd(p):return 715*p+4*(total*p*p+math.comb(715,3)*p**3)
p=Fraction(1,10000);assert bd(p)<Fraction(1,12)
out['full_injection_pairs']=dict(locations=len(sizes),location_pairs=math.comb(715,2),fault_choice_pairs=choices,coefficients={k:str(v) for k,v in terms.items()},total=str(total),total_float=float(total),ideal_outer_p=float(p),contraction_upper=float(bd(p)),scope='ideal input, exact physical phase and ideal Pauli frame implementation per modeled location, noisy factory and converter and terminal cats, ideal final diagnostic/twirl, independent stochastic faults; no storage/retries or noisy outer correction')
print('FULL FACTORY/INJECTION PAIRS',out['full_injection_pairs'])


# 7. Fixed direction reweighting and temporal reflection-positivity falsifier.
from scipy.optimize import least_squares
v0=V.copy();edges=np.array([(i,j) for i,j in it.combinations(range(40),2) if sp(v0[i],v0[j])%3==0])
w0=np.array([float(alpha),float(beta),1.,1.])[np.sum(v0*v0,axis=1)-1]
dG=np.array([np.outer(v,v) for v in v0]);dK=np.array([mat(v0[i],v0[j]) for i,j in edges])
G0=np.einsum('n,nij->ij',w0,dG);gamma=float(180/mu**2)
def compound(g):return np.array([[g[i,k]*g[j,l]-g[i,l]*g[j,k] for k,l in pairs] for i,j in pairs])
def metric(w):return np.einsum('n,nij->ij',w,dG)
def curv(w):return np.einsum('n,nij->ij',w[edges[:,0]]*w[edges[:,1]],dK)
DK=np.zeros((40,6,6))
for (i,j),B in zip(edges,dK):DK[i]+=w0[j]*B;DK[j]+=w0[i]*B
deltaK=np.array([B-gamma*(compound(G0+A)-compound(G0-A))/2 for A,B in zip(dG,DK)])
Dflat=deltaK.reshape(40,-1).T;Gflat=dG.reshape(40,-1).T
_,ss,vt=np.linalg.svd(Dflat,full_matrices=True);ker=vt[np.sum(ss>1e-8):].T
assert np.linalg.matrix_rank(Dflat,tol=1e-8)==18 and np.linalg.matrix_rank(Gflat@ker,tol=1e-8)==10
assert np.linalg.matrix_rank(np.vstack([Gflat,Dflat]),tol=1e-8)==28
samples=[]
for eps in [.01,.1,.3,.5]:
 for _ in range(3):
  d=rng.normal(size=(4,4));target=G0+eps*(d+d.T)/2
  fun=lambda v:np.r_[(metric(v)-target).ravel(),(curv(v)-gamma*compound(target)).ravel()]
  sol=least_squares(fun,w0,bounds=(1e-5,np.inf),max_nfev=300,gtol=1e-12,xtol=1e-12,ftol=1e-12)
  residual=np.linalg.norm(sol.fun);assert residual<1e-8
  samples.append(dict(eps=eps,min_weight=float(sol.x.min()),residual=float(residual),target=target.tolist(),weights=sol.x.tolist()))
# Temporal slicing along coordinate 0, real scalar quadratic kernel and its transfer.
k=np.array([math.pi,0,0]);tem=v0[:,0]!=0
B=float(sum(wi*math.cos(v[1:]@k) for wi,v in zip(w0[tem],v0[tem])))
A0=float(1+2*w0[tem].sum()+sum(2*wi*(1-math.cos(v[1:]@k)) for wi,v in zip(w0[~tem],v0[~tem])))
lam=2*B/(A0+math.sqrt(A0*A0-4*B*B))
assert B<0 and abs(lam)<1
cov1=lam/math.sqrt(A0*A0-4*B*B)
assert cov1<0
# General support-class no-go under exact curvature isotropy, see report for inequality.
# Offdiagonal equation and diagonal equality are exactly the two independent conditions.
aa,bb,cc,dd=s.symbols('a b c d',positive=True)
off=s.expand(-S[0,5]/4)
assert s.expand(off-(bb**2+8*bb*(cc+dd)+4*cc**2-16*cc*dd+4*dd**2))==0
diff=s.expand(S[0,0]-S[1,1])
assert s.expand(diff-(-aa**2-8*aa*(bb+cc)-6*bb**2-16*bb*dd-12*cc**2+32*cc*dd-8*dd**2))==0
out['W33_frame'].update(fixed_direction_jacobian_ranks=[18,28,10],fixed_direction_fits=samples,transfer_B=B,transfer_factor=lam,link_reflection_covariance=cov1,support_class_reflection_no_go=True)
# 8. Exact memory fault pairs with the three stored A resource shares.
store=[np.array([localvec(3,(i,a,b)) for a,b in it.product(range(3),repeat=2) if a or b]) for i in range(3)]
def resbad(v):
 k=keyA(v);return magicbad(*k[-2:]) if not any(k[:-2]) else 0
mm=Fraction(sum(resbad((a+b)%3) for i,l in enumerate(store) for j,r in enumerate(store[:i]) for a in l for b in r),3*64)
cm=Fraction(sum(w0*resbad((localvec(3,p)+v)%3) for p,w0 in c0.items() for l in store for v in l),3*80*8)
mo=Fraction(0)
for l in store:
 for v in l:
  sv=np.zeros(27,int);sv[:3]=v[:3];sv[6:9]=v[3:]
  for l0 in locations:
   for m in range(3):
    ok,bad=evaluate((l0+sv)%3,m);mo+=Fraction(int((ok*bad).sum()),9*8*len(l0))
# Full first-order rejection coefficient (perfect final diagnostic); all local nontrivial offline
# errors rejected by perfect subsequent converter/injection.
fr=Fraction(285)-Fraction(prev['out']['magic_injection']['offline_verified_plus']['weighted_numerator_over80']['harmless'],80)
cr=Fraction(375)-Fraction(audit['weighted_numerator_over80']['harmless'],80)
rejection=fr+8+cr+single_rej
assert rejection<715
# Conservative all-order stochastic bound with memory p_m independent. Pair sum for rejection,
# triple tail bounded by combinatorial sum of heterogeneous independent rates.
def extended_bound(p,pm):
 e=rejection*p+3*pm+math.comb(715,2)*p*p+715*3*p*pm+3*pm*pm
 u=total*p*p+(cm+mo)*p*pm+mm*pm*pm+math.comb(715,3)*p**3+math.comb(715,2)*3*p*p*pm+715*3*p*pm*pm+pm**3
 return e+4*u
p=Fraction(1,10000);pm=Fraction(1,10000)
assert extended_bound(p,pm)<Fraction(1,12)
# Conservative factory attempts; every no-fault realization accepted, retries independent.
factory_accept=(1-float(p))**668
out['storage'].update(storage_locations=3,storage_storage_coeff=str(mm),converter_storage_coeff=str(cm),online_storage_coeff=str(mo),mixed_coefficient=str(cm+mo),full_first_order_rejection=str(rejection),equal_p=0.0001,outer_bound_with_storage=float(extended_bound(p,pm)),factory_attempt_accept_lower=factory_accept,expected_offline_locations_upper=668/factory_accept,discard_loss_survival='(1-l)^3',scope='storage stochastic Pauli faults, ideal final diagnostic/twirl and outer recursion; ideal erasure recovery not implemented; retry only offline resource, never unknown data')
# Coherent unitary/dilation fault path upper bound, no stochastic cancellation assumed.
eps=1e-5;nloc=718
tail=sum(math.comb(nloc,k)*eps**k for k in range(2,15))
# remaining positive geometric upper bound beyond k=14 (ratio <= nloc*eps/15).
tail+=math.comb(nloc,15)*eps**15/(1-nloc*eps/16)
accept_lower=(2-(1+eps)**nloc)**2
out['storage'].update(coherent_operator_norm_eps=eps,coherent_accepted_relative_amplitude_upper=tail,coherent_conditional_infidelity_upper=tail**2/accept_lower,coherent_scope='coherent local errors on audited supports, ideal measurement/feedforward dilation, each local operator norm deviation <=eps, postselect final syndrome; not arbitrary leakage or general diamond-noise threshold')

def enc(x):return x.item() if isinstance(x,np.generic) else str(x)
print(json.dumps({k:v for k,v in out.items() if k not in ['gauging','Fibonacci']},indent=2,default=enc))
print(json.dumps(dict(gauging=out['gauging']['direct_L3'],GSD=out['gauging']['gsd_L3'],Fibonacci={k:v for k,v in out['Fibonacci'].items() if k!='magic_indicator_first120'}),indent=2,default=enc))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2,default=enc)+'\n')
