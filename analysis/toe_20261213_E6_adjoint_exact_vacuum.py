"""Analytic adjoint extension of exceptional SM vacuum with exact singlet F equations."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_E6_351_Fflat_test.py').read_text().split('# Algebraic F-term')[0])
a,b=sp.symbols('a b');v=a*sing[0]+b*sing[1]
l,r,t=sp.symbols('l r t')
H0=[tri(O,sp.diag(1,1,-2),O),tri(O,O,sp.diag(1,0,-1)),tri(O,O,sp.diag(0,1,-1))]
R=sp.zeros(3);R[1,2]=R[2,1]=1;H0.append(tri(O,O,R))
j=sp.symbols('j');A=sum((c*H for c,H in zip([l,r,t,j],H0)),sp.zeros(27))
m,M,mu,al,be=sp.symbols('m M mu al be')
# W = old W + mu/2 Tr A² + al w^T A v + be Tr(Y rep(A,X)).
# Equal real section W/2; transpose symmetry implies antisymmetric adjoint F vanishes.
W=m*(a*a+b*b)/2+M*(sp.Matrix(u).T*G*sp.Matrix(u))[0]/2+J+(v.T*X*v)[0]+mu*sp.trace(A*A)/4+al*(v.T*A*v)[0]/2+be*sp.trace(X*rep(A,X))/2
q=[a,b,*u,l,r,t,j];F=sp.Matrix([sp.diff(W,x) for x in q])
print('F',list(map(str,F)),flush=True)
# At b=u1=u3=j=0, choose u2,u4; F_a/a,F_u0/u0,F_u2,F_u4,F_l,r,t
# are linear in a²,u0²,m,M,l,r,t for fixed mu,al,be.
aa,bb=sp.symbols('aa bb')
base={b:0,u[1]:0,u[3]:0,j:0}
eq=[sp.cancel(F[i].subs(base)/(a if i==0 else u[0] if i==2 else 1)) for i in [0,2,4,6,7,8,9]]
eq=[sp.expand(f).subs({a*a:aa,u[0]*u[0]:bb}) for f in eq]
rows=[]
for coupling in [sp.Rational(1,4),sp.Rational(1,2),1,2,-1]:
 for beta in [coupling,-coupling,2*coupling]:
  for u2,u4 in [(sp.Rational(-1,2),-1),(-1,-1),(-1,-2),(-2,-1)]:
   sub={mu:1,al:coupling,be:beta,u[2]:u2,u[4]:u4}
   res=sp.linsolve([f.subs(sub) for f in eq],[aa,bb,m,M,l,r,t])
   if len(res)!=1:continue
   vv0=list(next(iter(res)))
   if any(x.is_Rational is not True for x in vv0) or min(vv0[:2])<=0:continue
   row=dict(alpha=str(coupling),beta=str(beta),u2=str(u2),u4=str(u4),values=list(map(str,vv0)))
   rows.append(row)
   if len(rows)==1:print('first',row,flush=True)
assert rows
# Choose modest simplest rational coefficients among exact solutions.
row=min(rows,key=lambda x:sum(len(y) for y in x['values']))
al0,be0,u20,u40=map(sp.Rational,[row['alpha'],row['beta'],row['u2'],row['u4']])
a2,b2,m0,M0,l0,r0,t0=map(sp.Rational,row['values']);mu0=sp.Integer(1)
vals={a:sp.sqrt(a2),b:0,u[0]:sp.sqrt(b2),u[1]:0,u[2]:u20,u[3]:0,u[4]:u40,l:l0,r:r0,t:t0,j:0,m:m0,M:M0,mu:mu0,al:al0,be:be0}
assert F.subs(vals).applyfunc(sp.simplify)==sp.zeros(len(q),1)
xx=X.subs(vals);vv=v.subs(vals);AA=A.subs(vals)
assert AA==AA.T
assert all(L*vv==sp.zeros(27,1) and rep(L,xx)==sp.zeros(27) and L*AA==AA*L for L in sm)
orb=orbit351(xx).col_join(sp.Matrix.hstack(*[-rep(L.T,xx).reshape(729,1) for L in lie])).col_join(orbit27(vv)).col_join(sp.Matrix.hstack(*[-L.T*vv for L in lie])).col_join(sp.Matrix.hstack(*[(L*AA-AA*L).reshape(729,1) for L in lie]))
K=sp.QQ.algebraic_field(sp.sqrt(a2),sp.sqrt(b2))
assert DomainMatrix.from_Matrix(orb).convert_to(K).rank()==66
assert DomainMatrix.from_Matrix(xx).convert_to(K).rank()==12
out=dict(selected=row,exact_FD_flat=True,stabilizer_dimension=12,matter_mass_rank=12,number_rational_candidates=len(rows),F_equations=list(map(str,F)),scope='Supplied renormalizable adjoint extension, exact SM-singlet F equations including symmetric offdiagonal adjoint, equal real dual symmetry ensures remaining antisymmetric singlet vanishes; all other F by SM invariance. D-flat by dual cancellation and Hermitian adjoint. Candidate couplings chosen algebraically, not native predictions.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_E6_adjoint_exact_vacuum.json').write_text(json.dumps(out,indent=2))
