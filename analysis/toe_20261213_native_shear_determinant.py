"""Native 1920-state lattice determinant, fixed-volume shear and ultraviolet obstruction."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_balanced_metric_stress.py').read_text(encoding='utf-8').split('# Homogeneous stress susceptibility')[0])
from scipy.linalg import cholesky,cho_solve
from scipy.sparse import diags
from fractions import Fraction as Fr
import json
# Fixed-volume 3D Q=exp(sF0), embedded as identity on other five directions.
# Positive homogeneous stress map for arbitrary F, exact response normalized to covariance21.
def lift(F):
 tr=np.trace(F);Ft=F-tr/8*P
 z=src(Ft);u=A@z
 assert np.linalg.norm(A@(R0@u)-42*u)<1e-6
 return (49/18)*(z-(R0@u).real/42)+tr/8
w1=lift(F0);F2=F0@F0/2;w2=lift(F2)
assert np.max(abs(vertex_mom(w1)[1].mean(0)-21*F0))<1e-10
assert np.max(abs(vertex_mom(w2)[1].mean(0)-21*F2))<1e-10
assert np.max(abs(vertex_mom(w1)[0]))<1e-10
# exact trace coefficient per vertex, independent of twist.
assert abs(sum(w2)*2/n-10.5)<1e-10
# For full exp, not truncated, lift exact Q(s)-I.
def lap(wt,k):
 ph=np.exp(1j*(a@k))
 W=csr_matrix((np.r_[-wt*ph,-wt*ph.conj()],(np.r_[v,w],np.r_[w,v])),shape=(n,n))
 return W+diags(vertex_mom(wt)[0])
# Use sparse trace square and trace log curvature on full native graph.
# 1/2 log det(L+m²) coefficient = 1/2 tr G L2 - 1/4 tr(G L1 G L1).
# Exact finite graph spectral determinant via dense Cholesky, no continuum heat approximation.
rows=[]
for k in [np.zeros(9),.21*f+.13*g+.09*h]:
 L=lap(np.ones(E),k);L1=lap(w1,k);L2=lap(w2,k)
 tr1=float(L1.diagonal().sum().real/n);tr2=float(L2.diagonal().sum().real/n)
 sq=float((2*L.multiply(L2.T).sum()+L1.multiply(L1.T).sum()).real/n)
 for m2 in [1.,16.,84.,336.,1344.]:
  H=L.toarray();H.flat[::n+1]+=m2
  if not k.any():H=H.real
  C=cholesky(H,lower=True,check_finite=False)
  B=L1.toarray();D=L2.toarray()
  if not k.any():B=B.real;D=D.real
  U=cho_solve((C,True),B,check_finite=False)
  V=cho_solve((C,True),D,check_finite=False)
  a2=float((.5*np.trace(V)-.25*np.einsum('ij,ji->',U,U)).real/n)
  leading=tr2/(2*m2)-sq/(4*m2*m2)
  row=dict(twist=k.tolist(),mass_squared=m2,action_coefficient=a2,high_mass_two_term=leading,trace_L2=tr2,trace_L_squared_order2=sq)
  if m2 in [16.,336.]:
   def direct(s):
    F=(np.exp(s)-1)*np.outer(f,f)+(np.exp(-s)-1)*np.outer(g,g)
    ww=1+lift(F);assert min(ww)>0
    HH=lap(ww,k).toarray();HH.flat[::n+1]+=m2
    if not k.any():HH=HH.real
    return float(np.log(cholesky(HH,lower=True,check_finite=False).diagonal().real).sum()/n)
   s=.002;est=(direct(s)+direct(-s)-2*direct(0))/(2*s*s)
   assert abs(est-a2)<1e-6
   row['direct_coefficient']=est
  rows.append(row);print(row,flush=True)
assert all(row['action_coefficient']>0 for row in rows)
# If Hodge Dirac partners the same scalar spectrum, equal multiplicities
# cancel ALL geometry-dependent nonzero determinants, including curvature.
out=dict(trace_L_order2_per_vertex='21/2',trace_L_order1_per_vertex=0,
 trace_L_squared_order2_per_vertex=rows[0]['trace_L_squared_order2'],
 determinant_rows=rows,
 flat_volume_preserving_shear_potential=True,
 scope='Actual scalar determinant on native finite periodic crystal, two Bloch twists, fixed vertex measure, homogeneous volume-preserving metric path (curvature zero); not full 8D Brillouin integral. High-mass leading coefficient positive at every twist. Hodge-paired opposite-statistics determinants cancel nonzero sector exactly, including any curvature term; edge zero modes need regulator. No claim that all regulators or matter sectors induce shear mass.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_native_shear_determinant.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
