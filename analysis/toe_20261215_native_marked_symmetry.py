"""Projective symplectic similitude action on actual native graph and marked
cycle module; test symmetry-compatible rank14 quotient and switch frames."""
import itertools as it,json,numpy as np
from collections import Counter,deque
from pathlib import Path
from toe_20261215_depth_and_exchange import graph
P=Path(__file__).parent
def main():
 E,M,adj,L=graph()
 def norm(v):
  v=np.array(v)%3;a=next(c for c in v if c);return tuple(map(int,v*a%3))
 pts=sorted({norm(v) for v in it.product(range(3),repeat=4) if any(v)});assert len(pts)==40
 pp=np.array(pts);pi={v:i for i,v in enumerate(pts)}
 J=np.array([[0,0,1,0],[0,0,0,1],[-1,0,0,0],[0,-1,0,0]])
 lines=sorted({tuple(sorted({pi[norm(a)],pi[norm(b)],pi[norm(np.array(a)+b)],pi[norm(np.array(a)-b)]})) for a,b in it.combinations(pts,2) if np.array(a)@J@b%3==0});assert len(lines)==40
 li={v:i for i,v in enumerate(lines)}
 def adjacency(edges):
  a=[[] for _ in range(80)]
  for u,v in edges:a[u].append(v);a[v].append(u)
  return a
 G=adjacency(E);H=adjacency([(a,b+40) for b,line in enumerate(lines) for a in line])
 def iso(c,d):
  while True:
   sig=[[ (co[i],tuple(sorted(co[j] for j in a[i]))) for i in range(80)] for co,a in [(c,H),(d,G)]]
   ids={q:i for i,q in enumerate(sorted(set(sum(sig,[]))))};cc,dd=[[ids[q] for q in l] for l in sig]
   if Counter(cc)!=Counter(dd):return None
   if len(set(cc))==len(set(c)):c,d=cc,dd;break
   c,d=cc,dd
  C=Counter(c)
  if max(C.values())==1:return {i:d.index(c[i]) for i in range(80)}
  z=min((k for k,v in C.items() if v>1),key=lambda k:C[k]);i=c.index(z);n=max(c)+1
  for j,t in enumerate(d):
   if t!=z:continue
   a=c.copy();b=d.copy();a[i]=b[j]=n;out=iso(a,b)
   if out:return out
  return None
 perm=iso([i//40 for i in range(80)],[i//40 for i in range(80)]);assert perm
 assert {tuple(sorted((perm[a],perm[b+40]))) for b,line in enumerate(lines) for a in line}==set(E)
 back={v:k for k,v in perm.items()}
 print('isomorphism found',flush=True)
 def act(A):
  assert np.array_equal(A.T@J@A%3,J%3) or np.array_equal(A.T@J@A%3,-J%3)
  v=[pi[norm(A@x)] for x in pp];return bytes([*v,*(40+li[tuple(sorted(v[i] for i in q))] for q in lines)])
 I=np.eye(4,dtype=int)
 gens=[act(I+np.outer(v,v@J)) for v in [np.array([1,0,0,0]),np.array([0,1,0,0]),np.array([0,0,1,0]),np.array([0,0,0,1]),np.array([1,1,0,0])]]
 gens.append(act(np.diag([1,1,2,2])))
 # bytes.translate efficiently composes permutation maps, pad table
 tables=[g+bytes(range(80,256)) for g in gens]
 e=bytes(range(80));seen={e};Q=[e]
 for g in Q:
  for t in tables:
   h=g.translate(t)
   if h not in seen:seen.add(h);Q.append(h)
 assert len(Q)==51840,len(Q)
 marks={tuple(sorted(E[i])) for i in M};switch=json.loads((P/'toe_20261215_unimodular_chiral_completion_results.json').read_text())['switch_matching'];sw=set(map(tuple,switch))
 stab=[];full_trace_hist=Counter();full_norm_sum=0;full_trace_sum=0
 for g in Q:
  p=[perm[g[back[i]]] for i in range(80)]
  tr=sum(p[a]==a and p[b]==b for a,b in E)-sum(p[i]==i for i in range(80))+1
  full_trace_hist[tr]+=1;full_norm_sum+=tr*tr;full_trace_sum+=tr
  if {(p[a],p[b]) for a,b in marks}==marks:stab.append(p)
 assert full_norm_sum==len(Q) and full_trace_sum==0
 print('original cycle character inner product',full_norm_sum//len(Q),flush=True)
 print('marked stabilizer',len(stab),flush=True)
 # Include dualities only if pivot graph has self-duality; for W(3,3) dual not isomorphic (odd q) generally?
 # Not needed: marked partition preserving group is the natural oriented incidence action.
 def order(p):
  s=set();o=1
  import math
  for i in range(len(p)):
   if i in s:continue
   j=i;k=0
   while j not in s:s.add(j);j=p[j];k+=1
   o=math.lcm(o,k)
  return o
 def cycles(p):
  seen=set();sizes=[]
  for a in range(len(p)):
   if a in seen:continue
   b=a;k=0
   while b not in seen:seen.add(b);k+=1;b=p[b]
   sizes.append(k)
  return sorted(sizes)
 kept=[i for i in range(160) if i not in M];ei={e:i for i,e in enumerate(E)}
 # exact cycle character tr(C1)-tr(C0)+1 for each automorphism
 traces=[];switchstab=[]
 for p in stab:
  ep=[ei[p[a],p[b]] for a,b in E];tr=sum(ep[i]==i for i in kept)-sum(p[i]==i for i in range(80))+1
  traces.append({'order':order(p),'trace_cycle':tr,'point_fixed':sum(p[i]==i for i in range(40)),'line_fixed':sum(p[i]==i for i in range(40,80))})
  if {(p[a],p[b]) for a,b in sw}==sw:switchstab.append(p)
 # construct actual integral cycle matrices in spanning tree coordinates.
 par={0:None};Q0=[0];T=set()
 for a in Q0:
  for b,i in adj[a]:
   if b not in par:par[b]=a;Q0.append(b);T.add(E[i])
 extra=[i for i in kept if E[i] not in T];assert len(extra)==78
 def path(a,b):
  x=[a];y=[b]
  while par[x[-1]] is not None:x.append(par[x[-1]])
  while par[y[-1]] is not None:y.append(par[y[-1]])
  k=next(t for t in x if t in y);return x[:x.index(k)+1]+y[:y.index(k)][::-1]
 Z=np.zeros((160,78),dtype=int)
 for j,i in enumerate(extra):
  a,b=E[i];Z[i,j]=1;p=path(b,a)
  for c,d in zip(p,p[1:]):Z[ei[tuple(sorted((c,d)))],j]=1 if c<d else -1
 B=[]
 for p in stab:
  ep=[ei[p[a],p[b]] for a,b in E];m=np.zeros_like(Z);m[ep]=Z;B.append(m[extra]);assert np.array_equal(Z@m[extra],m)
 assert all(int(np.trace(b))==tr['trace_cycle'] for b,tr in zip(B,traces))
 # rational central isotypic decomp via conjugacy-class sums; factor char polys
 import sympy as sp
 n=len(stab);ids={tuple(p):i for i,p in enumerate(stab)};mul=np.array([[ids[tuple(p[q[j]] for j in range(80))] for q in stab] for p in stab]);identity=ids[tuple(range(80))];inv=[int(np.flatnonzero(mul[i]==identity)[0]) for i in range(n)]
 cls=[];seen=set()
 for i in range(n):
  if i in seen:continue
  q=sorted({int(mul[mul[j,i],inv[j]]) for j in range(n)});cls.append(q);seen.update(q)
 # build generic central operator, integer eigenvalues or irreducible rational modules.
 C=[sum(B[i] for i in q) for q in cls];central=sum((j+2)**2*c for j,c in enumerate(C))
 x=sp.symbols('x');cp=sp.Poly(sp.Matrix(central).charpoly(x).as_expr(),x);F=sp.factor_list(cp)[1]
 dims=[(str(f.as_expr()),f.degree(),m,f.degree()*m) for f,m in F]
 invariant_rank=sum(t['trace_cycle'] for t in traces)//n
 # Natural quotient from central summands? list subset sums of dimensions.
 possible=[list(i for i in range(len(dims)) if mask>>i&1) for mask in range(1<<len(dims)) if sum(dims[i][3] for i in range(len(dims)) if mask>>i&1)==14] if len(dims)<=20 else []
 # G action on marked switch matching
 S=[tuple(q) for q in switch[3:]];ss={e:i for i,e in enumerate(S)};switchtypes=Counter(tuple(cycles([ss[p[a],p[b]] for a,b in S])) for p in switchstab)
 return {'PGSp_order':len(Q),'original_cycle_rank':81,'original_cycle_character_norm':full_norm_sum//len(Q),'original_cycle_trace_histogram':dict(full_trace_hist),'original_cycle_irreducible':True,'marked_stabilizer_order':n,'marked_stabilizer_traces':traces,'marked_stabilizer_order_histogram':dict(Counter(t['order'] for t in traces)),'marked_stabilizer_permutations':stab,'cycle_invariant_rank':invariant_rank,'central_class_sizes':[len(c) for c in cls],'central_rational_components':dims,'rank14_central_summand_choices':possible,'switch_frame_stabilizer_order':len(switchstab),'switch_frame_cycle_types':[{'type':list(k),'count':v} for k,v in switchtypes.items()],'switch_permutations':[[ss[p[a],p[b]] for a,b in S] for p in switchstab],'cycle_basis_edges':extra,'central_operator':central.tolist(),'scope':'partition-preserving projective symplectic similitudes respecting original W33 incidence and mark set; class-sum rational primary summands for this central operator; no canonical spectral lattice identification'}
if __name__=='__main__':(P/'toe_20261215_native_marked_symmetry_results.json').write_text(json.dumps(main(),separators=(',',':'))+'\n')
