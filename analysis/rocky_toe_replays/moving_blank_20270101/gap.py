import numpy as np
X=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
def C(v):
 a,b,c=v
 return 1j*np.array([[0,a,b,c],[-a,0,c,-b],[-b,-c,0,a],[-c,b,-a,0]])
import json,itertools as it
from pathlib import Path
p=Path(__file__).resolve().parent
rng=np.random.default_rng(112)
I=np.eye(4)
errors=[]
for _ in range(512):
    n,m=[np.sqrt(rng.dirichlet(np.ones(3))) for _ in range(2)]
    k=rng.uniform(-np.pi,np.pi,3)
    D=np.diag(np.exp(-1j*X@k))
    W=D@C(n)@D@C(m)
    errors.append(np.linalg.norm(W+W.conj().T-2*((n*m)@np.cos(2*k))*I))
    assert np.isclose((1-(n*m)@np.cos(2*k))/2,np.linalg.norm(n-m)**2/4+(n*m)@np.sin(k)**2)
assert max(errors)<1e-12
n=np.array([1.,2,4]);n/=np.linalg.norm(n)
m=1/n;m/=np.linalg.norm(m)
assert np.allclose(n*m,(n@m)/3)
gap=float(np.arccos(n@m)/2)
assert np.isclose(np.sin(gap)**2,3/14)
# Symbolic coefficient proof for the symmetric part, by polarization
import sympy as s
z=s.symbols('z:3',nonzero=True)
D=s.diag(*[s.prod(v**int(y) for v,y in zip(z,row)) for row in X])
for i,j in it.product(range(3),repeat=2):
    A,B=[s.Matrix(C(v).imag.astype(int)) for v in np.eye(3)[[i,j]]]
    out=-D*A*D*B-B*D.inv()*A*D.inv()
    assert out.applyfunc(s.expand)==s.eye(4)*int(i==j)*(z[i]**2+z[i]**-2)
# Lorentz transfer with time-oriented polar lift induces staggered tangent contrasts.
R=C(np.sqrt([1/3]*3))
dirs=[]
for v in ([1,0,0],[1,1,0],[1,1,1]):
    x=np.diag(X@(v/np.linalg.norm(v)))
    u=np.linalg.eigvalsh((x-R@x@R)/2)
    dirs.append(u.tolist())
assert not np.allclose(dirs[0],dirs[-1])
print(gap,dirs)
(p/'gap.json').write_text(json.dumps(dict(error=max(errors),example_gap=gap,developed=dirs),indent=1)+'\n')
