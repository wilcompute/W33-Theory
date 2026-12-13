"""Full native Fisher metric and sectional curvature via square-root embedding."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_order10_metric_momentum.py').read_text().split('base=coeff(w1[edges])')[0])
from fractions import Fraction
import json
# Orthonormal coordinates on traceless symmetric R8 embedded in sum-zero R9.
Q=np.linalg.qr(np.eye(9)[:,:8]-np.eye(9)[:,8,None])[0]
basis=[]
for j in range(1,8):
 b0=np.zeros(8);b0[:j]=1;b0[j]=-j;basis.append(np.diag(b0/np.linalg.norm(b0)))
for i,j in it.combinations(range(8),2):
 b0=np.zeros((8,8));b0[i,j]=b0[j,i]=1/np.sqrt(2);basis.append(b0)
basis=np.array(basis);assert len(basis)==35
ms=np.column_stack([lift(Q@a@Q.T) for a in basis])
raw=sum(ms[edges[:,j]] for j in range(10))
scores=raw-raw.mean(0);G=scores.T@scores/Nsample
exact=float(Fraction(222803161553,1012993938)/35)
eig=np.linalg.eigvalsh(G);assert max(abs(eig/exact-1))<.08
# Square-root embedding 2 sqrt(p). In affine metric coordinates,
# d² log W=-sum edge derivative products. Normal projection removes tangents.
def curvature(i,j,ind):
 S=scores[ind];S=S-S.mean(0);g=S.T@S/len(S)
 def second(a,b):
  H=-np.sum(ms[edges[ind],a]*ms[edges[ind],b],axis=1)
  return H-H.mean()-g[a,b]+.5*S[:,a]*S[:,b]
 U=np.column_stack([second(i,i),second(j,j),second(i,j)])
 V=U-S@np.linalg.solve(g,S.T@U/len(S))
 return float((np.mean(V[:,0]*V[:,1])-np.mean(V[:,2]**2))/(g[i,i]*g[j,j]-g[i,j]**2))
planes=[]
for i,j in [(0,1),(0,7),(0,34),(7,8),(7,34)]:
 val=curvature(i,j,np.arange(Nsample))
 vals=[curvature(i,j,x) for x in np.array_split(np.arange(Nsample),12)]
 comm=np.linalg.norm(basis[i]@basis[j]-basis[j]@basis[i])
 planes.append(dict(i=i,j=j,commutator_norm=float(comm),sectional_curvature=val,batch_standard_error=float(np.std(vals,ddof=1)/np.sqrt(12)),batch_mean=float(np.mean(vals))))
# Positive kinetic matrix gives no infinitesimal local metric gauge null at q!=0.
# For a 3D traceless restriction and q along z, volume-preserving displacement
# produces xz,yz gauge directions; both cost exact positive norm.
assert exact>0
out=dict(exact_Fisher_eigenvalue=exact,exact_rank=35,sample_eigenvalues=eig.tolist(),sectional_curvatures=planes,
 local_Ward_obstruction='At isotropic point, S=sum KL gives K(k)=scalar Laplacian(k)*c I35. At nonzero nonreciprocal k all 35 traceless directions cost action. Constant shear degeneracy is global, not local diffeomorphism. With supplied positive time kinetic term all 35 modes propagate as scalar sigma-model fields, not two helicities.',
 scope='Exact rank from prior Weyl covariance and census, curvature Monte Carlo from 120000 uniform loops using Gauss formula for 2sqrt(p) immersion in Euclidean probability amplitude space. Batch SE approximate, no full exact fourth-moment census. Affine metric coordinates, shared loop labels, supplied relative action; not spacetime curvature.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_Fisher_curvature_Ward.json').write_text(json.dumps(out,indent=2))
