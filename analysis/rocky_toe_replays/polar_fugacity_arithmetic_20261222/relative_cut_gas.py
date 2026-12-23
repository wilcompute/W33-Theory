"""Integer mixed-defect partition bound from E8 fibre low cuts and contraction counting.
Uses preceding analytic lambda >= .15 (not a numerical comparison)."""
from pathlib import Path
from collections import Counter
import numpy as np, math, json
import mpmath as mp
ns={'__file__':__file__}
exec(Path(__file__).with_name('augmented_hodge.py').read_text().split('# Sparse numerical')[0],ns)
N=ns['nv']; assert N==27360
B=ns['B1']; es=ns['edges']; flags=ns['flag'];tri=ns['tri']
deg=np.asarray(abs(B).sum(axis=1)).ravel().astype(int)
assert Counter(deg)=={4:23625,14:2025,18:1575,140:135}
low=set(np.flatnonzero(deg==4)); sub=[(a,b) for a,b in es if a in low and b in low]
assert len(sub)==28350 and all(a<tri<=b for a,b in sub)
nbr={t:[] for t in range(tri,N)}
for a,b in sub:nbr[b].append(a)
pairs=Counter(tuple(sorted((a,b))) for v in nbr.values() for i,a in enumerate(v) for b in v[:i])
assert len(pairs)==28350 and max(pairs.values())==1
assert all(len(v)==3 for v in nbr.values())
# Cut <=8 implies smaller side <=53 by analytic Cheeger-from-Rayleigh.
lam=mp.mpf(3)/20
assert lam*54*(1-mp.mpf(54)/N)>8
# Point excluded since deg 140 > 53+7. Frame-cell joint cut contributes >=10 point edges;
# frame alone contributes >=14 from point and paths ending at cells;
# cell alone contributes >=12 from point and paths ending at frames.
# Thus both are excluded and only induced (2,3)-biregular graph matters.
def bound_for_cut(k):
 vals=[]
 for f in range(k+1):
  t=k-f
  e=min(2*f,3*t,f*t)
  if f>=2 and t>=2: e=min(e,f*t-1) # no K2,2; sufficient at k<=5
  vals.append(4*k-2*e)
 return min(vals)
assert all(bound_for_cut(k)>8 for k in range(5,54))
# k=4 cut8 would be K2,2; check degree bound excludes.
assert bound_for_cut(4)>8
M=len(low); E=len(sub)
npair=math.comb(M,2)-E; paths=14175*math.comb(2,2)+9450*math.comb(3,2)
C4=2*M; C6=2*E; C8=2*(npair+paths); Z8=C8+2*npair
mp.mp.dps=65
# oriented cut sum <= exact 4,6,8 counts + contraction survival bound for >=10
# (and trivial count after k>N); simple tail bound via binomial exponential series.
def cut_bound(eta):
 x=mp.exp(-eta); z=2*N*x
 return C4*x*x+C6*x**3+C8*x**4+mp.exp(z)*z**5/mp.factorial(5)+mp.exp(mp.log(2)*N-(N+1)*eta)/(1-x)
rows=[]
for eta in [10,12,15,18,20,25,30,40]:
 x=mp.exp(-eta); z=2*N*x
 tail=mp.exp(z)*z**5/mp.factorial(5)
 huge=mp.exp(mp.log(2)*N-(N+1)*eta)/(1-x)
 A=C4*x*x+C6*x**3+C8*x**4+tail+huge
 if A>=1:
  rows.append({'eta':eta,'cut_sum_upper':float(A),'nontrivial':False});continue
 b=-mp.log1p(-A)
 # prior tree bound in exact same gauge quotient
 old=(N-1)*mp.log1p(2*mp.exp(-eta/2)/(1-mp.exp(-3*eta/2)))
 rows.append({'eta':eta,'nontrivial':True,'cut_sum_upper':float(A),'log_Z_per_face_upper':float(b),'gradient_squared_density_upper':float(-4*mp.log1p(-cut_bound(eta-mp.mpf('.5')))) if cut_bound(eta-mp.mpf('.5'))<1 else None,'previous_tree_bound':float(old),'improvement_factor':float(old/b),'prob_any_mixed_defect_L16_upper':float(-mp.expm1(-6*16**4*b))})
# exact expansion checked on small graph: quotient fix root, compare energy census
import itertools
def census(n,edges,limit=3):
 c=Counter()
 for v in itertools.product(range(-limit,limit+1),repeat=n-1):
  a=(0,)+v
  e=sum((a[i]-a[j])**2 for i,j in edges)
  if e<=8:c[e]+=1
 return dict(sorted(c.items()))
tiny=census(4,list(itertools.combinations(range(4),2)))
print(json.dumps({'N':N,'degree_census':dict(Counter(deg.tolist())),'low_edges':E,'no_C4':True,'cut_counts_oriented':{4:C4,6:C6,8:C8},'integer_gradient_energy_coefficients':{0:1,4:C4,6:C6,8:Z8},'bounds':rows,'tiny_K4_integer_census_through_8':tiny},indent=2))
