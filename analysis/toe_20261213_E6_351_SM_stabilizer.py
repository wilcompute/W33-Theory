"""Exact SM-preserving exceptional 351-prime singlets and stabilizer intersection."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_E6_full_moment_map.py').read_text().split('rows=[]')[0])
# Work in original trinification coordinates, A=C x Lbar, B=L x Rbar, C=R x Cbar.
P=sp.Matrix(np.rint(T.real).astype(int).tolist());lie=[P*M*P.T for M in basis]
def tri(X,Y,Z):
 return sp.diag(sp.kronecker_product(X,sp.eye(3))-sp.kronecker_product(sp.eye(3),Y.T),
 sp.kronecker_product(Y,sp.eye(3))-sp.kronecker_product(sp.eye(3),Z.T),
 sp.kronecker_product(Z,sp.eye(3))-sp.kronecker_product(sp.eye(3),X.T))
O=sp.zeros(3);sm=[]
for i,j in it.permutations(range(3),2):
 M=sp.zeros(3);M[i,j]=1;sm.append(tri(M,O,O))
for M in [sp.diag(1,-1,0),sp.diag(0,1,-1)]:sm.append(tri(M,O,O))
for i,j in [(0,1),(1,0)]:
 M=sp.zeros(3);M[i,j]=1;sm.append(tri(O,M,O))
sm.append(tri(O,sp.diag(1,-1,0),O))
Y=tri(O,sp.diag(-1,-1,2),sp.diag(-4,2,2));sm.append(Y)
assert len(sm)==12
# Exact check SM generators belong to E6.
L=sp.Matrix.hstack(*[M.reshape(729,1) for M in lie])
for M in sm:assert L*L.gauss_jordan_solve(M.reshape(729,1))[0]==M.reshape(729,1)
sing=sp.Matrix.vstack(*sm).nullspace();assert len(sing)==2
# Sym²27 as symmetric matrices, neutral under Y restricts search.
pairs=[(i,j) for i,j in it.combinations_with_replacement(range(27),2) if Y[i,i]+Y[j,j]==0]
S=[]
for i,j in pairs:
 M=sp.zeros(27);M[i,j]=M[j,i]=1;S.append(M)
def rep(M,X):return M*X+X*M.T
R=sp.Matrix.vstack(*[sp.Matrix.hstack(*[rep(M,X).reshape(729,1) for X in S]) for M in sm[:-1]])
inv=[sum((c*X for c,X in zip(v,S)),sp.zeros(27)) for v in R.nullspace()]
# Cubic contraction is equivariant Sym²27 -> dual27.
zz=sp.symbols('x0:27');AA,BB,CC=[sp.Matrix(3,3,zz[i:i+9]) for i in (0,9,18)]
N0=AA.det()+BB.det()+CC.det()-sp.trace(AA*BB*CC)
C3=[sp.hessian(sp.diff(N0,x),zz) for x in zz]
def contract(X):return sp.Matrix([sp.trace(C*X) for C in C3])
K=sp.Matrix.hstack(*[contract(X) for X in inv])
sing351=[sum((c*X for c,X in zip(v,inv)),sp.zeros(27)) for v in K.nullspace()]
assert len(sing351)==len(inv)-2
assert all(contract(X)==sp.zeros(27,1) for X in sing351)
def orbit27(v):return sp.Matrix.hstack(*[M*v for M in lie])
def orbit351(X):return sp.Matrix.hstack(*[rep(M,X).reshape(729,1) for M in lie])
def rank(M):return DomainMatrix.from_Matrix(M).convert_to(sp.QQ).rank()
rows=[]
V=sp.Matrix.vstack(*[orbit27(v) for v in sing])
rows.append(dict(sector='all 27 SM singlets',stabilizer=78-rank(V)))
for i,X in enumerate(sing351):
 Q=orbit351(X);rows.append(dict(sector='351 singlet '+str(i),stabilizer=78-rank(Q),with_both_27=78-rank(Q.col_join(V))))
X=sum(((i+1)*A for i,A in enumerate(sing351)),sp.zeros(27))
Q=orbit351(X)
rows.append(dict(sector='generic rational 351 singlet combination',stabilizer=78-rank(Q),with_both_27=78-rank(Q.col_join(V)),with_one_27=78-rank(Q.col_join(orbit27(sing[0])))))
# Vectorlike conjugate fields equal real duals cancel D exactly.
assert all((v.T*(M-M.T)*v)[0]==0 for M in lie for v in sing)
assert all(sp.trace(X.T*rep(M,X))-sp.trace(X.T*rep(M.T,X))==0 for M in lie)
out=dict(SM_generators=12,SM_singlets_27=len(sing),hypercharge_neutral_sym2_coordinates=len(pairs),SM_singlets_sym2=len(inv),SM_singlets_351prime=len(sing351),rows=rows,
 singlet_27_vectors=[list(map(str,v)) for v in sing],singlet_351_matrices=[[[i,j,str(X[i,j])] for i,j in it.product(range(27),repeat=2) if X[i,j]] for X in sing351],
 scope='Exact Lie stabilizer of supplied SM-preserving VEV directions in 27 and kernel of cubic contraction Sym²27 (351-prime conjugacy convention). Vectorlike D-flat completion, not F-flat or stable vacuum, no chiral spectrum or mass decoupling. Hypercharge normalized 6Y.')
print(json.dumps({k:v for k,v in out.items() if k!='singlet_351_matrices'},indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_E6_351_SM_stabilizer.json').write_text(json.dumps(out,indent=2))
