"""A new unequal-slope tetraquadric split bundle, exact equivariant cubic products."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_equivariant_yukawa.py').read_text(encoding='utf-8').split('\norders=[{},A1]')[0])
from itertools import combinations
assert P0 is None
B=[(-2,-2,1,1),(-1,2,-1,0),(3,0,-1,0),(0,0,1,-1)]
assert all(sum(x)%2==0 for x in B) and all(sum(x)==0 for x in zip(*B))
s=sp.Matrix([1,2,3,3]);assert sp.Matrix(B)*s==sp.zeros(4,1)
b=(5+sp.sqrt(105))/8;a=2*b+sp.Rational(1,2);J=[a,b,1,1]
sl=[sum(J[j]*J[k] for j,k in combinations([l for l in range(4) if l!=i],2)) for i in range(4)]
assert all(sp.simplify(sl[i]-s[i]*sl[0])==0 for i in range(4))
c2=[-2*sum(k[j]*k[l] for k in B for j,l in combinations([m for m in range(4) if m!=i],2)) for i in range(4)]
assert all(0<=x<=24 and x%4==0 for x in c2)
def degree2(q):return tuple(B[q[0]][j]+B[q[1]][j] for j in range(4))
def dK(i):return tuple(-x for x in B[i])
matter=[list(basisK(dK(i))) for i in range(4)]
print('matter dims',list(map(len,matter)),flush=True)
assert list(map(len,matter))==[1,1,1,0]
Y={};witness={}
for i,j in combinations(range(3),2):
 h=list(basisK(degree2((i,j))))
 vals=[]
 for v in h:
  o=M(M(matter[i][0],matter[j][0]),v)
  assert zero(D(o)) and invpair(o,(0,0,0,0))
  pp=P(o,(0,0,0,0));vals.append(sum(x for z in pp for x in z.values()))
 print('pair',i,j,'Higgs dim',len(h),'couplings',vals,flush=True)
 Y[str((i,j))]=[str(x) for x in vals]
 if any(vals):witness[i,j]=next(x for x in vals if x)
out=dict(bundle=B,slopes=list(map(int,s)),kahler=list(map(str,J)),c2=c2,residual=[24-x for x in c2],
 invariant_matter_dimensions=list(map(len,matter)),cubic_couplings=Y,
 scope='split slope-zero bundle on free Z2xZ2 tetraquadric, natural lifts, exact graded-commutative Cech-Koszul calculation, not SM spectrum or Higgs potential')
if len(witness)==3:
 mat=sp.zeros(3)
 for (i,j),x in witness.items():mat[i,j]=mat[j,i]=sp.Rational(x)
 assert mat.det()!=0
 out.update(matrix=[[str(x) for x in mat.row(i)] for i in range(3)],det=str(mat.det()),rank=3)
print(out,flush=True)
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_unequal_slope_yukawa.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
