"""Mass threshold audit of induced gravitational coefficient in the stabilized exceptional EFT."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201b_exact_sextic_vacuum.py'
exec(compile(f.read_text().split("rows.append(census('exact sextic trace'))")[0],str(f),'exec'))
from scipy.special import exp1
B=np.r_[V.real,V.imag].T*np.sqrt(2)
mv=np.linalg.eigvalsh(B@B.T);mv=mv[mv>1e-8]
mc=np.linalg.svd(M,compute_uv=False)**2;mc=mc[mc>1e-8]
assert len(mv)==66 and len(mc)==153
def w(x):return np.exp(-x)-x*exp1(x)
rows=[]
for L in np.geomspace(.03,1000,121):
    c=float((51+sum(w(mc/L**2)))/12-(12/4)-sum(w(mv/L**2))/6)
    rows.append(dict(cutoff=float(L),kappa=c,chirals_active=float(sum(w(mc/L**2))),vectors_active=float(sum(w(mv/L**2)))))
out=dict(vector_m2=mv.tolist(),chiral_m2=mc.tolist(),rows=rows,minimum=min(rows,key=lambda r:r['kappa']),maximum=max(rows,key=lambda r:r['kappa']),scope='Conditional free massive multiplet threshold approximation with common proper-time cutoff, conformal scalar curvature terms, massive vector treated as vector plus eaten chiral. Actual curved-space massive EFT nonminimal couplings, bare counterterms and SUSY breaking not derived.')
print(json.dumps(dict(minimum=out['minimum'],maximum=out['maximum'],first=rows[0],last=rows[-1],mass_ranges=[float(min(mc)),float(max(mc)),float(min(mv)),float(max(mv))])),flush=True)
(root/'data/toe_20261201c_gravity_thresholds.json').write_text(json.dumps(out,indent=2)+'\n')
