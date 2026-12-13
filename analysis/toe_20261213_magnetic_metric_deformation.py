"""Compatible anisotropic magnetic metric: theta trace, Schur degeneracy and kinetic no-go."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_magnetic_projector_lift.py').read_text().split('# Test exact quasiperiodicity')[0])
from scipy.linalg import expm,eigh
import json
J=F/np.sqrt(3);v=np.eye(4)[0];w=J@v
S=np.outer(v,v)-np.outer(w,w)
assert np.linalg.norm(S@J+J@S)<1e-12
shifts=np.array(list(it.product(range(-4,5),repeat=4)))
def anisosections(x,q,G,seed):
 # Gaussian uses G, magnetic cocycle fixed. det G=1 and GJG=J.
 ans=[]
 for y in seed:
  z=y+shifts
  keep=np.sum((np.maximum(0,-z)+np.maximum(0,z-1))**2,axis=1)<22
  z=z[keep];nn=shifts[keep]
  zz=np.einsum('ni,ij,nj->n',z,G,z);pref=parity(nn)**q*np.exp(1j*np.pi*q*(nn@F@y))
  vals=[]
  for start in range(0,len(x),256):
   xx=x[start:start+256];r2=np.einsum('ni,ij,nj->n',xx,G,xx)
   K=np.exp(-np.pi*np.sqrt(3)*q/2*(r2[:,None]+zz[None,:]-2*xx@G@z.T)+1j*np.pi*q*(xx@F.T@z.T))
   vals.append(K@pref)
  ans.append(np.concatenate(vals))
 return np.column_stack(ans)
def run(s,N):
 G=expm(s*S);assert abs(np.linalg.det(G)-1)<1e-12 and np.linalg.norm(G@J@G-J)<1e-12
 x=np.array(list(it.product(np.arange(N)/N,repeat=4)));n=len(x)
 W=anisosections(x,1,G,seeds);e,U=eigh(W.conj().T@W/n)
 assert e[-4]<1e-8 and e[-3]>1e-5
 P=W@(U[:,-3:]/np.sqrt(e[-3:]))
 pairs=list(it.combinations_with_replacement(range(3),2))
 PP=np.column_stack([P[:,i]*P[:,j]*np.sqrt(1+(i!=j)) for i,j in pairs])
 Gm=PP.conj().T@PP/n;ev=eigh(Gm,eigvals_only=True)
 theta=9*np.sum(np.exp(-np.pi*np.sqrt(3)*np.einsum('ni,ij,nj->n',shifts,G,shifts)))
 err=abs(theta-ev.sum())
 assert err<2e-7 and max(np.ptp(ev[:3]),np.ptp(ev[3:]))<2e-7
 row=dict(s=s,N=N,metric_eigenvalues=np.linalg.eigvalsh(G).tolist(),product_gram_eigenvalues=ev.tolist(),theta_trace=float(theta),trace_residual=float(err),singular_value_ratio=float(np.sqrt(ev[0]/ev[-1])))
 print(row,flush=True);return row
rows=[run(0,8),run(.35,8),run(.7,12)]
check=run(.7,14)
assert np.max(abs(np.array(rows[-1]['product_gram_eigenvalues'])-check['product_gram_eigenvalues']))<2e-7
out=dict(rows=rows,validation=check,kinetic_Schur_obstruction='Translation-invariant kinetic endomorphism of single charge-one irreducible H27 is scalar. Compatible constant metric deformation cannot generate three distinct kinetic eigenvalues without translation symmetry breaking or multiple inequivalent species.',scope='Supplied constant compatible metric GJG=J det1 with primitive flux, actual normalized LLL sections. Theta trace and triplet degeneracy checked on two grids. No physical moduli potential, Higgs minimization under metric deformation, or derived mass hierarchy.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_magnetic_metric_deformation.json').write_text(json.dumps(out,indent=2))
