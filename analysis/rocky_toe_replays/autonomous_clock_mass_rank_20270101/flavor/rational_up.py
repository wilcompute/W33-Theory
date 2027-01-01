"""Exact unnormalised up-type Yukawa catalecticant on the rational lift."""
from rational_spectrum import *
quartic={tuple(m):s.Rational(v)for m,v in D['quartic']}
def quotient_free(ch):
 M=basis(C,ch);n=len(M)
 rows=imrows(B,C,ten,ch)
 A=s.SparseMatrix(len(rows),n,{(i,j):v for i,r in enumerate(rows)for j,v in r.items()if v})
 R,piv=A.rref();return [m for i,(_,m)in enumerate(M)if i not in piv]
u=quotient_free(1); Q=quotient_free(2)
def lam(m):return 0 if m[0] else quartic.get(m[1:],0)
Y=s.Matrix([[lam(add(a,b))for b in u]for a in Q]);assert Y.rank()==2
# Ensure apolar functional descends through all polynomial relations in C².
M=basis(S2,0);L=s.Matrix([lam(m)for _,m in M])
for row in relations(S2,0)+imrows(S1,S2,d1,0):assert sum(v*L[j]for j,v in row.items())==0
if __name__=="__main__":print(json.dumps(dict(Q_basis=Q,u_basis=u,up=[[str(x)for x in Y.row(i)]for i in range(3)],rank=Y.rank(),left_kernel=[[str(x)for x in v]for v in Y.T.nullspace()],right_kernel=[[str(x)for x in v]for v in Y.nullspace()],normalization='apolar holomorphic trace, not kinetic-normalized or physical masses'),indent=2))
