"""Uniform mixed-matter 4D obstruction and one-pair quartic no-go via averaged positivity."""
from fractions import Fraction as F
import itertools as it,json,numpy as np,sympy as sp
from pathlib import Path
# Mix N spinor pairs (56s,56c) and M tensor pairs (8v,35v), same two scalars.
# p=105N*u_s+(35/4)M*u_t, q=16N*v_s+2M*v_t, all ratios to gauge coupling squared.
# If N>=1, all active supports satisfy p<=45+13p/420+3q/5 and q<=45+3p/70.
U=sp.Matrix([[1-sp.Rational(13,420),-sp.Rational(3,5)],[-sp.Rational(3,70),1]])
assert all(v>=0 for v in U.inv())
p,q=U.inv()*sp.Matrix([45,45])
Ymax=sp.Rational(15,7)*p+30*q
assert Ymax<2217
Ymax0=(sp.Rational(23,14)+23)*sp.Rational(69,2)
assert Ymax0<1941
# One tensor pair: gauge is AF, so test both finite-ratio AF rays and nonzero
# two-loop gauge/one-loop Yukawa fixed points.
b0=F(11,2);b1=-1554
A=sp.Matrix([[sp.Rational(195,16),15],[sp.Rational(75,16),11]])
# Exact harmonic projector Q=30 P_H on 8^3 tensor coordinates.
n=8;eye=np.eye(n,dtype=np.int64);Q=np.zeros((n,)*6,dtype=np.int64)
for p0 in it.product(range(n),repeat=3):
 T=np.zeros((n,)*3,np.int64)
 for k in it.permutations(p0):T[k]+=1
 t=np.einsum('iik->k',T);U0=np.einsum('ij,k->ijk',eye,t)+np.einsum('ik,j->ijk',eye,t)+np.einsum('jk,i->ijk',eye,t)
 assert not (U0%2).any();Q[:,:,:,p0[0],p0[1],p0[2]]=5*T-U0//2
P=Q.reshape(512,512);assert np.array_equal(P@P,30*P) and np.trace(P)==30*112
s=[int(np.einsum(e,Q,Q,optimize=True)) for e in ['iabjab,icdjcd->','iabicd,jabjcd->','iabjcd,jabicd->']]
f=F(sum(s),900*112*114);assert f==F(29,190)
# E tr(G_phi^2) = [dim(G)T_R^2+2d C_R(C_R-C_A/4)]/[d(d+2)].
def gauge_src(d,C,T):return 36*F(28*T*T+2*d*C*(C-F(3,2)),d*(d+2))
G8=gauge_src(8,F(7,2),1);GH=gauge_src(112,F(27,2),54)
assert G8==63 and GH==F(6318,19)
rows=[]
for kind in ['fixed','AF_ray']:
 rhs=F(69,2)-(b0 if kind=='AF_ray' else 0)
 for active in [(),(0,),(1,),(0,1)]:
  ratios=[F(0),F(0)]
  if active:
   for i,v in zip(active,A.extract(active,active).inv()*sp.ones(len(active),1)*sp.Rational(rhs.numerator,rhs.denominator)):
    ratios[i]=F(int(v.p),int(v.q))
  u,v=ratios
  r=dict(kind=kind,active=active,Yukawa_ratios=list(map(str,ratios)),positive=all(ratios[i]>0 for i in active))
  if not r['positive']:rows.append(r);continue
  # Haar average restricted quartic beta is >= ((d+8)/3) qbar^2 + L qbar + S.
  # The lower bound follows from convexity of sum-of-squares B and averaging
  # lambda over O(d), and dropping nonnegative cross-scalar contributions.
  # Pure harmonic field tests all physically allowed supports.
  L=4*(2*v-F(81,2))+(2*b0 if kind=='AF_ray' else 0)
  S=GH-48*v*v*f
  disc=L*L-160*S
  assert disc<0
  Y4=F(23,56)*(35*u+112*v)
  r.update(harmonic_linear_coefficient=str(L),harmonic_source_average=str(S),discriminant=str(disc),
   quartic_average_beta_lower_minimum=str(-disc/160),no_real_quartic_solution=True,
   gauge_root=str(-b0/(b1+Y4)) if kind=='fixed' else None)
  rows.append(r)
out=dict(mixed_bound_p=str(p),mixed_bound_q=str(q),mixed_Y4_over_g2_bound=str(Ymax),
 mixed_minimum_abs_b1=2217,pure_tensor_Y4_bound=str(Ymax0),all_nonAF_mixed_supports_excluded=True,
 harmonic_projector_Wick_contractions=s,harmonic_fermion_source_factor=str(f),pure_vector_gauge_source=str(G8),pure_harmonic_gauge_source=str(GH),
 one_tensor_pair=rows,scope='4D two-loop gauge/one-loop Yukawa and quartic, flavor symmetric real couplings. Excludes nonzero gauge UV fixed point in all non-AF mixed families, and fixed points or finite constant-ratio complete-AF rays for one tensor pair. Does not exclude nonperturbative completions, other matter or nonconstant asymptotic scaling.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_mixed_matter_rg_no_go.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
