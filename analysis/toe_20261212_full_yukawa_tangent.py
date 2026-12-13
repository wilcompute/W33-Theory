"""Full first-order equivariant deformation and Yukawa differential, exact rational."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_equivariant_yukawa.py').read_text(encoding='utf-8').split('\norders=[{},A1]')[0])
from itertools import combinations_with_replacement
assert P0 is None
pairs=list(it.combinations(range(4),2))
def deg2(q):return tuple(sum(B[i][j] for i in q) for j in range(4))
def dK(i):return tuple(-x for x in B[i])
def liftw(A):
 out={}
 for q in pairs:
  for l,i in enumerate(q):
   for (u,j),v in A.items():
    if u!=i or j==q[1-l]:continue
    w=list(q);w[l]=j;s=1 if w[0]<w[1] else -1;w=tuple(sorted(w))
    accum(out,(q,w),plus((s,v)))
 return out
def dual(A):return {(j,i):plus((-1,v)) for (i,j),v in A.items()}
starts=[{i:list(basisK(dK(i)))[0]} for i in (1,2,3)]
h0={(1,2):list(basisK(deg2((1,2))))[0]}
def ob(A,start,K):
 out={}
 for (u,v),a in A.items():
  if u in start:accum(out,v,M(a,start[u]))
 assert all(invpair(v,K(k)) for k,v in out.items())
 return out
def pvec(o,K):
 return {(str(k),j,z):v for k,A in o.items() for j,c in enumerate(P(A,K(k))) for z,v in c.items()}
def primmod(o,K):return {q:checked_primitive(v,K(q)) for q,v in o.items() if not zero(v)}
def cup(x,y,w):
 o=({}, {})
 for (p,q),v in w.items():
  for i,j,sg in [(p,q,1),(q,p,-1)]:
   if i in x and j in y:o=plus((1,o),(sg,M(M(x[i],y[j]),v)))
 return o
directions=[]
for i,j in it.permutations(range(4),2):
 for k,v in enumerate(basisK(line(i,j))):directions.append((i,j,k,{(i,j):v}))
cols=[]
for i,j,k,A in directions:
 maps=[(ob(dual(A),s,dK),dK) for s in starts]+[(ob(liftw(A),h0,deg2),deg2)]
 cols.append({(l,*key):val for l,(o,K) in enumerate(maps) for key,val in pvec(o,K).items()})
keys=sorted(set().union(*(c.keys() for c in cols)))
MM=sp.Matrix([[c.get(k,0) for c in cols] for k in keys]) if keys else sp.zeros(0,len(cols))
ker=MM.nullspace()
print('directions',len(directions),'class obstruction rank',MM.rank(),'kernel',len(ker),flush=True)
def make(q):
 return addmat(*[(Fraction(int(c.p),int(c.q)),a) for c,(_,_,_,a) in zip(q,directions) if c])
def yuk(A):
 m=[primmod(ob(dual(A),s,dK),dK) for s in starts];h=primmod(ob(liftw(A),h0,deg2),deg2)
 ans=[]
 for i,j in combinations_with_replacement(range(3),2):
  o=plus((1,cup(m[i],starts[j],h0)),(1,cup(starts[i],m[j],h0)),(1,cup(starts[i],starts[j],h)))
  assert zero(D(o)) and invpair(o,(0,0,0,0))
  v=P(o,(0,0,0,0));ans.append(sum(x for c in v for x in c.values()))
 return ans
YY=sp.Matrix([yuk(make(q)) for q in ker]).T
print('first Yukawa rank',YY.rank(),'nonzero columns',[(i,list(YY[:,i])) for i in range(YY.cols) if any(YY[:,i])],flush=True)
# Exhaust all single-arrow deformations in this class-preserving kernel.
# A^2=0 for an isolated arrow; lift matter/Higgs exactly through all relevant powers.
single=[]
for i,q in enumerate(ker):
 A=make(q)
 if len(A)!=1:continue
 assert not any(not zero(v) for v in productmat(A,A).values())
 single.append(dict(index=i,arrow=list(A)[0],first_Y=list(map(str,YY[:,i]))))
# Also search every pair of kernel generators with nilpotent integrable A,
# and compute second-order cup after class lifts where possible.
tested=0;second=[];nonlift=0
for i,j in it.combinations_with_replacement(range(len(ker)),2):
 A=make(ker[i]+ker[j]);o=productmat(A,A)
 if any(not zero(P(v,line(*k))) for k,v in o.items()):continue
 A2={k:checked_primitive(v,line(*k)) for k,v in o.items() if not zero(v)}
 mods=[(dual(A),dual(A2),s,dK) for s in starts]+[(liftw(A),liftw(A2),h0,deg2)]
 jets=[]
 for W,W2,s,K in mods:
  a=primmod(ob(W,s,K),K);o2=addmat((1,ob(W,a,K)),(1,ob(W2,s,K)))
  assert all(zero(D(v)) for v in o2.values())
  if any(not zero(P(v,K(k))) for k,v in o2.items()):break
  jets.append([s,a,primmod(o2,K)])
 if len(jets)!=4:nonlift+=1;continue
 tested+=1;ans=[]
 for u,v in combinations_with_replacement(range(3),2):
  oo=({}, {})
  for a in range(3):
   for b in range(3-a):
    oo=plus((1,oo),(1,cup(jets[u][a],jets[v][b],jets[3][2-a-b])))
  assert zero(D(oo))
  pp=P(oo,(0,0,0,0));ans.append(sum(x for c in pp for x in c.values()))
 if any(ans):second.append(dict(pair=[i,j],coefficients=list(map(str,ans))))
print('second tested',tested,'class lift fails',nonlift,'nonzero',second[:10],flush=True)
data=Path(__file__).resolve().parents[1]/'data'
suffix='_broken' if '--break-sign' in sys.argv else ''
(data/('toe_20261212_full_yukawa_tangent'+suffix+'.json')).write_text(json.dumps(dict(directions=[list(x[:3]) for x in directions],class_obstruction_rank=int(MM.rank()),kernel_dimension=len(ker),kernel=[list(map(str,q)) for q in ker],first_Yukawa_rank=int(YY.rank()),first_Yukawa_matrix=[[str(v) for v in YY.row(i)] for i in range(6)],single_arrow_jets=single,second_order_pairs_tested=tested,second_class_obstructions=nonlift,nonzero_second_order=second,scope='exact rational first derivative on all class-preserving tangent directions; selected second jets, not all formal branches'),indent=2),encoding='utf-8')
