"""Momentum-resolved native determinant response and uniform UV shear bound."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_native_shear_determinant.py').read_text(encoding='utf-8').split('# Use sparse trace square')[0])
from scipy.linalg import solve_triangular
from scipy.sparse import diags
from scipy.sparse.linalg import cg
# Bounds for arbitrary Bloch twist: ||L0||<=168, tr L1²/n=343/3.
# |tr[(G-I/m²)L2]|/n <= 168/[m²(m²+168)] ||L2||_F/sqrt(n).
# ||L2||_F² independent of Bloch twist (simple graph).
L20=lap(w2,np.zeros(9));L10=lap(w1,np.zeros(9))
norm2=float(np.sqrt(L20.multiply(L20.conj()).sum().real/n))
norm1sq=float(L10.multiply(L10.conj()).sum().real/n)
assert abs(norm1sq-343/3)<1e-10 and abs(norm2**2-133)<1e-10
assert np.max(abs(vertex_mom(w2)[0]-10.5))<1e-10
# Exact norm from orthogonal trace/tracefree stress Gram:
# 110.25 + 2*(42/64+(49/18)^2*(27/7)*(3/8)) = 133.
from fractions import Fraction as F
assert F(441,4)+2*(F(42,64)+F(49,18)**2*F(27,7)*F(3,8))==133
assert F(21,4)-F(168*12,2*(336+168))-F(343,3*4*336)>0
# Exact mass-uniform positive lower bound for all k for sufficiently large mass.
bounds=[]
for m2 in [336.,1344.,2688.,5376.]:
 lower=10.5/(2*m2)-168*norm2/(2*m2*(m2+168))-norm1sq/(4*m2*m2)
 bounds.append(dict(mass_squared=m2,lower_bound=lower))
assert bounds[-1]['lower_bound']>0
# For a stress modulation at q, project the strain into force balance
# and normalize its transverse moment to that of the homogeneous shear.
def dd(k):
 phase=np.exp(1j*a@k);rr=np.repeat(np.arange(E),2);cc=np.column_stack([v,w]).ravel()
 return csr_matrix((np.column_stack([-np.ones(E),phase]).ravel(),(rr,cc)),shape=(E,n))
def stress(q):
 if q==0:return w1.astype(complex),0.
 B=rig(q*h);Bt=B.conj().T;source=src(F0)*np.exp(.5j*q*(a@h))
 rhs=Bt@source
 u,info=cg(Bt@B,rhs,rtol=2e-11,atol=1e-12,maxiter=400);assert info==0
 t=source-B@u;res=float(np.linalg.norm(Bt@t));assert res<1e-6
 t*=21*n/(np.vdot(source,t).real) # F0:F0=2, want 2B^† t/n=42
 assert abs(2*np.vdot(source,t)/n-42)<1e-9
 return t,res
# Finite two-Bloch-sector model: off-diagonal coupling C=d_+† diag(t_q) d_-.
# Negative loop coefficient per vertex for +/-q/2 around fixed k is
# -1/4 || G_+^(1/2) C G_-^(1/2)||_F²/n after averaging the two-mode block,
# compare same-amplitude diagonal coupling at each momentum.
# This is a sample of the full vacuum polarization bubble, NOT a full BZ integral.
rows=[]
m2=84.
for q in [.04,.08,.16,.32]:
 wt,res=stress(q);kp=.13*f+.11*g+q*h/2;km=.13*f+.11*g-q*h/2
 plus=dd(kp);minus=dd(km)
 def chol(D):
  H=(D.conj().T@D).toarray();H.flat[::n+1]+=m2
  return cholesky(H,lower=True,check_finite=False)
 cp,cm=chol(plus),chol(minus)
 def bubble(Dp,Dm,t,cp,cm):
  C=(Dp.conj().T@diags(t)@Dm).toarray()
  W=solve_triangular(cp,C,lower=True,check_finite=False)
  W=solve_triangular(cm,W.conj().T,lower=True,check_finite=False)
  return float(np.vdot(W,W).real/n)
 cross=bubble(plus,minus,wt,cp,cm)
 diagp=bubble(plus,plus,w1,cp,cp);diagm=bubble(minus,minus,w1,cm,cm)
 shift=(diagp+diagm)/2-cross
 row=dict(q=q,bubble_cross=cross,bubble_uniform_average=(diagp+diagm)/2,
 flat_subtracted_bubble_action_coefficient=shift/4,coefficient_over_q_squared=shift/(4*q*q),
 normalized_stress_norm_per_vertex=float(np.vdot(wt,wt).real/n),balance_residual=res)
 rows.append(row);print(row,flush=True)
assert abs(rows[0]['coefficient_over_q_squared']-rows[1]['coefficient_over_q_squared'])<.001
out=dict(L1_Frobenius_squared_per_vertex=norm1sq,L2_Frobenius_per_sqrt_vertex=norm2,
 minimum_second_order_edge_weight=float(min(w2)),all_twist_lower_bounds=bounds,
 bubble_rows=rows,
 scope='Uniform positive lower bound for sufficiently high mass squared for all Bloch twists (not just sampled). Nonzero-q two-mode determinant bubble samples, flat-subtracted; local seagull/measure terms and full BZ integration not included. Cannot identify coefficient with Einstein-Hilbert term or nonlinear Ward identity.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_native_metric_bubble.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
