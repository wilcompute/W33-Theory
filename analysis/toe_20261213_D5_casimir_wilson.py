"""D5 compactification Casimir energetics, gluing Wilson classes and flat chirality obstruction."""
import numpy as np,itertools as it,json,math
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
# D5 integer lattice even coordinate sum, standard Euclidean metric.
# Its dual is Z5 union (Z+1/2)^5. Spin structures b in D5*/2D5*.
bits=list(it.product([0,1],repeat=5));reps=[b for b in bits if b[0]==0]
chars=[np.array(b,float) for b in reps]+[np.array(b,float)+.5 for b in reps]
assert len(chars)==32
# Classes integer weights min(k,5-k) =0,1,2; half-integral single Weyl orbit.
def cls(b):
 if b[0]%1:return 'half'
 k=int(b.sum());return str(min(k,5-k))
assert Counter(map(cls,chars))=={'0':1,'1':5,'2':10,'half':16}
root=[]
for i,j in it.combinations(range(5),2):
 for a,b in it.product([-1,1],repeat=2):
  v=np.zeros(5,int);v[i]=a;v[j]=b;root.append(v)
root=np.array(root)
neg={cls(b):int(np.sum(np.rint(root@b).astype(int)%2)) for b in chars}
assert neg=={'0':0,'1':16,'2':24,'half':20}
# Certified truncated sum S=sum |v|^-9, weighted by 1-(-1)^(b.v).
# Tail bound using disjoint integer cubes (ignores parity, conservative).
radius=12;delta=np.sqrt(5)/2
zz=np.arange(-radius,radius+1,dtype=np.int64)
z3=np.array(list(it.product(zz,repeat=3)));norm3=np.sum(z3*z3,axis=1)
S=0.;values={k:0. for k in neg}
bb={k:next(b for b in chars if cls(b)==k) for k in neg}
count=0
for i,j in it.product(zz,repeat=2):
 norm=norm3+i*i+j*j
 take=(norm>0)&(norm<=radius*radius)&((z3.sum(1)+i+j)%2==0)
 v=z3[take];nn=norm[take];w=nn.astype(float)**(-4.5)
 S+=w.sum();count+=len(nn)
 for k,b in bb.items():
  phase=np.rint(i*b[0]+j*b[1]+v@b[2:]).astype(np.int64)%2
  values[k]+=2*np.dot(w,phase)
S4=8*np.pi**2/3
tail=(1+delta/radius)**9*S4/(4*(radius-delta)**4)
coef=105/(16*np.pi**4) # E/V3=-coef*S/(3L)^4
rows=[]
for k,v in values.items():
 rows.append(dict(character_class=k,multiplicity=int(Counter(map(cls,chars))[k]),negative_roots=neg[k],
  twist_sum=float(v),tail_upper_bound=float(0 if k=='0' else 2*tail),
  negative_energy_coefficient_interval=[float(coef*v),float(coef*(v+(0 if k=='0' else 2*tail))) ]))
# Root gluing centralizer: A3 fundamental weight, order four.
R=[]
for i,j in it.permutations(range(9),2):
 v=np.zeros(9,int);v[i]=3;v[j]=-3;R.append(v)
for s in it.combinations(range(9),3):
 v=-np.ones(9,int);v[list(s)]=2;R.extend([v,-v])
R=np.array(R)
a=np.array([3,-1,-1,-1]+[0]*5)
q=R@a
assert np.all(q%3==0)
glue=(q//3)%4;hist=Counter(map(int,glue))
assert hist=={0:52,1:64,2:60,3:64}
central=[dict(power=k,roots=int(np.sum(k*glue%4==0)),Lie_dimension=8+int(np.sum(k*glue%4==0))) for k in range(4)]
assert [r['Lie_dimension'] for r in central]==[248,60,120,60]
# Torus spinor zero modes: flat D5 Dirac internal dim4, each gives full 4D Dirac.
# Periodic one-dimensional domain-wall mass m(z) = A cos z + b:
# periodic zero solutions exp(+-integral m) exist iff mean b=0, both then exist.
z=np.linspace(0,2*np.pi,1001);amp=2.
wallp=np.exp(amp*np.sin(z));wallm=1/wallp
assert abs(wallp[0]-wallp[-1])<1e-12 and abs(wallm[0]-wallm[-1])<1e-12
out=dict(D5_lattice_points_enumerated=count,casimir_scalar_sum_interval=[float(S),float(S+tail)],
 periodic_scalar_energy='-105/(16 pi^4) S/(3L)^4',
 matched_boson_periodic_fermion_twisted_rows=rows,
 compactification_result='massless free matched periodic species cancel; nontrivial fermion twists yield strictly negative -A/L^4, monotone and no stationary radius. Positive quantized two-form flux contributes +B L in five compact dimensions, also monotone for this sign. No rank or radius selection.',
 E8_root_Z4_characters={str(k):v for k,v in hist.items()},E8_Wilson_centralizer_dimensions=central,
 geometric_torus_continuous_gauge_group='U(1)^5, not Spin(10)',
 flat_9D_Dirac_periodic_4D_Dirac_count_per_internal_gauge_component=4,
 flat_4D_chiral_index=0,periodic_wall_zero_modes=[1,1],
 scope='Continuum flat D5 torus free massless Casimir, excluding zero winding; no native lattice UV compactification energy. E8 centralizer presumes E8 gauge algebra; flat translations/Wilson lines alone cannot produce nonabelian gauge algebra or net chirality. Domain-wall comparator is periodic and vectorlike.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_D5_casimir_wilson.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
