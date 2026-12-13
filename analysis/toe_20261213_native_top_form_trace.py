"""Native tetrahedral top-form trace and Chern-Weil obstruction."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_shifted_Cartan_Wilson.py').read_text().split('# Independent curvature')[0])
# 4 directions sum zero, so top-form products close on the starting site.
assert np.sum(dirs,axis=0).tolist()==[0,0,0]
def integral(a):
 x=a.get(15,0)
 return float(np.trace(x,axis1=-2,axis2=-1).sum()) if isinstance(x,np.ndarray) else 0.
# Graded cyclicity of the integrated top form follows by shift relabeling.
cyc=0.
for k in range(5):
 a={m:mat() for m in range(16) if m.bit_count()==k}
 b={m:mat() for m in range(16) if m.bit_count()==4-k}
 cyc=max(cyc,abs(integral(mul(a,b))-(-1)**(k*(4-k))*integral(mul(b,a))))
assert cyc<1e-10
# Periodic global connection: Tr F² is exact under integral.
FF=mul(F,F);CS=add(mul(A,d(A)),mul(mul(A,A),A),2/3)
top=integral(FF);cs=integral(d(CS))
assert abs(top)<1e-10 and abs(cs)<1e-10
# Local top form nontrivial, gauge covariant at same base site due to closure.
cov=norm(add(mul(Fg,Fg),{15:g@FF[15]@gi},-1))
assert cov<1e-10
# A nonconstant covariant compensator yields a gauge-invariant insertion.
# It must transform under conjugation; this is not a derivation of GR.
M=mat();Mg=g@M@gi
S=integral(mul({0:M},FF));Sg=integral(mul({0:Mg},mul(Fg,Fg)))
assert abs(S-Sg)<1e-10
out=dict(top_form_closure=True,graded_trace_cyclicity_residual=cyc,local_FF_norm=norm(FF),integrated_FF=top,integrated_d_CS=cs,local_top_form_gauge_covariance_residual=cov,compensator_action=S,compensator_gauge_residual=abs(S-Sg),scope='Native 4-direction spatial BCC shifted calculus, periodic global connection. Integrated trace F² vanishes by graded cyclicity and Stokes (Chern-Weil), local top form nonzero; covariant compensator insertion gives exact gauge-invariant nontrivial action. Four redundant spatial directions span only 3 continuum dimensions, so not a four-dimensional gravitational action or diffeomorphism closure.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_native_top_form_trace.json').write_text(json.dumps(out,indent=2))
