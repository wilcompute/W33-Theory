import itertools,json,math,random
import numpy as np
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

class Presentation:
 def __init__(self): self.name=[];self.rows=[]
 def var(self,name):
  k=len(self.name);self.name.append(name);return k
 def eq(self,*pairs):
  r={}
  for i,v in pairs:r[i]=r.get(i,0)+v
  r={i:v for i,v in r.items() if v}
  self.rows.append(r);return r
 def output(self,name,*pairs):
  j=self.var(name);self.eq((j,1),*((i,-v) for i,v in pairs));return j
 def mul(self,x,a,prefix):
  y=x
  assert a>=1
  for k,b in enumerate(bin(a)[3:]):
   y=self.output(prefix+str(k)+'d',(y,2))
   if b=='1':y=self.output(prefix+str(k)+'a',(y,1),(x,1))
  return y
 def sum_tree(self,items,prefix):
  k=0
  while len(items)>1:
   out=[]
   for i in range(0,len(items)-1,2):
    out.append(self.output(prefix+str(k),(items[i],1),(items[i+1],1)));k+=1
   if len(items)%2:out.append(items[-1])
   items=out
  return items[0]
 def dense(self,rows=None):
  rows=self.rows if rows is None else rows
  M=np.zeros((len(rows),len(self.name)),dtype=np.int64)
  for j,r in enumerate(rows):
   for i,v in r.items():M[j,i]=v
  return M
def construct(ms,block=True):
 P=Presentation();g=math.gcd(*ms);a=[m//g for m in ms];d=sum(a)
 refs=[P.var('r'+str(i)) for i in range(len(ms))]
 for i in range(1,len(ms)):P.eq((refs[i],1),(refs[(i-1)//2],-1))
 us=[P.var('u'+str(i)) for i in range(len(ms))]
 s=P.var('s')
 P.eq((refs[0],1),(us[0],-1))
 xs=[P.output('x'+str(i),(u,1),(r,-1)) for i,(u,r) in enumerate(zip(us,refs))]
 z=P.output('z',(s,1),(refs[0],-1))
 w=P.mul(z,d,'w')
 leaves=[P.mul(x,b,'a'+str(i)+'_') for i,(x,b) in enumerate(zip(xs,a))]
 y=P.sum_tree(leaves,'y');P.eq((w,1),(y,-1))
 mean_rows=P.rows.copy()
 vs=[]
 if block:
  for i,m in enumerate(ms):
   vv=[P.var('v%d_%d'%(i,j)) for j in range(m)]
   vs.append(vv);end=P.sum_tree(vv,'vsum'+str(i)+'_');P.eq((end,1))
 hard=P.rows.copy()
 for k in xs:P.eq((k,1))
 for vv in vs:
  for k in vv[1:]:P.eq((k,1),(vv[0],-1))
 old=P.rows.copy()
 P.eq((z,1))
 for vv in vs:P.eq((vv[0],1))
 new=P.rows.copy()
 return P,hard,old,new,dict(d=d,a=a,xs=xs,z=z,w=w,y=y,mean_rows=mean_rows,refs=refs,us=us)
def snf(A):
 D=smith_normal_form(Matrix(A.tolist()),domain=ZZ)
 return [abs(int(D[i,i])) for i in range(min(D.shape)) if D[i,i]!=0]
def count_q(diag,n,q):
 return q**(n-len(diag))*math.prod(math.gcd(q,d) for d in diag)

def native_routes():
 from pathlib import Path
 import os
 from collections import deque,Counter
 p=Path(os.environ.get('FIBRE_SOURCE',str(Path(__file__).resolve().parent.parent/'polar_fugacity_arithmetic_20261222'/'augmented_hodge.py')))
 if not p.exists(): return {'status':'native source unavailable'}
 ns={'__file__':str(p)}
 exec(p.read_text().split('# Sparse numerical')[0],ns)
 N=ns['nv'];edges=ns['edges'];adj=[[] for _ in range(N)]
 for u,v in edges:adj[u].append(v);adj[v].append(u)
 low={i for i in range(N) if len(adj[i])==4};comps=[]
 while low:
  s=min(low);low.remove(s);Q=[s]
  for u in Q:
   for v in adj[u]:
    if v in low:Q.append(v);low.remove(v)
  comps.append(sorted(Q))
 assert len(comps)==1575 and all(len(c)==15 for c in comps)
 selected=[comps[i] for i in (0,7,16)]
 used=set(itertools.chain.from_iterable(selected));blocks=selected+[sorted(set(range(N))-used)]
 summaries=[]
 for block in blocks:
  allowed=set(block);root=min(block);par={root:-1};dep={root:0};queue=deque([root])
  while queue:
   u=queue.popleft()
   for v in adj[u]:
    if v in allowed and v not in par:par[v]=u;dep[v]=dep[u]+1;queue.append(v)
  assert len(par)==len(block)
  dist=Counter()
  for u,v in edges:
   if u not in allowed or v not in allowed:continue
   x,y=u,v;d=0
   while x!=y:
    if dep[x]>=dep[y]:x=par[x]
    else:y=par[y]
    d+=1
   dist[d]+=1
  # exact integral local lifting on a physical spanning tree
  assert dist[1]==len(block)-1
  summaries.append(dict(size=len(block),root=root,bfs_depth=max(dep.values()),path_hist=dict(sorted(dist.items())),max_tree_distance=max(dist),mean_tree_distance=sum(k*v for k,v in dist.items())/sum(dist.values())))
 return summaries

def main():
 tests=0;examples=[]
 for B in range(1,5):
  for ms in itertools.product(range(1,5),repeat=B):
   if sum(ms)>11:continue
   P,h,o,n,info=construct(ms)
   N=sum(ms);d=info['d']
   assert max(len(r) for r in n)<=3 and max(abs(v) for r in n for v in r.values())<=2
   s0,s1,s2=[snf(P.dense(rows)) for rows in (h,o,n)]
   assert len(P.name)-len(s0)==N and set(s0)=={1}
   assert len(P.name)-len(s1)==1 and len(P.name)-len(s2)==1 and set(s2)=={1}
   assert math.prod(s1)==d*math.prod(ms)
   for q in (2,3,4,5,6,7,9,15,16):
    assert count_q(s0,len(P.name),q)==q**N
    assert count_q(s1,len(P.name),q)==q*math.gcd(q,d)*math.prod(math.gcd(q,m) for m in ms)
    assert count_q(s2,len(P.name),q)==q
    tests+=3
   if ms in [(2,3),(3,3),(4,4,2)]:examples.append(dict(ms=ms,d=d,old_torsion=[v for v in s1 if v>1],variables=len(P.name)))
 # large native sparse patch mean arithmetic. Relative block sums treated separately.
 native=[]
 for ms in ([15,15,15,27315],[15]*1575+[1]*3735):
  if len(ms)>10: # compute exact count without dense matrix
   N=sum(ms);g=math.gcd(*ms);d=N//g
   native.append(dict(block_count=len(ms),N=N,d=d,remaining_old={'Z15':1575,'Z27360':1},note='formula only; dense SNF avoided'))
   continue
  P,h,o,n,info=construct(ms,False);A=P.dense(o).astype(float)
  # reference and unit-charge leaf coordinates fixed; neutral variables are independent coordinates.
  # Remove u,s,r columns by retaining x,z and neutral outputs; remove defining x,z relation rows because independent neutral chart.
  drop=set(info['refs']+info['us']+[P.name.index('s')]);keep=[j for j in range(len(P.name)) if j not in drop]
  def pure(rows):return [r for r in rows if not(drop&set(r))]
  M=P.dense(pure(o))[:,keep].astype(float)
  D=M.T@M
  val=np.linalg.eigvalsh(D)
  a=info['a'][-1];d=info['d']
  bound=(a**-2+d**-2)/2
  assert val[0]<=bound*(1+1e-7)
  Mnew=P.dense(pure(n))[:,keep].astype(float)
  Dnew=Mnew.T@Mnew
  valnew=float(np.linalg.eigvalsh(Dnew)[0]);assert 0<valnew<=bound*(1+1e-7)
  Dp=Dnew+np.eye(D.shape[0]); assert np.linalg.eigvalsh(Dp)[0]>=1
  native.append(dict(ms=list(ms),d=d,variables=len(P.name),hard_rows=len(h),old_rows=len(o),neutral_variables=len(keep),neutral_min=float(val[0]),new_minimal_pin_neutral_min=valnew,rayleigh_bound=bound,all_neutral_pinned_min=float(np.linalg.eigvalsh(Dp)[0]),old_torsion_orders=list(ms)+[d]))
 print(json.dumps(dict(exact_modular_checks=tests,examples=examples,native=native,native_tree_routes=native_routes()),indent=2))
if __name__=='__main__':main()
