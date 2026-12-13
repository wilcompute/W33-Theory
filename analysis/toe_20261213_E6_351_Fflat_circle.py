"""Exact real equal-dual F-flat circle and stabilizer obstruction."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_E6_351_Fflat_test.py').read_text().split('# Algebraic F-term')[0])
a,b,c,e,f=u
# Last three equations solve quadratic singlet components uniquely.
sub={c:-sp.Rational(10,3)*b*b,e:sp.Rational(10,3)*a*b,f:-sp.Rational(10,3)*a*a}
F2=F.subs(sub,simultaneous=True).applyfunc(sp.factor)
assert F2[2:]==[0,0,0]
assert sp.expand(F2[0]-sp.Rational(20,3)*a*(1-sp.Rational(10,3)*(a*a+b*b)))==0
assert sp.expand(F2[1]-sp.Rational(20,3)*b*(1-sp.Rational(10,3)*(a*a+b*b)))==0
# Explicit compact SO2 rotation on R indices 1,2 preserves SM and rotates circle.
R=sp.zeros(3);R[1,2]=1;R[2,1]=-1
M=tri(O,O,R)
L=sp.Matrix.hstack(*[A.reshape(729,1) for A in sing351])
D=L.gauss_jordan_solve(sp.Matrix.hstack(*[rep(M,A).reshape(729,1) for A in sing351]))[0]
assert D[:2,:2] in [sp.Matrix([[0,1],[-1,0]]),sp.Matrix([[0,-1],[1,0]])]
assert (D*sp.Matrix(u)).dot(sp.Matrix([sp.diff(J,x) for x in u])).expand()==0
# All nonzero real solutions lie on one SO2 orbit.
q=[sp.sqrt(30)/10,0,0,0,-1];assert F.subs(dict(zip(u,q))).applyfunc(sp.simplify)==sp.zeros(5,1)
X=sum((t*A for t,A in zip(q,sing351)),sp.zeros(27))
orb=orbit351(X).col_join(sp.Matrix.hstack(*[-rep(M.T,X).reshape(729,1) for M in lie]))
K=sp.QQ.algebraic_field(sp.sqrt(30))
rk=DomainMatrix.from_Matrix(orb).convert_to(K).rank()
mr=DomainMatrix.from_Matrix(X).convert_to(K).rank()
assert (78-rk,mr)==(21,11)
out=dict(real_nonzero_Fflat_locus='u0²+u1²=3/10, u2=-10 u1²/3,u3=10 u0 u1/3,u4=-10 u0²/3',SO2_generator=D.tolist(),representative=list(map(str,q)),exact_stabilizer_dimension=78-rk,exact_matter_mass_rank=mr,
scope='Exact classification in equal-real-dual SM-singlet ansatz for supplied minimal vectorlike 351-prime mass+cubic W. All nonzero solutions are on one compact SO2 gauge orbit, so this ansatz does not reach the D-flat SM configuration. More general complex unequal dual VEVs and 27/78 cross couplings not classified.')
print(json.dumps(out,indent=2,default=str))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_E6_351_Fflat_circle.json').write_text(json.dumps(out,indent=2,default=str))
