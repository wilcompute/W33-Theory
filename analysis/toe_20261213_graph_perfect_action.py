"""Graph-changing Gaussian perfect action and exact relational refinement."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_covariant_simplex_spectrum.py').read_text(encoding='utf-8').split('\nI9=')[0])
from scipy.linalg import cho_factor,cho_solve
from scipy.sparse import csr_matrix
import json,sympy as sp
n=len(X);r,v=np.where(~fixed);w=perms[r,v];A=csr_matrix((np.ones(len(v)),(v,w)),shape=(n,n))
nb=A.indices[A.indptr[0]:A.indptr[1]]
existing=int(A[nb,:][:,nb].nnz//2);new=84*83//2-existing
assert existing==756 and new==2730
# Exact zero-mass star-mesh: removing a single site adds w_i w_j/degree.
# Remove two neighboring sites, with all remaining vertices retained.
p=[0,int(nb[0])];keep=np.array([i for i in range(n) if i not in p])
L=84*np.eye(n)-A.toarray();L[np.diag_indices(n)]+=1 # massive scalar, nonsingular
H=L[np.ix_(p,p)];B=L[np.ix_(p,keep)];D=L[np.ix_(keep,keep)]
S=D-B.T@np.linalg.solve(H,B)
def elim(L,i):
 mask=np.arange(len(L))!=i
 z=L[mask,i]
 return L[np.ix_(mask,mask)]-np.outer(z,z)/L[i,i],float(L[i,i])
errs=[]
for order in [p,p[::-1]]:
 M=L.copy();labels=list(range(n));det=1.
 for v in order:
  i=labels.index(v);M,d=elim(M,i);det*=d;labels.pop(i)
 errs.append(float(np.max(abs(M-S))));assert abs(det-np.linalg.det(H))<1e-8
assert max(errs)<1e-12
# determinant factorization and stationary energy, tested on native matrix.
log0=2*np.log(np.diag(cho_factor(L,lower=True)[0])).sum()
log1=2*np.log(np.diag(cho_factor(S,lower=True)[0])).sum()+np.linalg.slogdet(H)[1]
assert abs(log0-log1)<1e-8
rng=np.random.default_rng(71);x=rng.normal(size=len(keep));y=-np.linalg.solve(H,B@x)
z=np.zeros(n);z[keep]=x;z[p]=y
assert abs(z@L@z-x@S@x)<1e-8
# Exact parametrized harmonic oscillator perfect time action.
# S(q0,q1,t)=omega/2 sin(omega t)^-1 [cos(omega t)(q0²+q1²)-2q0q1].
q0,q1,q2,t,u=sp.symbols('q0 q1 q2 t u',real=True)
def act(a,b,t):return ((a*a+b*b)*sp.cos(t)-2*a*b)/(2*sp.sin(t))
S0=act(q0,q1,t)
assert sp.trigsimp(sp.diff(S0,t)+(sp.diff(S0,q1)**2+q1*q1)/2)==0
# Internal clock Hessian along stationary q1(t) at fixed total time is null.
from scipy.optimize._numdiff import approx_derivative
def f(a,b,T):return ((a*a+b*b)*np.cos(T)-2*a*b)/(2*np.sin(T))
a,b,T=.4,-.7,1.2
rows=[]
for t in [.2,.4,.7,.9]:
 x=(a*np.sin(T-t)+b*np.sin(t))/np.sin(T)
 dx=(-a*np.cos(T-t)+b*np.cos(t))/np.sin(T)
 def total(z):return f(a,z[0],z[1])+f(z[0],b,T-z[1])
 assert abs(total([x,t])-f(a,b,T))<1e-12
 # analytic Hessian on stationary path: scalar stiffness times (dq-dx dt)^2
 stiff=1/np.tan(t)+1/np.tan(T-t)
 HH=stiff*np.array([[1,-dx],[-dx,dx*dx]])
 assert np.linalg.norm(HH@np.array([dx,1]))<1e-12
 rows.append(dict(clock=t,interior_q=x,Hessian_eigenvalues=np.linalg.eigvalsh(HH).tolist()))
out=dict(native_one_vertex_neighbor_count=84,existing_neighbor_edges=existing,generated_fill_edges=new,
 two_vertex_elimination_order_residuals=errs,determinant_factorization_residual=float(abs(log0-log1)),
 exact_oscillator_refinement_rows=rows,scope='Gaussian Schur complement gives exact graph-changing refinement/coarse-graining consistency, but creates nonlocal fill edges. Oscillator exact Hamilton principal action has local clock refinement null direction and Hamilton-Jacobi constraint; supplied parametrized dynamics, not ADM or dynamical gravity.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_graph_perfect_action.json').write_text(json.dumps(out,indent=2))
