"""Exact Dwork character geometry, canonical-form dimensions and missing null cone."""
import itertools as it
from collections import Counter
from pathlib import Path
import json
P=Path(__file__).resolve().parent
q=5
def normalize(a):return tuple((x-a[0])%q for x in a)
V={normalize(a)for a in it.product(range(q),repeat=5)if sum(a)%q==0}
assert len(V)==125
def dot(a,b):return sum(x*y for x,y in zip(a,b))%q
zero=(0,)*5
def Q(a):return dot(a,a)
N={a for a in V if Q(a)==0}
assert N=={zero}|{normalize(a)for a in it.permutations(range(q))}
monomials=[a for a in it.product(range(6),repeat=5)if sum(a)==5]
C=Counter(normalize(a)for a in monomials)
# For smooth quintic Jacobian degree-five relations are the 25 independent x_j dF/dx_i.
# Their characters are e_j-e_i, because F is invariant, and no degree-one syzygy exists.
for i,j in it.product(range(5),repeat=2):
 a=[0]*5;a[i]-=1;a[j]+=1;C[normalize(a)]-=1
assert all(x==1 for x in C.values()) and set(C)==(V-N)|{zero}
v=tuple(range(5));orth={a for a in V if dot(a,v)==0}
ray={tuple(t*x%q for x in v)for t in range(q)}
assert len(orth)==25 and orth&N==ray and len(ray)==5
# Projective quadric has six null rays out of 31 points.
def raynorm(v):
 k=next(x for x in v if x);return tuple(x*pow(k,-1,q)%q for x in v)
projective={raynorm(a) for a in V if a!=zero};conic={a for a in projective if Q(a)==0}
assert len(projective)==31 and len(conic)==6
# Every null ray tangent polar contains no second null ray.
assert all({b for b in conic if dot(a,b)==0}=={a} for a in conic)
# all ordered pairings on V; count distinct values and nondegeneracy
assert {a for a in V if all(dot(a,b)==0 for b in V)}=={zero}
# Native deck restriction selects tangent 20 non-null chars, 4 missing nontrivial and 1 trivial.
available=orth&set(C);assert len(available)==21
# Chevalley-Weil / RR: etale cover genus6 degree125 -> genus626, quotient by order5 ->126.
genus_base=6;genus_cover=1+125*(genus_base-1);genus_quotient=1+25*(genus_base-1)
# h0(K tensor nontrivial torsion degree-zero L)=g-1 by RR; h0(K)=g.
cover_dim=6+124*5;quotient_dim=6+24*5
assert (cover_dim,quotient_dim)==(626,126)
out=dict(character_group=len(V),quadratic_values=dict(Counter(Q(a)for a in V)),projective_points=len(projective),isotropic_conic_points=len(conic),native_tangent_annihilator=len(orth),native_null_characters=sorted(ray),
         degree5_moduli=len(C),all_multiplicity_one=True,native_moduli=len(available),
         genus_cover=genus_cover,genus_quotient=genus_quotient,full_obstruction_image_rank=100,quotient_obstruction_image_rank=20,
         quotient_missing_obstruction_dimensions=106,expected_zero_count_cover_per_component=2*genus_cover-2,expected_zero_count_quotient_per_component=2*genus_quotient-2,
         total_quotient_lines=75+2*(2*genus_quotient-2))
(P/'characters.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8');print(out)
