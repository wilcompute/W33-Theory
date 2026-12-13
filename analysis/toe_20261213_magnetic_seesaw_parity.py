"""Magnetic Wilson-line quadratic light-family law and conditional lepton seesaw."""
from pathlib import Path
src=Path(__file__).with_name('toe_20261213_magnetic_C3_Wilson_vacuum.py').read_text().split('# Full and geometric')[0]
exec(src.replace('range(32)','range(8)'))
# Supplied independent scalar sectors. Same local quartic selects one full
# Majorana VEV and one C3-invariant Dirac VEV. No target masses used.
bR,hsR=optimize(np.eye(12));bD,hsD=optimize(W0);hR=hsR[0];hD=hsD[0]
MR=ymat(hR);assert np.linalg.svd(MR,compute_uv=False)[-1]>1e-2
D0=ymat(hD);assert np.linalg.svd(D0,compute_uv=False)[-1]<1e-7
assert np.linalg.svd(D0,compute_uv=False)[1]>1e-2
dirs=[np.array([1.,2.,-1.,1.])/np.sqrt(7),np.array([2.,-1.,1.,-1.])/np.sqrt(7)]
def mat(delta,v):
 a=sections(x+delta*v,1,seeds)@W;b=sections(x-delta*v,1,seeds)@W
 prod=np.einsum('ni,nj->nij',a,b).reshape(len(x),9)
 return ((H.conj().T@prod/len(x)).conj().T@hD).reshape(3,3)
# Exact transposition parity follows directly from exchanging the two bundles.
rows=[]
for delta in [0,.005,.01,.02]:
 D=mat(delta,dirs[0]);E=mat(delta,dirs[1]);Dm=mat(-delta,dirs[0])
 assert np.linalg.norm(Dm-D.T)<1e-12
 mnu=-D@np.linalg.solve(MR,D.T)
 assert np.linalg.norm(mnu-mnu.T)<1e-12
 assert abs(np.linalg.det(mnu)+np.linalg.det(D)**2/np.linalg.det(MR))<1e-10
 U,s,_=np.linalg.svd(D);V,t,_=np.linalg.svd(E);Q,r,_=np.linalg.svd(mnu)
 K=(V.conj().T@Q)[::-1,::-1]
 row=dict(delta=delta,Dirac_ratios=(s/s[0]).tolist(),charged_lepton_ratios=(t/t[0]).tolist(),seesaw_ratios=(r/r[0]).tolist(),
 light_Dirac_over_delta_squared=None if not delta else float(s[-1]/s[0]/delta**2),light_seesaw_over_delta_fourth=None if not delta else float(r[-1]/r[0]/delta**4),
 PMNS_abs=np.abs(K).tolist())
 rows.append(row);print(row,flush=True)
# analytic determinant parity: D(-delta)=D(delta)^T implies det D even;
# rank2 at delta=0 and nonzero heavy singulars => light O(delta²).
# det mnu=-det D²/det MR, so light seesaw O(delta^4) if other two nonzero.
assert max(r['light_Dirac_over_delta_squared'] for r in rows[1:])/min(r['light_Dirac_over_delta_squared'] for r in rows[1:])<1.2
assert max(r['light_seesaw_over_delta_fourth'] for r in rows[1:])/min(r['light_seesaw_over_delta_fourth'] for r in rows[1:])<1.3
out=dict(Majorana_quartic=bR,Dirac_quartic=bD,Majorana_singular_values=np.linalg.svd(MR,compute_uv=False).tolist(),rows=rows,
 exact_parity='D(-delta)=D(delta)^T, determinant even, rank2 at zero implies sigma_min=O(delta²); invertible symmetric MR and rank2 seesaw at zero imply sigma_min(mnu)=O(delta^4)',
 scope='Conditional type-I seesaw comparator with supplied singlet right-handed neutrinos, charge assignments, independent full-rank Majorana and C3 Dirac scalar sectors, unspecified heavy scale. Actual magnetic section overlaps, no fitted VEVs or lepton phenomenology, no full anomaly-canceling gauge embedding. Local potential not globally certified.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_magnetic_seesaw_parity.json').write_text(json.dumps(out,indent=2))
