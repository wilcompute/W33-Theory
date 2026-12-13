"""Exceptional scalar interactions, exact polynomial filtration and tree-level mode elimination."""
from pathlib import Path
import json,sympy as s
from fractions import Fraction
data=Path(__file__).resolve().parents[1]/'data'
j=json.loads((data/'toe_20261213_pair_channels_holonomy_code.json').read_text())
P=s.Matrix(j['association_scheme_eigenmatrix']);m=j['primitive_multiplicities'];N=1920
vals=[s.Rational(x,84) for x in j['shell_order']];d=112
# Gram of kth tensor powers of normalized cubic frame.
rows=[]
for k in range(7):
 e=P*s.Matrix([v**k for v in vals])
 rank=sum(mm for x,mm in zip(e,m) if x)
 assert all(x>=0 for x in e)
 rows.append(dict(degree=k,rank=rank,sector_eigenvalues=list(map(str,e))))
assert [r['rank'] for r in rows[:5]]==[1,112,785,960,960]
# Symmetric polynomial filtration has constants inside degree2, linear inside degree3,
# and all even modes in degree4. New dimensions sum to 1920.
hilbert=[1,112,784,848,175];assert sum(hilbert)==N
# Tight-frame reconstruction and coordinate ring: P_low = Gram_1/(N/d).
# A single normalized frame-direction phi(v)=<u_v,u_base>.
# Exact projection norm of phi^3 onto each shell primitive E_i:
# phi^3 = Gram_3 e_base, E_i(v0,v0)=m_i/N.
e3=list(map(s.Rational,rows[3]['sector_eigenvalues']))
norms=[s.Rational(mm,N)*e**2 for mm,e in zip(m,e3)]
assert sum(norms)==sum(n*v**6 for n,v in zip(j['shell_counts'],vals))
# For h uniform on S^111, E[(u_v.h)^3 (u_w.h)^3]=(9t+6t^3)/(d(d+2)(d+4)).
e1=list(map(s.Rational,rows[1]['sector_eigenvalues']))
avg=[mm*(9*a+6*b)/s.Integer(d*(d+2)*(d+4)) for mm,a,b in zip(m,e1,e3)]
assert sum(avg)==s.Rational(15*N,d*(d+2)*(d+4))
# Tune odd scalar mass so cubic sector L=60 is soft, other odd gaps24,30.
# For V=1/2 high^T Lh high + lambda/4 sum(phi+high)^4,
# stationary high=-lambda Lh^-1 P_high phi^3 + O(lambda²).
# V_eff=lambda/4 sum(phi^4)-lambda²/2 sum(||E_i phi^3||²/gap_i)+O(lambda³).
low=next(i for i in range(7) if m[i]==112)
high=[(i,24-int(P[i,1])) for i in range(7) if P[i,6]==-1 and i!=low]
assert sorted(g for i,g in high)==[24,30]
sample4=sum(n*v**4 for n,v in zip(j['shell_counts'],vals))
average4=s.Rational(3*N,d*(d+2))
sample6=sum(norms[i]/g for i,g in high)/2;average6=sum(avg[i]/g for i,g in high)/2
# For normalized phi in H3, a graph on the internal orbit alone has no
# infrared continuum: finite gap and bounded diameter. Cartesian powers
# of identical cells have unnormalized gap fixed 60 (degree grows 84*k).
# An external 1D Euclidean time transfer action remains reflection positive
# for any positive quadratic graph mass and bounded local potential.
out=dict(tensor_power_grams=rows,coordinate_ring_Hilbert_increments=hilbert,
 scalar_soft_sector_dim=112,high_odd_gaps=[g for i,g in high],
 frame_direction_cubic_projection_norms_squared=list(map(str,norms)),
 Haar_average_cubic_projection_norms_squared=list(map(str,avg)),
 frame_direction_quartic_coefficient=str(sample4/4),Haar_average_quartic_coefficient=str(average4/4),
 frame_direction_induced_sextic_coefficient_negative=str(-sample6),Haar_average_induced_sextic_coefficient_negative=str(-average6),
 high_odd_leakage_fraction_frame=str(sum(norms[i] for i,g in high)/sum(norms)),
 high_odd_leakage_fraction_Haar=str(sum(avg[i] for i,g in high)/sum(avg)),
 scope='finite internal graph, pointwise interaction and perturbative tree-level elimination for supplied odd scalar action; no relativistic continuum or physical scattering derived. Sextic negative term is local expansion, not globally unstable exact potential.')
print(json.dumps(out,indent=2))
(data/'toe_20261213_scalar_interaction_filtration.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
