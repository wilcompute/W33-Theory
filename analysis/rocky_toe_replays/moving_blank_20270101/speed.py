"""Two-tick displacement, arbitrary intermediate state. Exact polynomial test."""
from pathlib import Path
import sympy as s,json
D=[s.diag(*r) for r in [(1,1,-1,-1),(1,-1,1,-1),(1,-1,-1,1)]]
A=s.Matrix([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]])
C=[s.I*(A+d*A*d)/2 for d in D]
G=[d*c for d,c in zip(D,C)]
n=s.symbols("n:3",real=True)
k=s.symbols("k:3",real=True)
H=sum((a*b for a,b in zip(n,C)),s.zeros(4))
q=sum(a*a for a in n)
V=[(d*q+H*d*H)/2 for d in D]
for i in range(3):
    assert (V[i]-n[i]*G[i]*H).applyfunc(s.expand)==s.zeros(4)
R=sum((v*b for v,b in zip(V,k)),s.zeros(4))
assert (R*R-s.eye(4)*q*sum((a*b)**2 for a,b in zip(k,n))).applyfunc(s.expand)==s.zeros(4)
# Explicit two consecutive triangle holonomies in the tetrahedral signed frame
X=s.Matrix([list(d.diagonal()) for d in D]).T
O=[]
for a,b in [(0,1),(2,3)]:
    P=s.eye(4);P.row_swap(a,b)
    T=-X.T*P*X/4
    w=X[a,:]-X[b,:]
    spin=sum((w[i]*G[i] for i in range(3)),s.zeros(4))/s.sqrt(8)
    assert T==w.T*w/4-s.eye(3) and spin*spin==s.eye(4)
    assert all(spin*G[i]*spin==sum((T[j,i]*G[j] for j in range(3)),s.zeros(4)) for i in range(3))
    O.append(-s.I*spin)
assert O[0]*O[1]==-O[1]*O[0]
print('Speed and projective sign verified')
