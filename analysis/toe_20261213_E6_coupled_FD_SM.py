"""Exact mixed 27/351-prime supersymmetric SM vacuum."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_E6_351_Fflat_test.py').read_text().split('# Algebraic F-term')[0])
a,b=sp.symbols('a b');v=a*sing[0]+b*sing[1]
m,M,eta=sp.symbols('m M eta',positive=True)
T0=sp.expand((v.T*X*v)[0]);assert T0==a*a*u[2]+2*a*b*u[3]+b*b*u[4]
# W full = m v.w+M Tr(XY)+J(X)+J(Y)+eta(v^T Y v+w^T X w).
# Equal real section W/2, its gradient equals separate F terms in
# the two identical conjugate sectors. SM invariance restricts to singlets.
W=m*(a*a+b*b)/2+M*(sp.Matrix(u).T*G*sp.Matrix(u))[0]/2+J+eta*T0
q=[a,b,*u];F=sp.Matrix([sp.diff(W,x) for x in q])
sol=[sp.sqrt(M*m/2)/eta,0,sp.sqrt(30)*M/10,0,-m/(2*eta),0,-M]
assert F.subs(dict(zip(q,sol)),simultaneous=True).applyfunc(sp.simplify)==sp.zeros(7,1)
# Positive m,M,eta family. Representative all couplings1.
vals=dict(zip(q,[sp.sympify(t).subs({m:1,M:1,eta:1}) for t in sol]))
xx=X.subs(vals);vv=v.subs(vals)
assert all(L*vv==sp.zeros(27,1) and rep(L,xx)==sp.zeros(27) for L in sm)
orb=orbit351(xx).col_join(sp.Matrix.hstack(*[-rep(L.T,xx).reshape(729,1) for L in lie])).col_join(orbit27(vv)).col_join(sp.Matrix.hstack(*[-L.T*vv for L in lie]))
K=sp.QQ.algebraic_field(sp.sqrt(2),sp.sqrt(30))
rk=DomainMatrix.from_Matrix(orb).convert_to(K).rank()
mr=DomainMatrix.from_Matrix(xx).convert_to(K).rank()
# Exact invariance and D-flat real pair, moment map of each dual cancels.
assert all((vv.T*(L-L.T)*vv)[0]==0 for L in lie)
assert all(sp.simplify(sp.trace(xx.T*(rep(L,xx)-rep(L.T,xx))))==0 for L in lie)
H=F.jacobian(q).subs({m:1,M:1,eta:1,**vals})
hr=DomainMatrix.from_Matrix(H).convert_to(K).rank()
assert rk==66 and mr==12
# Matter mass from X dual; verify highest weights of kernel exactly in
# algebraic field via nullspace and Cartan weights, preserving known SM reps.
ker=sp.Matrix.hstack(*xx.nullspace());assert ker.cols==15
gen=[ker.gauss_jordan_solve(L*ker)[0].applyfunc(sp.simplify) for L in sm]
assert all(ker*G0==L*ker for G0,L in zip(gen,sm))
weights={str(k):int(n) for k,n in gen[-1].eigenvals().items()}
assert weights=={'1':6,'-3':2,'6':1,'-4':3,'2':3}
out=dict(cross_invariant=str(T0),F_equations=list(map(str,F)),analytic_solution=list(map(str,sol)),exact_SM_FD_flat=True,representative=list(map(str,vals.values())),stabilizer_dimension=78-rk,matter_mass_rank=mr,matter_massless_dimension=27-mr,hypercharge_weights=weights,equal_real_singlet_Hessian_rank=hr,scope='Exact supplied renormalizable invariant W for 27+dual and 351-prime+dual, positive m,M,eta and cubic coefficients set to1. Full F-flatness follows from SM-singlet restriction and equal-real dual symmetry; exact compact D-flatness and SM Lie algebra at representative. Full holomorphic Hessian on 756 fields, physical moduli, light electroweak Higgs, chiral Yukawa spectrum and coupling origin not established.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_E6_coupled_FD_SM.json').write_text(json.dumps(out,indent=2))
