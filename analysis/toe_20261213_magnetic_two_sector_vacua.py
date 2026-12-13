"""Two magnetic Higgs sectors with actual local cross-quartic and vacuum alignment."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_magnetic_higgs_vacuum.py').read_text().split('# Check analytic gradient independently.')[0])
import json
den=np.sqrt(2*(1+(ii==jj)))
def cross(h,k):
 z=(h[ii]*k[jj]+h[jj]*k[ii])/den;a=G@z
 val=float(np.vdot(z,a).real)
 g=np.zeros(12,complex);d=g.copy()
 np.add.at(g,ii,a*k[jj].conj()/den);np.add.at(g,jj,a*k[ii].conj()/den)
 np.add.at(d,ii,a*h[jj].conj()/den);np.add.at(d,jj,a*h[ii].conj()/den)
 return val,g,d
def unpack(t):
 h=t[:12]+1j*t[12:24];k=t[24:36]+1j*t[36:]
 r=np.linalg.norm(h);s=np.linalg.norm(k);return h/r,k/s,r,s
def f2(t,eta):
 h,k,r,s=unpack(t);a,g=quartic(h);b,d=quartic(k);c,gc,dc=cross(h,k)
 g+=2*eta*gc;d+=2*eta*dc
 g=2*(g-np.vdot(h,g).real*h)/r;d=2*(d-np.vdot(k,d).real*k)/s
 return a+b+2*eta*c,np.r_[g.real,g.imag,d.real,d.imag]
t=rng.normal(size=48);d=rng.normal(size=48);d/=np.linalg.norm(d)
assert abs((f2(t+1e-6*d,.5)[0]-f2(t-1e-6*d,.5)[0])/2e-6-f2(t,.5)[1]@d)<1e-8
def diagnostics(h,k):
 Yu=ymat(h);Yd=ymat(k);U,s,_=np.linalg.svd(Yu);V,t,_=np.linalg.svd(Yd)
 K=U.conj().T@V;mass=[s[1]/s[0],s[2]/s[0],t[1]/t[0],t[2]/t[0]]
 # Reverse singular order for conventional light-to-heavy labels.
 C=K[::-1,::-1]
 J=float(np.imag(C[0,0]*C[1,1]*C[0,1].conj()*C[1,0].conj()))
 return dict(normalized_mass_ratios=mass,CKM_abs=np.abs(C).tolist(),Jarlskog=J,relative_higgs_inner_product=float(abs(np.vdot(h,k))))
rows=[]
for eta in [-.5,.2,.5,1.,2.,5.]:
 solutions=[]
 for j in range(24):
  res=minimize(lambda t:f2(t,eta),rng.normal(size=48),jac=True,method='L-BFGS-B',options=dict(maxiter=700,gtol=1e-9,ftol=1e-13))
  h,k,_,_=unpack(res.x);solutions.append((res.fun,h,k))
 solutions.sort(key=lambda x:x[0]);best=solutions[0][0];low=[(h,k) for a,h,k in solutions if a-best<1e-6]
 ds=[diagnostics(h,k) for h,k in low];a=ds[0]
 ratios=np.array([x['normalized_mass_ratios'] for x in ds])
 row=dict(eta=eta,best_quartic=float(best),best_count=len(low),best_diagnostics=a,
 mass_ratio_min=ratios.min(0).tolist(),mass_ratio_max=ratios.max(0).tolist(),
 hierarchy_hits=int(np.sum(np.all(ratios<np.array([.05,.005,.05,.005]),axis=1))))
 rows.append(row);print(row,flush=True)
# For negative cross coupling eta=-c, 0<c<1, Cauchy implies
# beta(h)+beta(k)-2c cross >= 2(1-c) beta_min; attained at identical h=k.
assert abs(rows[0]['best_quartic']-1.379425112427752)<1e-6
out=dict(rows=rows,negative_eta_alignment_theorem='For -1<eta<0, equal unit norms, any quartic global minimum h gives (h,h) global minimum by Cauchy-Schwarz. Equality requires identical densities and equal individual minimum energies; aligned branch has CKM=I.',
 scope='Actual local cross-quartic of two supplied charge-two LLL Higgs sectors, fixed equal norms and coefficients scanned, no fit to experimental data. Numerical minima not globally certified, no full electroweak Higgs potential, lepton assignments or physical scales. Broad hierarchy test uses middle/heavy<.05, light/heavy<.005 in both sectors.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_magnetic_two_sector_vacua.json').write_text(json.dumps(out,indent=2))
