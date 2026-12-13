"""Relative magnetic Wilson lines unlock antisymmetric products; common shifts do not."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_magnetic_projector_lift.py').read_text().split('# Test exact quasiperiodicity')[0])
from scipy.linalg import eigh
import json
seed2=rng.random((16,4));direction=np.array([1.,2.,-1.,1.])/np.sqrt(7)
def run(N,ds):
 x=np.array(list(it.product(np.arange(N)/N,repeat=4)));n=len(x)
 def basis(q,seed,dim):
  S=sections(x,q,seed);e,V=eigh(S.conj().T@S/n);return S@ (V[:,-dim:]/np.sqrt(e[-dim:])),V[:,-dim:]/np.sqrt(e[-dim:])
 P,W=basis(1,seeds,3);H,V=basis(2,seed2,12)
 rows=[]
 for delta in ds:
  shift=delta*direction
  A=sections(x+shift,1,seeds)@W;B=sections(x-shift,1,seeds)@W
  assert max(np.linalg.norm(A.conj().T@A/n-np.eye(3)),np.linalg.norm(B.conj().T@B/n-np.eye(3)))<1e-6
  PP=np.einsum('ni,nj->nij',A,B).reshape(n,9)
  M=H.conj().T@PP/n;G=PP.conj().T@PP/n
  residual=np.linalg.norm(G-M.conj().T@M)
  assert residual<2e-6
  ev=eigh(G,eigvals_only=True);sv=np.sqrt(np.maximum(ev,0))
  assert max(np.ptp(ev[i:i+3]) for i in [0,3,6])<2e-6
  C=sections(x+shift,1,seeds)@W
  common=np.einsum('ni,nj->nij',C,C).reshape(n,9)
  cv=eigh(common.conj().T@common/n,eigvals_only=True)
  assert np.max(abs(cv-np.r_[np.zeros(3),np.full(6,1.5526809921384737)]))<2e-6
  row=dict(delta=delta,gram_eigenvalues=ev.tolist(),rank=int(sum(ev>1e-8)),singular_values_triplets=[float(np.sqrt(max(0,ev[i:i+3].mean()))) for i in [0,3,6]],projection_residual=float(residual),common_shift_gram_error=float(np.max(abs(cv-np.r_[np.zeros(3),np.full(6,1.5526809921384737)]))))
  rows.append(row);print(N,row,flush=True)
 return rows
rows=run(8,[0,.005,.01,.025,.05,.1,.2])
verify=run(10,[.01,.1,.2])
assert all(r['rank']==9 for r in rows[1:])
for a in verify:
 b=next(b for b in rows if b['delta']==a['delta'])
 assert np.max(abs(np.array(a['gram_eigenvalues'])-b['gram_eigenvalues']))<2e-6
out=dict(relative_displacement_direction=direction.tolist(),rows=rows,validation=verify,small_shift_singular_value_over_delta=[r['singular_values_triplets'][0]/r['delta'] for r in rows[1:4]],scope='Actual relative Wilson line deformation of two distinct charge-one bundles, opposite translated sections so total charge-two bundle unchanged. Common displacement is isometric. Nonzero relative displacement tested unlocks all nine bilinear directions, not physical fermion mass hierarchies. Flat metric, no moduli stabilization or gauge assignments derived.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_relative_Wilson_products.json').write_text(json.dumps(out,indent=2))
