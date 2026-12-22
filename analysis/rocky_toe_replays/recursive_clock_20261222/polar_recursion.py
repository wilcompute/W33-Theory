"""q-Pascal recursion of exceptional frame/reference flags, E8 coordinate bridge and scaling."""
import itertools,math,json,collections
from pathlib import Path
import sympy as s
from fractions import Fraction as F
def gb(n,k,q):
 v=F(1)
 for i in range(k):v*=F(q**(n-i)-1,q**(k-i)-1)
 assert v.denominator==1
 return int(v)
def count(m,k,q):return gb(m,k,q)*math.prod(q**(m-i-1)+1 for i in range(k))
def binary(m,Q=None,B=None):
 n=1<<(2*m)
 if Q is None:
  mask=(1<<m)-1
  Q=lambda x:((x&mask)&(x>>m)).bit_count()%2
  B=lambda x,y:Q(x^y)^Q(x)^Q(y)
 pts=[i for i in range(1,n) if Q(i)==0]
 orth=[{y for y in pts if not B(x,y)} for x in range(n)]
 levels=[{(0,)}]
 for k in range(1,m+1):
  L=set()
  for U in levels[-1]:
   p=set(pts)
   for u in U:p&=orth[u]
   for v in p-set(U):L.add(tuple(sorted(U+tuple(x^v for x in U))))
  assert len(L)==count(m,k,2);levels.append(L)
 return levels,Q,B
def flagstats(m,q,levels,B):
 cells=levels[m-2];frames=levels[m-1];S=[set(f) for f in frames]
 # subspace containment via all (m-2)-subspaces, small enough for q on rank<=4.
 refs=collections.Counter();local_hist=collections.Counter();total=0
 for c in cells:
  C=set(c);v=[i for i,f in enumerate(S) if C<=f]
  assert len(v)==(q+1)**2
  for i in v:refs[i]+=1
  non=[0]*len(v);col=[0]*len(v)
  for i,j in itertools.combinations(range(len(v)),2):
   u=next(x for x in frames[v[i]] if x not in C);w=next(x for x in frames[v[j]] if x not in C)
   d=bool(B(u,w))
   if d:non[i]+=1;non[j]+=1
   else:col[i]+=1;col[j]+=1
   total+=1
  assert set(non)=={q*q} and set(col)=={2*q}
  local_hist[(q*q,2*q)]+=1
 r=gb(m-1,1,q);assert set(refs.values())=={r}
 return {'q':q,'rank':m,'singular_counts':list(map(len,levels)),'frames':len(frames),'cells':len(cells),'flags':len(frames)*r,'ref_degree':r-1,'noncol_degree':q*q,'col_degree':2*q,'cell_pair_checks':total}
rows=[]
for m in (2,3,4):
 L,Q,B=binary(m);rows.append(flagstats(m,2,[sorted(z) for z in L],B))
# direct rank two/three, q=3,5, use projective representatives of singular vectors.
def prime(m,q):
 # encode projective points as normalized tuples
 def canon(x):
  i=next((i for i,a in enumerate(x) if a),None)
  if i is None:return None
  t=pow(x[i],-1,q);return tuple(a*t%q for a in x)
 Q=lambda x:sum(x[i]*x[m+i] for i in range(m))%q
 B=lambda x,y:sum(x[i]*y[m+i]+y[i]*x[m+i] for i in range(m))%q
 pts=[v for v in itertools.product(range(q),repeat=2*m) if any(v) and next(a for a in v if a)==1 and Q(v)==0]
 if m==2:levels=[[()],[(v,) for v in pts],[]]
 else:
  lines=set()
  for i,u in enumerate(pts):
   for v in pts[i+1:]:
    if B(u,v)==0:lines.add(tuple(sorted([v]+[canon(tuple((a+t*b)%q for a,b in zip(u,v))) for t in range(q)])))
  assert len(lines)==count(m,2,q)
  levels=[[()],[(v,) for v in pts],sorted(lines),[]]
 # only counts maximal level by incidence formula; not needed for flags, mark separately.
 d=flagstats(m,q,levels,B);d['singular_counts'][-1]=count(m,m,q);d['maximals_count_formula_only']=True
 return d
for q,m in [(3,2),(3,3),(5,2),(5,3)]:rows.append(prime(m,q))
# E8 direct map in integral simple-root coordinates; use exact doubled Euclidean basis.
ns={'__file__':__file__};exec(Path(__file__).with_name('d4_relational_cells.py').read_text().split('# Exact polynomial identity')[0],ns)
frames=ns['F'];roots=ns['ns']['R'];cells=ns['cells'];adj=ns['adj']
S=[(1,-1,-1,-1,-1,-1,-1,1),(2,2,0,0,0,0,0,0),(-2,2,0,0,0,0,0,0),(0,-2,2,0,0,0,0,0),(0,0,-2,2,0,0,0,0),(0,0,0,-2,2,0,0,0),(0,0,0,0,-2,2,0,0),(0,0,0,0,0,-2,2,0)]
M=s.Matrix(S).T;inv=M.inv();A=M.T*M/4
def qE(x):
 v=s.Matrix([(x>>i)&1 for i in range(8)]);return int((v.T*A*v)[0]/2)%2
Qtab=[qE(x) for x in range(256)];bE=lambda x,y:Qtab[x^y]^Qtab[x]^Qtab[y]
rv=[]
for r in roots:
 p=inv*s.Matrix(r);assert all(a.q==1 for a in p);rv.append(sum((int(v)%2)<<i for i,v in enumerate(p)))
assert len(set(rv))==120 and all(Qtab[v] for v in rv)
L,_,_=binary(4,lambda x:Qtab[x],bE)
U=[]
for f in frames:
 rr=[rv[i] for i in range(120) if f>>i&1]
 u=tuple(x for x in range(256) if not Qtab[x] and all(not bE(x,r) for r in rr))
 assert u in L[3]
 assert set(rr)=={v for v in rv if all(not bE(v,x) for x in u)}
 U.append(u)
assert len(set(U))==2025
W=[];checks=0;col=0
for C in cells:
 w=tuple(sorted(set.intersection(*(set(U[i]) for i in C))));assert w in L[2];W.append(w)
 assert set(C)=={i for i,u in enumerate(U) if set(w)<=set(u)}
 for i,j in itertools.combinations(C,2):
  x=next(v for v in U[i] if v not in w);y=next(v for v in U[j] if v not in w)
  assert bool(bE(x,y))==(j in adj[i]);checks+=1;col+=int(not bE(x,y))
assert len(set(W))==1575
# Equal-edge normalized Laplacian spectral gap bound by a frame-indicator test:
# E numerator degree q² times number flags in that frame divided by all flags.
ladder=[]
for q in (2,3,5):
 for m in range(3,11):
  f=count(m,m-1,q);c=count(m,m-2,q);r=gb(m-1,1,q);d=q*q+r-1
  assert f*r==c*(q+1)**2
  bound=F(q*q*f,d*(f-1))
  ladder.append({'q':q,'rank':m,'frames':f,'cells':c,'flags':f*r,'degree':d,'normalized_gap_upper':float(bound),'coin_type_relaxation_gap':float(F(4,d))})
print(json.dumps({'enumerations':rows,'E8_frame_objects':len(U),'E8_cell_objects':len(W),'E8_pair_checks':checks,'collinear_pairs':col,'noncollinear_pairs':checks-col,'q_Pascal_ladder':ladder},indent=2))
