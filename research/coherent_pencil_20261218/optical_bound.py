"""Check trace/determinant bound, a saturating family and the exchange loop."""
import numpy as np,json
from scipy.optimize import differential_evolution
from exchange_spectrum import P,H,S,E
def measure(x):
    c=np.sqrt(x);a,b,d=c;r=sum(x)
    D=np.eye(3)-np.outer(c,c)/(1+np.sqrt(1-r))
    N=D@np.array([[0,d,b],[d,0,a],[b,a,0]])@D
    u,v,w=np.linalg.eigvalsh(N)*[-1,-1,1]
    m=min(u,v,w)
    assert abs(u+v-w-6*a*b*d)<1e-10
    assert abs(u*v*w-2*a*b*d*(1-r))<1e-10
    assert m*m<=1/6+1e-10
    return 3*m*m/4
def loss(x):return -measure(x) if sum(x)<1 else 1
rng=np.random.default_rng(591)
scores=[measure(x[:3]) for x in rng.dirichlet([1,1,1,1],12000)]
# Arbitrary interferometers generally do not produce equal Schmidt values.
# The smallest squared singular value times three bounds a subsequent local filter.
best=0
for _ in range(3000):
    W=np.linalg.qr(rng.normal(size=(9,3))+1j*rng.normal(size=(9,3)))[0]
    W*=np.exp(-1j*np.angle(W[6]))
    a,b,d=W[6].real
    X=W[:3]@np.array([[0,d,b],[d,0,a],[b,a,0]])@W[3:6].T
    f=3*np.linalg.svd(X,compute_uv=False)[-1]**2
    # A contraction on the output can equalize the Schmidt amplitudes.
    assert f<=measure(abs(W[6])**2)+1e-10
    best=max(best,f)
opt=differential_evolution(loss,[(0,1)]*3,seed=24,tol=1e-10)
assert np.isclose(-opt.fun,1/8)
A=np.kron(P,E);B=np.kron(E,P)
assert np.allclose(A@B@A,A/16)
assert np.allclose(B@A@B,B/16)
assert np.allclose(H@S,S@H)
print(json.dumps(dict(random_filtered_best=best,samples=len(scores),maximum_envelope=max(scores),
    optimum=opt.x.tolist(),bound=-opt.fun,loop_trace=float(np.trace(P).real)),indent=2))
