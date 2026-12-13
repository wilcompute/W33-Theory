"""F-flat test of minimal vectorlike 351-prime cubic superpotential."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_E6_351_SM_stabilizer.py').read_text().split('\nrows=[]')[0])
from scipy.optimize import root
# Invariant cubic J(X)=d_abc d_def X_ad X_be X_cf /6.
u=sp.symbols('u0:5');X=sum((c*A for c,A in zip(u,sing351)),sp.zeros(27))
d={(a,b,c):C3[a][b,c] for a,b,c in it.product(range(27),repeat=3) if C3[a][b,c]}
support=[[(j,X[i,j]) for j in range(27) if X[i,j]!=0] for i in range(27)]
J=sp.expand(sum(w*d.get((i,j,k),0)*a*b*c for (p,q,r),w in d.items() for i,a in support[p] for j,b in support[q] for k,c in support[r])/6)
G=sp.Matrix(5,5,lambda i,j:sp.trace(sing351[i]*sing351[j]))
F=G*sp.Matrix(u)+sp.Matrix([sp.diff(J,x) for x in u])
print('cubic',J,'Gram',G,flush=True)
# Algebraic F-term equations for real equal dual VEVs, m=lambda=1.
# Invariance ensures gradients at SM-singlets are also singlets.
gb=sp.groebner(list(F),*u)
print('Groebner basis',list(gb),flush=True)
# All numerical roots sought, classify compact stabilizer and chiral mass rank.
f=sp.lambdify([u],F,'numpy');jac=sp.lambdify([u],F.jacobian(u),'numpy')
rng=np.random.default_rng(4242);sol=[]
for i in range(300):
 x0=rng.normal(size=5)*rng.choice([.1,.5,1,3])
 r=root(lambda t:f(t).ravel(),x0,jac=jac)
 if np.linalg.norm(f(r.x))<1e-8 and np.linalg.norm(r.x)>1e-6 and all(np.linalg.norm(r.x-x)>1e-5 for x in sol):sol.append(r.x)
# Exact Lie representation basis arrays for numerical compact-orbit ranks.
O=np.array([np.array(orbit351(A),float) for A in sing351])
# dual action on real symmetric matrices uses -M^T; construct independently.
Od=np.array([np.array(sp.Matrix.hstack(*[-rep(M.T,A).reshape(729,1) for M in lie]),float) for A in sing351])
rows=[]
for x in sol:
 A=sum((x[i]*np.array(M,float) for i,M in enumerate(sing351)),np.zeros((27,27)))
 M=np.vstack([np.einsum('i,ijk->jk',x,O),np.einsum('i,ijk->jk',x,Od)])
 stab=78-np.linalg.matrix_rank(M,tol=1e-7);mass=np.linalg.matrix_rank(A,tol=1e-7)
 rows.append(dict(coefficients=x.tolist(),F_residual=float(np.linalg.norm(f(x))),stabilizer_dimension=int(stab),matter_mass_rank=int(mass)))
rows.sort(key=lambda r:(r['stabilizer_dimension'], -r['matter_mass_rank']))
out=dict(cubic=str(J),Gram=G.tolist(),F_equations=[str(x) for x in F],groebner_basis=[str(x) for x in gb],number_sampled_nonzero_roots=len(rows),minimum_stabilizer=min([r['stabilizer_dimension'] for r in rows],default=None),rows=rows,
 scope='Supplied minimal mass+cubic superpotential for dual 351-prime pair; equal real D-flat ansatz. Exact SM-singlet F-polynomials; numerical root sampling, not exhaustive classification unless Groebner basis further solved. No 27/78 cross couplings or full vacuum stability.')
print(json.dumps({k:v for k,v in out.items() if k!='rows'},indent=2,default=str))
print('best roots',rows[:3],flush=True)
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_E6_351_Fflat_test.json').write_text(json.dumps(out,indent=2,default=str))
