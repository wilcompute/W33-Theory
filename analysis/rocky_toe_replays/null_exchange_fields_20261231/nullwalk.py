"""Geometric speed bound and four-channel SIC Weyl comparator on selected null tetrahedron."""
import numpy as np,json,itertools as it
n=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/np.sqrt(3)
pauli=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
I=np.eye(2);E=np.array([(I+sum(a*b for a,b in zip(v,pauli)))/4 for v in n])
assert np.max(abs(E.sum(0)-I))<1e-12
# row isometry V with rows sqrt(1/2) times SIC state adjoint
vs=[]
for e in E:
    s,U=np.linalg.eigh(e);vs.append(np.sqrt(s[-1])*U[:,-1].conj())
V=np.array(vs);P=V@V.conj().T;C=2*P-np.eye(4)
assert np.max(abs(V.conj().T@V-I))<1e-12
vel=np.array([V.conj().T@np.diag(n[:,j])@V for j in range(3)])
assert np.max(abs(vel-pauli/3))<1e-12
def U(k):return np.diag(np.exp(-1j*n@k))@C
# All ordered differences (apart from zero) are distinct, forcing pairwise orthogonal shifts.
assert len(set(tuple(np.round(a-b,10)) for i,a in enumerate(n) for j,b in enumerate(n) if i!=j))==12
# A putative isotropic two-band cone fixes effects uniquely E_i(v)=(I+3v n_i.sigma)/4.
effect=[]
for c in [0,.2,1/3,.34,.5,1.]:
    F=np.array([(I+3*c*sum(a*b for a,b in zip(v,pauli)))/4 for v in n])
    assert np.max(abs(F.sum(0)-I))<1e-12
    assert np.max(abs(np.array([sum(n[i,j]*F[i] for i in range(4)) for j in range(3)])-c*pauli))<1e-12
    effect.append(dict(speed=c,min_effect_eigenvalue=float(np.linalg.eigvalsh(F).min())))
rng=np.random.default_rng(2027);errs=[];maxU=0.
# group velocity expectation lies inside tetrahedron; generalized multistep use weighted average.
bound=0.
for _ in range(80):
    k=rng.uniform(-2,2,3);W=U(k);maxU=max(maxU,np.max(abs(W.conj().T@W-np.eye(4))))
    vals,vecs=np.linalg.eig(W)
    for v in vecs.T:
        p=abs(v)**2;p/=p.sum();velocity=p@n
        bound=max(bound,max(-n@velocity)) # all facets n_i . v >= -1/3
assert bound<=1/3+1e-12
for radius in [.1,.03,.01,.003,.001]:
    err=0.;splits=[]
    for q in rng.normal(size=(64,3)):
        q=q/np.linalg.norm(q);a=np.angle(np.linalg.eigvals(U(radius*q)));a=a[np.argsort(abs(a))[:2]]
        slopes=np.sort(a/radius);err=max(err,np.max(abs(slopes-[-1/3,1/3])));splits.append((slopes[1]-slopes[0])/2)
    errs.append(dict(k=radius,max_slope_error=err,min_velocity=min(splits),max_velocity=max(splits)))
# support-function bound for tetra+bipolar and cube. Exact inradii of tetra and cube support.
# tetrahedron facets are -n_i at distance 1/3; +/- frame alternating Minkowski average
# has cuboctahedron vertices (n_i-n_j)/2, whose nearest facets are axial.
diff=np.array([(a-b)/2 for a in n for b in n])
from scipy.spatial import ConvexHull
h=ConvexHull(diff)
r=-max(h.equations[:,-1]/np.linalg.norm(h.equations[:,:3],axis=1))
assert abs(r-1/np.sqrt(3))<1e-12
print(json.dumps(dict(unitarity=maxU,max_facet_projection=bound,cone_slope=1/3,microscopic_null_speed=1,rank_two_effect_tests=effect,small_k=errs,tetrahedron_inradius=1/3,alternating_forward_reverse_inradius=float(r)),indent=2))
