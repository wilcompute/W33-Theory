"""Exact characteristic-zero original line-bundle cup tensor on Tian-Yau
via Laurent Cech on blowdown. Test equivalence to Levi-Civita determinant."""
import json,itertools as it,numpy as np
from pathlib import Path
from collections import defaultdict
P=Path(__file__).parent
# Reuse exact, already verified Fermat blowdown and jet routines only.
g={};exec((P/'toe_20261211_tianyau_exact_cyclotomic_yoneda.py').read_text().split('# b_j coefficient of y_j')[0],g)
K=g['K'];w=g['w'];zz=g['zz'];ar=g['ar'];rr=g['rr'];null=g['null'];ev=g['ev'];mons=g['mons'];pts=g['pts'];xpol=g['xpol'];pm=g['pm'];Q,gV=g['quot'](ev(4,2));assert Q.shape==(3,18)
b=zz((4,10))
for i,j in enumerate([0,1,3,2]):b[j]=(i+1)*xpol[i]
N0,_=null(ev(5,2));B=np.column_stack([pm(q,3,5)@N0 for q in b]);N,_=null(B);assert N.shape==(12,3)
def dic(v,d):return {e:c for e,c in zip(mons(d),v) if c}
def add(*ds):
 z=defaultdict(lambda:K.zero)
 for d in ds:
  for e,c in d.items():z[e]+=c
 return {e:c for e,c in z.items() if c}
def scale(d,z):return {e:c*z for e,c in d.items() if c*z}
def mul(a,b):
 z=defaultdict(lambda:K.zero)
 for e,c in a.items():
  for f,d in b.items():z[tuple(i+j for i,j in zip(e,f))]+=c*d
 return {e:c for e,c in z.items() if c}
bd=[dic(q,3) for q in b];pairs=[(0,1),(0,2),(1,2)]
def alpha(k):
 t={tuple(-1-int(i==k) for i in range(3)):K.one};a=[[{} for _ in range(4)] for _ in range(3)]
 for j,q in enumerate(bd):
  for e,c in mul(q,t).items():
   r=next(i for i in range(3) if e[i]>=0);a[pairs.index(tuple(i for i in range(3) if i!=r))][j][e]=((-1)**r)*c
  assert add(a[0][j],scale(a[1][j],-1),a[2][j])==mul(q,t)
 return a
def jet0(co):
 assert not add(co[0],scale(co[1],-1),co[2])
 # find beta0 of delta beta = co
 d={}
 for e in set().union(*co):
  neg=[i for i,z in enumerate(e) if z<0];vals=[z.get(e,K.zero) for z in co]
  assert len(neg)<=1
  if neg==[0]:d[e]=-vals[0]
 out=[]
 from math import comb
 for q in pts:
  assert q[0]==K.one
  for i,j in g['jetbasis'](2):
   z=K.zero
   for e,c in d.items():
    assert e[1]>=0 and e[2]>=0
    if e[1]>=i and e[2]>=j:z+=c*comb(e[1],i)*comb(e[2],j)*q[1]**(e[1]-i)*q[2]**(e[2]-j)
   out.append(z)
 return ar(out)
# eigenbasis of H1(2R) via exact projector (as finite field).
G=Q@g['jetaction'](4,2)@gV;J=zz((3,3))
for i in range(3):
 x,_=null(G-g['eye'](3)*w**i);assert x.shape==(3,1);J[:,i]=x[:,0]
Jinv=g['inv'](J)
secs=[[dic(v,5) for v in (N0@N[:,j].reshape(4,3).T).T] for j in range(3)]
C=zz((3,3,3))
for i,s in enumerate(secs):
 assert not add(*(mul(a,b) for a,b in zip(s,bd)))
 for j in range(3):
  a=alpha(j);co=[add(*(mul(s[k],r[k]) for k in range(4))) for r in a]
  C[i,j]=Jinv@Q@jet0(co)
# Search independent axis permutations so nonzero support is the six permutations.
perms=list(it.permutations(range(3)));sign=lambda q:(-1)**sum(q[i]>q[j] for i,j in it.combinations(range(3),2))
for y,z in it.product(perms,repeat=2):
 A=C[:,y,:][:,:,z]
 if all(bool(A[q])==(q in perms) for q in it.product(range(3),repeat=3)):break
else:raise AssertionError('support not determinant')
even=K.one;odd=K.one
for q in perms:
 if sign(q)>0:even*=A[q]
 else:odd*=A[q]
assert even==-odd and even
# Explicit nonzero diagonal rescalings making tensor epsilon.
# set a0=b0=c0=1 and choose c1=1 as extra free gauge; solve remaining.
v={q:K.convert(sign(q))/A[q] for q in perms}
a=[K.one,K.one,K.one];b0=[K.one,K.one,K.one];c0=[K.one,K.one,K.one]
# q=(0,2,1): b2=v021; (2,0,1): a2=v201; (2,1,0): b1=v210/a2
b0[2]=v[0,2,1];a[2]=v[2,0,1];b0[1]=v[2,1,0]/a[2];c0[2]=v[0,1,2]/b0[1];a[1]=v[1,0,2]/c0[2]
assert all(A[q]*a[q[0]]*b0[q[1]]*c0[q[2]]==K.convert(sign(q)) for q in perms)
fmt=lambda x:str(K.to_sympy(x))
returnval={'field':'Q(omega), omega^2+omega+1=0','exact_tensor':[[[fmt(C[i,j,k]) for k in range(3)] for j in range(3)] for i in range(3)],'permutations_y_z':[list(y),list(z)],'even_product':fmt(even),'odd_product':fmt(odd),'rescalings':[[fmt(q) for q in x] for x in [a,b0,c0]],'epsilon_normal_form':True,'scope':'actual original L1,L2,L3 cup tensor in characteristic zero; invariant under independent GL3 basis changes. Full filtered V cubic beyond mixed component not determined.'}
(P/'toe_20261215_base_cup_determinant_exact_results.json').write_text(json.dumps(returnval,indent=2)+'\n');print('PASS exact determinant normal form',returnval,flush=True)
