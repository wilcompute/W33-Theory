from rootdata import *
import json
from pathlib import Path
D=json.load(open(Path(__file__).with_name('exact.json')));rows={tuple(tuple(x)for x in t):F(v)for t,v in zip(D['triples'],D['modular'][0]['values'])}
dims=[4,3,3,4,4];p=101
R=roots8();a=(2,-2,0,0,0,0,0,0);b=(0,2,-2,0,0,0,0,0);fam=lambda r:int(dot(r,a)+2*dot(r,b))%3
R6=[r for r in R if dot(r,a)==dot(r,b)==0];S6=simple(R6)
P=[tuple(F(sum(r[:3]),3)for _ in range(3))+tuple(F(x)for x in r[3:]) for r in R];C6=coord(P,S6);top=max(R6,key=lambda r:sum(C6[tuple(map(F,r))]));marks=tuple(map(int,C6[tuple(map(F,top))]))
W=sorted(set(p for p,r in zip(P,R)if fam(r)==1));wc=[C6[w]for w in W];rc=[C6[tuple(map(F,r))]for r in R6]
idx={w:i for i,w in enumerate(W)}
sid,nid=0,1
assert dot(W[sid],W[nid])==F(1,3)
def partners(i,j): return idx.get(tuple(-x-y for x,y in zip(W[i],W[j])))
def rank(A):
 A=np.array(A,dtype=np.int64)%p;k=0
 for j in range(A.shape[1]):
  v=next((v for v in range(k,len(A))if A[v,j]),None)
  if v is None:continue
  A[[k,v]]=A[[v,k]];A[k]=A[k]*pow(int(A[k,j]),-1,p)%p
  for i in range(k+1,len(A)):A[i]=(A[i]-A[i,j]*A[k])%p
  k+=1
 return k
def mod(x):return x.numerator*pow(x.denominator,-1,p)%p
YT={}
for a,b,c in it.product(range(5),repeat=3):
 if (a+b+c)%5:continue
 YT[a,b,c]=np.array([[[mod(rows.get(tuple(sorted(((a,i),(b,j),(c,k)))),F(0)))for k in range(dims[c])]for j in range(dims[b])]for i in range(dims[a])],dtype=np.int64)
centers=[i for i in range(27)if partners(sid,i)!=None and partners(nid,i)!=None];assert len(centers)==5
l=(1,0,1,0,0,1);ph=[int(sum(x*y for x,y in zip(w,l)))%5 for w in wc]
pr=[sum(x*y for x,y in zip(w,l))for w in rc]
bind=[r for r,t in zip(R6,pr)if t%5==0 and dot(r,W[sid])==dot(r,W[nid])==0]
assert len(bind)==8
groups=[]
for i in centers:
 group=[j for j in centers if j==i or tuple(x-y for x,y in zip(W[i],W[j])) in bind]
 groups.append((i,len(group)))
print("centers",groups,"phase S,N",ph[sid],ph[nid],"phase info",[(i,ph[i],ph[partners(sid,i)],ph[partners(nid,i)])for i in centers],flush=True)
assert sorted(n for i,n in groups)==[2,2,3,3,3]
def calc(vS,vN):
 out={}
 for i,n in groups:
  a,b,c,d,e=[(-ph[k])%5 for k in [sid,nid,i,partners(sid,i),partners(nid,i)]]
  NS=np.einsum('i,ijk->jk',vS,YT[a,c,d])%p;NN=np.einsum('i,ijk->jk',vN,YT[b,c,e])%p
  out[n]=[dims[c],dims[d],dims[e],rank(np.hstack([NS,NN]))]
 return out
# Generic rank sample and special sparse vevs from radical/cube directions.
rng=np.random.default_rng(42);a,b=(-ph[sid])%5,(-ph[nid])%5
sample=Counter();witness={}
ss=[np.array([mod(F(v))for v in json.load(open(Path(__file__).with_name("split.json")))[0]['h']]),*np.eye(dims[a],dtype=int)]
rr=json.load(open(Path(__file__).with_name("radical.json")))['radicals'];nn=[np.array([mod(F(v))for v in rr[str(b)]]),*np.eye(dims[b],dtype=int)]
for v,w in it.chain(it.product(ss,nn),((rng.integers(0,p,dims[a]),rng.integers(0,p,dims[b]))for i in range(1000))):
 o=calc(v,w);key=tuple(tuple(o[n])for n in (3,2));sample[key]+=1;witness.setdefault(key,[v.tolist(),w.tolist()])
print("spectrum",sample,flush=True)
# Exact rational witness: hS=e1, hN is t=4 common radical.
import sympy as sp
hS=sp.eye(4)[:,1];hN=sp.Matrix([sp.Rational(x)for x in rr['4']])
assert ph[sid]==0 and ph[nid]==1
witness_exact={}
for i,n in groups:
 a,b,c,d,e=[(-ph[k])%5 for k in [sid,nid,i,partners(sid,i),partners(nid,i)]]
 def v(h,a,c,d):
  return sp.Matrix(dims[c],dims[d],lambda j,k:sum(h[l]*sp.Rational(rows.get(tuple(sorted(((a,l),(c,j),(d,k)))),F(0)))for l in range(dims[a])))
 NS=v(hS,a,c,d); NN=v(hN,b,c,e)
 z=[dims[c],dims[d],dims[e],NS.row_join(NN).rank()]
 assert z[-1]==(4 if n==3 else 3)
 witness_exact[n]=z

out=[dict(triplet=q[0],doublet=q[1],samples=n,witness=witness[q])for q,n in sample.items()]
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(label=l,singlet_phases=[ph[sid],ph[nid]],centers=groups,results=out,exact_witness=dict(S=list(map(str,hS)),N=list(map(str,hN)),ranks=witness_exact)),indent=2)+"\n")
