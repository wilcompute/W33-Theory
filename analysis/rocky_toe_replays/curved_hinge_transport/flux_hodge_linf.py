"""Exact Coulomb-gauge inverse for mean-zero plaquette shifts on a 4x4 torus."""
from itertools import product
from sympy import Matrix, Rational as Q, eye, ones
L=4; N=L*L
P=list(product(range(L),repeat=2)); ind={u:k for k,u in enumerate(P)}
def shift(i,s):
    out=Matrix.zeros(N)
    for p,k in ind.items():
        u=list(p);u[i]=(u[i]+s)%L;out[k,ind[tuple(u)]]=1
    return out
I=eye(N);J=ones(N)/N
Xp,Xm,Yp,Ym=(shift(i,s) for i,s in ((0,1),(0,-1),(1,1),(1,-1)))
D=4*I-Xp-Xm-Yp-Ym
H=(D+J).inv()*(I-J)
Ax=(I-Ym)*H
Ay=(Xm-I)*H
assert (I-Yp)*Ax+(Xp-I)*Ay==I-J
assert ones(1,N)*Ax==Matrix.zeros(1,N) and ones(1,N)*Ay==Matrix.zeros(1,N)
for A in (Ax,Ay):
    assert max(sum(abs(x) for x in A.row(j)) for j in range(N))==1
    b=Matrix([1 if c>0 else -1 for c in A.row(0)])
    assert sum(b)==0 and (A*b)[0]==1
print('A_x row 0 times 192:',list(192*Ax.row(0)))
print('A_y row 0 times 192:',list(192*Ay.row(0)))
print('Both component norms are exactly 1, attained on mean-zero plaquette data.')
