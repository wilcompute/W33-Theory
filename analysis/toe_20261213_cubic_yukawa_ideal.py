"""Exact leading Yukawa cubic and degree-three Maurer-Cartan ideal membership.
Only one nonambient insertion can contribute at order 3, so shifted coefficients
are independent of F: every use of delta consumes theta and cannot be restored.
"""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_full_yukawa_tangent.py').read_text(encoding='utf-8').split('\ndirections=[]')[0])
assert P0 is None
Fpoly={}
def rawprim(o,K):return {q:plus((-1,H(v,K(q)))) for q,v in o.items() if not zero(v)}
def make(arrows):
 return [{(i,j):v} for i,j in arrows for v in basisK(line(i,j))]
aa=make([(0,1),(0,2)]);ff=make([(1,3),(2,3)]);rr=make([(3,0)])
assert list(map(len,[aa,ff,rr]))==[4,6,9]
def pmat(o):
 return {(ij,s,k):x for ij,v in o.items() for s,c in enumerate(P(v,line(*ij))) for k,x in c.items()}
def mixed(a,b):
 return addmat((1,productmat(a,b)),(1,productmat(b,a)))
# Build necessary quadratic ideal generators with multidegrees af, ar, fr.
q_pairs=[(aa,ff,0,1),(aa,rr,0,2),(ff,rr,1,2)]
coords=list(it.product(range(4),range(6),range(9)));idx={x:i for i,x in enumerate(coords)}
ideals=[];qstats=[]
for U,V,i,j in q_pairs:
 m={ (u,v):pmat(mixed(a,b)) for u,a in enumerate(U) for v,b in enumerate(V)}
 keys=sorted(set().union(*(z.keys() for z in m.values())));k=3-i-j
 mat=sp.Matrix([[m[u,v].get(q,0) for u,v in it.product(range(len(U)),range(len(V)))] for q in keys])
 qstats.append(dict(multidegree=[i,j],projected_components=len(keys),rank=mat.rank()))
 for q in keys:
  for t in range([4,6,9][k]):
   ideals.append([m[x[i],x[j]].get(q,0) if x[k]==t else 0 for x in coords])
I=sp.Matrix(ideals);basis=I.T.columnspace();Ib=sp.Matrix.hstack(*basis)
print('quadratic ideal cubic rank',len(basis),'dimensions',qstats,flush=True)
def third(A):
 A2=rawprim(productmat(A,A),lambda q:line(*q))
 A3=rawprim(mixed(A,A2),lambda q:line(*q))
 mods=[([dual(a) for a in [A,A2,A3]],s,dK) for s in starts]+[([liftw(a) for a in [A,A2,A3]],h0,deg2)]
 jets=[]
 for Ws,s,K in mods:
  jj=[s]
  for n in range(1,4):
   o=addmat(*[(1,ob(Ws[k-1],jj[n-k],K)) for k in range(1,n+1)])
   jj.append(rawprim(o,K))
  jets.append(jj)
 ans=[]
 for i,j in [(0,0),(0,1),(1,1)]:
  o=({}, {})
  for a in range(4):
   for b in range(4-a):
    o=plus((1,o),(1,cup(jets[i][a],jets[j][b],jets[3][3-a-b])))
  pp=P(o,(0,0,0,0));ans.append(sum(pp[1].values()))
 return ans
Y=[]
for u,v,w in coords:
 # Other monomials are forbidden by bundle charges or theta degree.
 Y.append(third(addmat((1,aa[u]),(1,ff[v]),(1,rr[w]))))
 if len(Y)%54==0:print('computed',len(Y),flush=True)
YY=sp.Matrix(Y).T;members=[]
for j in range(3):
 v=YY[j,:].T
 try:
  c,_=Ib.gauss_jordan_solve(v);assert Ib*c==v;members.append(True)
 except ValueError:members.append(False)
out=dict(coordinates=len(coords),quadratic_ranks=qstats,degree3_ideal_rank=len(basis),quotient_dimension=len(coords)-len(basis),
 Yukawa_nonzero_coefficients=[sum(v!=0 for v in YY.row(i)) for i in range(3)],Yukawa_rank=YY.rank(),
 belongs_to_necessary_quadratic_ideal=members,coefficients=[[str(x) for x in YY.row(i)] for i in range(3)],
 scope='exact leading shifted order3 coefficient in path-homogeneous gauge, independent of hypersurface F for one shifted insertion. Membership proves vanishing on quadratic MC locus (higher closed corrections cannot contribute below charge-required order); nonmembership alone is not integrability or nonzero physical masses.')
print({k:v for k,v in out.items() if k!='coefficients'},flush=True)
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_cubic_yukawa_ideal.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
