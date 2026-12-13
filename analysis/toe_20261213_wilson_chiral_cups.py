"""Wilson-line character resolved cubic products in the new tetraquadric branch."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_equivariant_yukawa.py').read_text(encoding='utf-8').split('\norders=[{},A1]')[0])
from itertools import combinations,product
assert P0 is None
B=[(-2,-2,1,1),(-1,2,-1,0),(3,0,-1,0),(0,0,1,-1)]
chars=list(product([1,-1],repeat=2))
def charproject(A,K,c):
 return add((Fraction(1,4),A),(Fraction(c[0],4),group(A,K,True)),
 (Fraction(c[1],4),group(A,K,False)),(Fraction(c[0]*c[1],4),group(group(A,K,True),K,False)))
def ischar(A,K,c):
 return group(A,K,True)==add((c[0],A)) and group(A,K,False)==add((c[1],A))
def basis(K,c):
 out=[]
 for shift in (0,2):
  L=tuple(k-shift for k in K)
  if -1 in L or sum(k<=-2 for k in L)!=1+int(shift==2):continue
  shape=tuple(abs(k+1) for k in L if k!=0)
  seen=[]
  for ij in np.ndindex(shape):
   a=np.zeros(shape,int);a[ij]=1;e=charproject(coh(L,a),L,c)
   if not e:continue
   # Orbit monomials are disjoint up to scalar.
   if any(set(e)==set(x) for x in seen):continue
   seen.append(e)
   if shift==0:v=(e,{})
   else:
    assert not proj(delta(e),K)
    v=(add((-1,hom(delta(e),K))),e)
   # Project actual cocycle to exact eigenspace (homotopy may not commute).
   v=(charproject(v[0],K,c),charproject(v[1],L,c))
   assert zero(D(v)) and ischar(v[0],K,c) and ischar(v[1],L,c)
   out.append(v)
 return out
def mk(i):return tuple(-x for x in B[i])
def hk(i,j):return tuple(x+y for x,y in zip(B[i],B[j]))
m={(i,c):basis(mk(i),c) for i in range(4) for c in chars}
assert all(len(m[i,c])==int(i<3) for i in range(4) for c in chars)
h={(i,j,c):basis(hk(i,j),c) for i,j in combinations(range(4),2) for c in chars}
def cup(a,b,z):
 o=M(M(a,b),z);assert zero(D(o))
 return sum(v for c in P(o,(0,0,0,0)) for v in c.values())
# Wilson line W_X=diag(1,1,1,-1,-1) in SU5, W_Z=central -1 of Spin10.
# 16 matter Q,L char(-,-), u,d,e char(+,-); 10 doublet(-,+), triplet(+,+).
Q=(-1,-1);U=(1,-1);Hc=(-1,1)
Y={};mats=[]
for i,j in combinations(range(3),2):
 vals=[]
 for idx,z in enumerate(h[i,j,Hc]):
  a=cup(m[i,Q][0],m[j,U][0],z)
  b=-cup(m[j,Q][0],m[i,U][0],z) # wedge ordering
  vals.append([str(a),str(b)])
  if a or b:
   M0=sp.zeros(3);M0[i,j]=a;M0[j,i]=b;mats.append((i,j,idx,M0))
 Y[str((i,j))]=vals
print('Wilson pair coefficients',Y,flush=True)
print('Higgs dims', {str(k):len(v) for k,v in h.items()},flush=True)
# Determinant polynomial on all doublet directions.
x=sp.symbols('h:'+str(len(mats)))
MM=sum((z*M0 for z,(_,_,_,M0) in zip(x,mats)),sp.zeros(3));det=sp.factor(MM.det())
# Is any individual direction a rank-one Yukawa (one directed entry)?
ranks=[int(M0.rank()) for i,j,idx,M0 in mats]
# A rank1 direction plus perturbations can yield hierarchical masses. Search simple powers.
hierarchy=[]
if det!=0:
 for ex in product(range(5),repeat=len(mats)):
  if min(ex)!=0:continue
  co=np.array([.2**e for e in ex])
  mat=np.array(sum((float(z)*M0 for z,(_,_,_,M0) in zip(co,mats)),sp.zeros(3)),float)
  ss=np.linalg.svd(mat,compute_uv=False)
  if ss[-1]==0:continue
  score=(np.log10(ss[1]/ss[0]*290))**2+(np.log10(ss[2]/ss[1]*600))**2
  hierarchy.append((float(score),ex,ss.tolist()))
 hierarchy.sort()
out=dict(matter_character_dimensions={str(k):len(v) for k,v in m.items()},
 Higgs_character_dimensions={str(k):len(v) for k,v in h.items()},wilson_doublet_coefficients=Y,
 matrix=[[str(MM[i,j]) for j in range(3)] for i in range(3)],determinant=str(det),individual_direction_ranks=ranks,
 simple_higgs_hierarchy_scan_best=hierarchy[:5],
 scope='exact character-resolved Cech-Koszul cups for supplied commuting Spin10 Wilson elements; nontrivial characters differ from invariant calculation. No verified Higgs vacuum, kinetic metrics, realistic quark/lepton fit, hidden sector or supersymmetric triality embedding.')
print(json.dumps(out,indent=2,default=int))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_wilson_chiral_cups.json').write_text(json.dumps(out,indent=2,default=int),encoding='utf-8')
