"""Grassmann topology, exact exceptional locality, causal Jordan and index replay."""
import numpy as np, itertools as it, math, json, sys
from fractions import Fraction as Q
from pathlib import Path
from collections import defaultdict
rng=np.random.default_rng(20261213)
def err(x):return float(np.max(np.abs(x)))
def rk(x):return int(np.linalg.matrix_rank(x,tol=1e-9))
phi=np.zeros((7,7,7))
for s,sg in [('123',1),('145',1),('167',1),('246',1),('257',-1),('347',-1),('356',-1)]:
 a,b,c=(int(i)-1 for i in s)
 for i,j,k in [(a,b,c),(b,c,a),(c,a,b)]:phi[i,j,k]=sg;phi[j,i,k]=-sg
def J(n):return np.einsum('i,ijk->kj',n,phi)
def octP(n):return (np.eye(7)-np.outer(n,n)-1j*J(n))/2
b=1j*np.eye(7)[-1]
def house(n):
 v=n-b;return np.eye(7)-np.outer(v,v.conj())/(1-np.vdot(b,n))
def P6(n):
 u=house(n);return (u@octP(n)@u.conj().T)[:6,:6]
res=0
for n in np.vstack([np.eye(7),-np.eye(7),rng.normal(size=(200,7))]):
 n=n/np.linalg.norm(n);u=house(n);p=P6(n);res=max(res,err(u.conj().T@u-np.eye(7)),err(u@n-b),err(p@p-p),err(np.trace(p)-3),err((u@octP(n)@u.conj().T)[-1]))
assert res<1e-12
I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);G=[np.kron(X,I),np.kron(Y,X),np.kron(Y,Y),np.kron(Y,Z),np.kron(Z,I)]
def P4(n):
 p=np.zeros((6,6),complex);p[:4,:4]=(np.eye(4)+sum(t*g for t,g in zip(n,G)))/2;p[4,4]=1;return p
for n in rng.normal(size=(50,5)):
 p=P4(n/np.linalg.norm(n));assert err(p@p-p)<1e-12 and abs(np.trace(p)-3)<1e-12
charges=[dict(a=a,b=b,index=str(Q(-a*b,12)),integral=(a*b)%12==0) for a,b in it.product(range(1,13),repeat=2)]
H=[]
for i in range(3):
 for j in range(3):
  e=np.zeros((3,3),complex);e[i,j]=1;H.extend([e,1j*e])
def symbol(B,tracefree):
 cols=[]
 for h in H:
  A=[h.conj().T@b-b.conj().T@h for b in B]
  if tracefree:A=[a-np.trace(a)*np.eye(3)/3 for a in A]
  cols.append(np.concatenate([np.r_[a.real.ravel(),a.imag.ravel()] for a in A]))
 return rk(np.array(cols).T)
syms={}
for k in [1,2,3,4]:
 B=rng.normal(size=(k,3,3))+1j*rng.normal(size=(k,3,3));syms[k]=[symbol(B,False),symbol(B,True)]
assert syms=={1:[9,8],2:[18,16],3:[18,18],4:[18,18]}
w=np.array([1,1,1,1,2]);wt={}
for a in it.product(range(3),repeat=5):
 if w@a%3:continue
 for b in it.product(range(3),repeat=5):
  if sum(b)%3:continue
  key=tuple((a[i]-a[0])%3 for i in [1,2,3])+tuple((b[i]+b[4])%3 for i in [1,2,3]);k=sum(x!=0 or y!=0 for x,y in zip(a,b));wt[key]=min(wt.get(key,6),k)
coords=np.array(list(it.product(range(3),repeat=3)));om=np.exp(2j*np.pi/3)
cart=[];maxweight=[];supports=[]
for group in range(3):
 for h in [np.array([1,-1,0]),np.array([0,1,-1])]:
  vals=np.array([(h[i] if s==group else 0)-(h[j] if (s+1)%3==group else 0) for s,i,j in coords]);cart.append(vals)
  support=[]
  for z in it.product(range(3),repeat=3):
   coef=np.sum(vals*om**(-coords@z))/27
   if abs(coef)>1e-9:support.append((z,wt[(0,0,0)+z],coef))
  maxweight.append(max(k for z,k,c in support));supports.append(len(support))
assert rk(cart)==6 and maxweight==[2]*6
rootweights=[];root_matrices=[]
for g in range(3):
 for i,j in it.permutations(range(3),2):
  T=np.zeros((27,27),complex)
  for s,r,c in coords:
   src=np.ravel_multi_index((s,r,c),(3,)*3)
   if s==g and r==j:T[np.ravel_multi_index((s,i,c),(3,)*3),src]+=1
   if (s+1)%3==g and c==i:T[np.ravel_multi_index((s,r,j),(3,)*3),src]-=1
  root_matrices.append(T);maxw=0
  for key,k in wt.items():
   a,b=np.array(key[:3]),np.array(key[3:]);dest=np.ravel_multi_index(((coords+a)%3).T,(3,)*3);coef=np.sum(T[dest,np.arange(27)]*om**(-coords@b))/27
   if abs(coef)>1e-9:maxw=max(maxw,k)
  rootweights.append(maxw)
assert rootweights==[3]*18
C=2*np.eye(6,dtype=int)
for i,j in [(0,1),(1,2),(2,3),(3,4),(2,5)]:C[i,j]=C[j,i]=-1
roots={tuple(x) for x in np.eye(6,dtype=int)};todo=list(roots)
while todo:
 x=np.array(todo.pop())
 for j in range(6):
  y=x.copy();y[j]-=int(C[j]@x);key=tuple(y)
  if key not in roots:roots.add(key);todo.append(key)
positive=[x for x in roots if min(x)>=0];heights=sorted(int(sum(x)) for x in positive if x[0]);assert len(roots)==72 and len(heights)==16 and all(x[0]==1 for x in positive if x[0])
def hilbert(k):
 p=Q(1)
 for h in heights:p*=Q(h+k,h)
 assert p.denominator==1;return p.numerator
hil=[dict(k=k,chi=hilbert(k)) for k in range(-15,6)];assert hilbert(1)==27 and all(hilbert(k)==0 for k in range(-11,0)) and hilbert(-12)==1
M=np.zeros((8,8,8));M[0,:,:]=np.eye(8);M[:,0,:]=np.eye(8)
for i in range(1,8):M[i,i,0]=-1
M[1:,1:,1:]=phi;hopf=0
for u,v in rng.normal(size=(200,2,8)):
 z=np.einsum('i,j,ijk->k',u,v*np.r_[1.,-np.ones(7)],M);a=u@u;b=v@v;hopf=max(hopf,abs(a*b-z@z)/(1+a*b))
assert hopf<1e-12
select=[]
for lam in [0,.05,.0625,.08,.125,.2,.25,.3]:
 vals=[.75-.5/d-lam*math.log2(d) for d in [1,2,4,8]];select.append(dict(cost=lam,scores=vals,winners=[d for d,s in zip([1,2,4,8],vals) if abs(s-max(vals))<1e-12]))
result=dict(householder_residual=res,product_charge_tests=charges,product_minimum_ambient_lower_bound=8,linearized_symbol_ranks=syms,cartan_maxweights=maxweight,cartan_support_sizes=supports,root_maxweights=rootweights,EIII_positive_root_heights=heights,EIII_line_indices=hil,hopf_null_residual=hopf,selection=select)
# Exact cubic derivative constraints over Q(omega).
mon={}
def flat(s,i,j):return 9*s+3*i+j
for s in range(3):
 for p in it.permutations(range(3)):
  invs=sum(p[i]>p[j] for i in range(3) for j in range(i+1,3));mon[tuple(sorted(flat(s,i,p[i]) for i in range(3)))]=(-1)**invs
for i,j,k in it.product(range(3),repeat=3):mon[tuple(sorted([flat(0,i,j),flat(1,j,k),flat(2,k,i)]))]=-1
assert len(mon)==45
def columns(key):
 a,b=np.array(key[:3]),np.array(key[3:]);src=np.ravel_multi_index(((coords-a)%3).T,(3,)*3);phase=(coords[src]@b)%3
 for inds,coef in mon.items():
  for j,dest in enumerate(inds):yield tuple(sorted(inds[:j]+(int(src[dest]),)+inds[j+1:])),coef,int(phase[dest])
def modrank(keys,p,root):
 piv={}
 for key in keys:
  col=defaultdict(int)
  for idx,c,s in columns(key):col[idx]=(col[idx]+c*pow(root,s,p))%p
  col={k:v for k,v in col.items() if v}
  while col:
   k=min(col);c=col[k]
   if k not in piv:
    inv=pow(c,-1,p);piv[k]={i:v*inv%p for i,v in col.items()};break
   for i,v in piv[k].items():
    n=(col.get(i,0)-c*v)%p
    if n:col[i]=n
    elif i in col:del col[i]
 return len(piv)
zero=(Q(0),Q(0));one=(Q(1),Q(0));powers=[one,(Q(0),Q(1)),(Q(-1),Q(-1))]
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def neg(x):return (-x[0],-x[1])
def mul(x,y):
 a,b=x;c,d=y;return (a*c-b*d,a*d+b*c-b*d)
def inv(x):
 a,b=x;z=a*a-a*b+b*b;return ((a-b)/z,-b/z)
def exactrank(keys):
 piv={}
 for key in keys:
  col={}
  for idx,c,s in columns(key):
   v=powers[s];v=v if c==1 else neg(v);col[idx]=add(col.get(idx,zero),v)
  col={k:v for k,v in col.items() if v!=zero}
  while col:
   k=min(col);c=col[k]
   if k not in piv:
    ci=inv(c);piv[k]={i:mul(v,ci) for i,v in col.items()};break
   for i,v in piv[k].items():
    n=add(col.get(i,zero),neg(mul(c,v)))
    if n!=zero:col[i]=n
    elif i in col:del col[i]
 return len(piv)
modres={}
for k in [2,3,4]:
 keys=[key for key,v in wt.items() if v<=k];rr=modrank(keys,7,2);re=exactrank(keys);assert rr==re
 modres[k]=dict(columns=len(keys),rank_mod7=rr,exact_rank=re,compact_nullity=len(keys)-re)
assert [modres[k]['compact_nullity'] for k in [2,3,4]]==[8,38,78]
result['cubic_modular_rank']=modres
# Numerical compact Lie closures using independent cubic derivative matrix.
allrows=list(it.combinations_with_replacement(range(27),3));rowid={k:i for i,k in enumerate(allrows)}
def kernel(k):
 keys=[key for key,v in wt.items() if v<=k];D=np.zeros((len(allrows),len(keys)),complex);Ws=[]
 for j,key in enumerate(keys):
  a,b=np.array(key[:3]),np.array(key[3:]);src=np.ravel_multi_index(((coords-a)%3).T,(3,)*3);phase=(coords[src]@b)%3;W=np.zeros((27,27),complex);W[np.arange(27),src]=om**phase;Ws.append(W)
  for idx,c,s in columns(key):D[rowid[idx],j]+=c*om**s
 ev,V=np.linalg.eigh(D.conj().T@D);n=modres[k]['compact_nullity'];assert max(abs(ev[:n]))<1e-8 and ev[n]>1e-5
 A=np.einsum('ij,ikl->jkl',V[:,:n],np.array(Ws));B=[]
 def extend(x):
  x=x.copy()
  for _ in range(2):
   for b in B:x-=np.vdot(b,x).real*b
  norm=np.linalg.norm(x)
  if norm>1e-8:B.append(x/norm)
 for a in A:extend((a-a.conj().T)/2);extend(1j*(a+a.conj().T)/2)
 assert len(B)==n
 i=0
 while i<len(B):
  for j in range(i):extend(B[i]@B[j]-B[j]@B[i])
  i+=1
  assert len(B)<=78
  if len(B)==78:break
 B=np.array(B);N=len(B);br=np.array([[np.vdot(c,a@b-b@a).real for c in B] for a,b in it.product(B,repeat=2)]).reshape(N,N,N)
 R=[1j*np.diag(v) for v in cart]+[v for T in root_matrices for v in [(T-T.conj().T)/2,1j*(T+T.conj().T)/2]]
 residue=max(np.linalg.norm(a-sum(np.vdot(b,a).real*b for b in B)) for a in R)
 return dict(trinification_residual=float(residue),initial=n,closure=N,center=N-rk(br.transpose(1,2,0).reshape(N*N,N)),derived=rk(br.reshape(N*N,N)))
result['compact_closures']={k:kernel(k) for k in [2,3]}
assert result['compact_closures'][2]['closure']==24 and result['compact_closures'][2]['trinification_residual']<1e-8
assert result['compact_closures'][3]['closure']==78
# Explicit stabilizer of imaginary unit in G2.
S=[]
for i,j in it.combinations(range(7),2):
 a=np.zeros((7,7));a[i,j]=1;a[j,i]=-1;S.append(a)
D=np.array([(np.einsum('ai,ajk->ijk',a,phi)+np.einsum('aj,iak->ijk',a,phi)+np.einsum('ak,ija->ijk',a,phi)).ravel() for a in S]).T
E=np.array([a[:,-1] for a in S]).T
_,_,vh=np.linalg.svd(np.vstack([D,E]),full_matrices=False);A=np.einsum('ij,jkl->ikl',vh[-8:],np.array(S))
assert rk(D)==7 and rk(np.vstack([D,E]))==13 and rk(A.reshape(56,7))==6
result['octonionic_stabilizer']={'G2_dim':21-rk(D),'SU3_dim':21-rk(np.vstack([D,E])),'fixed_imaginary_dim':7-rk(A.reshape(56,7)),'fixed_Lorentz_dim':4,'cubic_hessian_signature':[1,9,17]}
# Exact root support from cyclotomic elimination with provenance.
def exact_null(keys):
 piv={};rels=[]
 for j,key in enumerate(keys):
  col={};rel={j:one}
  for idx,c,s in columns(key):
   v=powers[s];v=v if c==1 else neg(v);col[idx]=add(col.get(idx,zero),v)
  col={k:v for k,v in col.items() if v!=zero}
  while col:
   k=min(col);c=col[k]
   if k not in piv:
    ci=inv(c);piv[k]=({i:mul(v,ci) for i,v in col.items()},{i:mul(v,ci) for i,v in rel.items()});break
   for target,source in [(col,piv[k][0]),(rel,piv[k][1])]:
    for i,v in source.items():
     n=add(target.get(i,zero),neg(mul(c,v)))
     if n!=zero:target[i]=n
     elif i in target:del target[i]
  else:rels.append(rel)
 return rels
weights=np.array(cart).T
def support(keys,rel):
 A={}
 for j,c in rel.items():
  key=keys[j];a,b=np.array(key[:3]),np.array(key[3:]);dest=np.ravel_multi_index(((coords+a)%3).T,(3,)*3);phase=(coords@b)%3
  for i,z in enumerate(dest):
   pair=(int(z),i);A[pair]=add(A.get(pair,zero),mul(c,powers[int(phase[i])]))
 return {tuple(int(x) for x in weights[i]-weights[j]) for (i,j),c in A.items() if i!=j and c!=zero}
rootsets={};details={}
for k in [2,3,4]:
 keys=[key for key,v in wt.items() if v<=k];rels=exact_null(keys);assert len(rels)==modres[k]['compact_nullity'];allr=set();counts=[]
 for rel in rels:
  rs=support(keys,rel);allr|=rs;counts.append(len(rs))
 rootsets[k]=allr;details[k]=dict(nullity=len(rels),direct_root_count=len(allr),root_counts_per_nullvector=counts)
allroots=rootsets[4];assert len(allroots)==72
for k,rs in rootsets.items():
 rs=set(rs)
 while True:
  new=rs|{tuple(a+b for a,b in zip(x,y)) for x,y in it.product(rs,repeat=2) if tuple(a+b for a,b in zip(x,y)) in allroots}
  if new==rs:break
  rs=new
 details[k]['closure_root_count']=len(rs);details[k]['closure_dimension']=len(rs)+6
assert details[2]['closure_dimension']==24 and details[3]['closure_dimension']==78
result['exact_root_closure']=details

print(json.dumps({k:v for k,v in result.items() if k!='product_charge_tests'},indent=2))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(result,indent=2)+'\n')
