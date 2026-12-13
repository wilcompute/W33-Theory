"""Ward identity, embedding obstruction and conditional two-metric spin-two completion."""
import numpy as np,itertools as it,sympy as sp,json
from pathlib import Path
from fractions import Fraction
# Discrete BCC derivative in tetrahedral directions; supplied time derivative.
B=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
assert np.array_equal(B.T@B,4*np.eye(3))
def D(k):return B.T@np.sin(B@k)/4
S=[]
for i,j in it.combinations_with_replacement(range(4),2):
 h=np.zeros((4,4));h[i,j]=h[j,i]=1/np.sqrt(1+(i!=j));S.append(h)
S=np.array(S)
def gram(h):return np.einsum('aij,ij->a',S,h)
def lift(x):return np.einsum('a,aij->ij',x,S)
def K(q):
 def act(h):
  v=h@q;t=np.trace(h)
  return (q@q)*h-np.outer(q,v)-np.outer(v,q)+np.outer(q,q)*t+np.eye(4)*(q@v-(q@q)*t)
 return np.column_stack([gram(act(h)) for h in S])
def gauge(q):return np.column_stack([gram(np.outer(q,e)+np.outer(e,q)) for e in np.eye(4)])
rng=np.random.default_rng(113);rows=[]
for i in range(20):
 q=np.r_[rng.uniform(.2,1),D(rng.uniform(-1,1,3))]
 k=K(q);G=gauge(q);Q=np.eye(4)-np.outer(q,q)/(q@q)
 h=rng.normal(size=(4,4));T=Q@(h+h.T)@Q/2;t=gram(T)
 amp=t@np.linalg.pinv(k,rcond=1e-10)@t
 target=(np.sum(T*T)-np.trace(T)**2/2)/(q@q)
 assert np.linalg.norm(k@G)<1e-12 and np.linalg.matrix_rank(k,tol=1e-9)==6
 assert abs(amp-target)<1e-10
 rows.append([float(np.linalg.norm(k@G)),float(abs(amp-target))])
# Exact polynomial two-derivative Ward equations (Euclidean, covariant ansatz).
a,b,c,d=sp.symbols('a b c d');q=sp.Matrix([1,2,3,4]);I=sp.eye(4)
eq=[]
for e in I.columnspace():
 h=q*e.T+e*q.T;v=h*q;t=sp.trace(h)
 V=a*(q.dot(q))*h+b*(q*v.T+v*q.T)+c*(q*q.T*t+I*(q.dot(v)))+d*I*q.dot(q)*t
 eq+=list(V)
sol=sp.linsolve(eq,(a,b,c,d));assert sol==sp.FiniteSet((-d,d,-d,d))
# On shell Lorentz signature, exact rank of linearized Einstein mixed tensor.
eta=sp.diag(-1,1,1,1);q=sp.Matrix([1,0,0,1]);qu=eta*q
T=[sp.zeros(4) for _ in range(10)]
for h,(i,j) in zip(T,it.combinations_with_replacement(range(4),2)):h[i,j]=h[j,i]=1
def act(h):
 v=h*qu;t=sp.trace(eta*h);s=q.dot(qu)
 return s*h-q*v.T-v*q.T+q*q.T*t+eta*(qu.dot(v)-s*t)
def vec(h):return sp.Matrix([h[i,j] for i,j in it.combinations_with_replacement(range(4),2)])
L=sp.Matrix.hstack(*[vec(act(h)) for h in T]);G=sp.Matrix.hstack(*[vec(q*e.T+e*q.T) for e in I.columnspace()])
assert L*G==sp.zeros(10,4) and L.rank()==4 and G.rank()==4
# An embedding displacement changes strain only in longitudinal subspace.
q=np.array([0.,0.,.3]);E=np.array([np.diag([1.,-1.,0.])/np.sqrt(2),np.array([[0,1,0],[1,0,0],[0,0,0]])/np.sqrt(2)])
J=np.array([np.outer(q,u)+np.outer(u,q) for u in np.eye(3)]).reshape(3,9).T
P=np.eye(9)-J@np.linalg.pinv(J)
assert np.max(abs(P@E.reshape(2,9).T-E.reshape(2,9).T))<1e-12
# Independent reference metric comparator: two positive FP kinetic coefficients
# and relative FP potential. Its TT Schur complement is exact.
x,mu,A,C=sp.symbols('x mu A C',positive=True)
K2=sp.Matrix([[A*x+mu,-mu],[-mu,C*x+mu]])
schur=sp.factor(K2[0,0]-K2[0,1]**2/K2[1,1])
assert sp.simplify(schur-x*(A+C*mu/(mu+C*x)))==0
prop=sp.apart(K2.inv()[0,0],x)
# unequal kinetic weights: massless diagonal mode, massive relative mode.
assert sp.factor(K2.det())==x*(A*C*x+A*mu+C*mu)
# prior exterior local response has *negative* action shear coefficient.
c0=Fraction(3690302579,5064969690);c2=.09410510720744411
out=dict(ward_coefficients='(a,-a,a,-a)',max_Ward_residual=max(r[0] for r in rows),max_conserved_source_exchange_residual=max(r[1] for r in rows),lorentz_null_shell_kernel_dimension=10-L.rank(),gauge_dimension=G.rank(),physical_polarizations=10-L.rank()-G.rank(),
 pure_embedding_TT_residual_rank=int(np.linalg.matrix_rank(P@E.reshape(2,9).T)),prior_shear_coefficient=str(c0),prior_gradient_response=c2,prior_ratio=float(c0)/c2,
 bimetric_TT_schur=str(schur),bimetric_TT_propagator=str(prop),massive_pole_squared='mu*(A+C)/(A*C)',scope='Supplied linearized Fierz-Pauli comparator with BCC spatial derivative. Pure displacement cannot relax TT shear. Independent reference metric can cancel static common shear but requires positive relative stiffness, supplied gauge kinetic terms, full FP trace structure and nonlinear ghost-free dynamics. Existing exterior action has opposite sign; cannot identify it with healthy mu. Lattice derivative may have extra zeros; no native GR derivation.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_Ward_bimetric_comparator.json').write_text(json.dumps(out,indent=2))
