"""Exact mean absorption time of the clean eight-port perfect-transfer clock."""
import sympy as s
from math import comb
n=8
H=s.zeros(n)
for t in range(n-1):
    H[t+1,t]=s.Rational(t+1,2)
    H[t,t+1]=s.Rational(n-1-t,2)
G=s.diag(*(comb(n-1,t) for t in range(n)))
assert H.T*G==G*H
P=s.diag(*([0]*(n-1)+[1]))
def solve(k):
    # x_{ij}=i^(i-j) times a real number; the Lyapunov system is rational.
    A=-s.I*H-k*P/2
    M=s.zeros(n*n); b=-G.reshape(n*n,1)
    for i in range(n):
        for j in range(n):
            for r in range(n):
                M[i*n+j,r*n+j]+=A[r,i].conjugate()*s.I**(r-i)
                M[i*n+j,i*n+r]+=A[r,j]*s.I**(j-r)
    y=M.inv(method='DM')*b
    return s.Matrix(n,n,lambda i,j:s.I**(i-j)*y[i*n+j])
X1,X2,X3=[solve(s.Rational(k)) for k in (1,2,3)]
D=s.Matrix([[s.Rational(1,k),1,k] for k in (1,2,3)]).inv()
E=[sum((D[i,j]*X for j,X in enumerate([X1,X2,X3])),s.zeros(n)) for i in range(3)]
B=-s.I*H
def M0(K):return -(P*K+K*P)/2
def C(K):return B.conjugate().T*K+K*B
assert C(E[0])==s.zeros(n)
assert C(E[1])+M0(E[0])==-G
assert C(E[2])+M0(E[1])==s.zeros(n)
assert M0(E[2])==s.zeros(n)
a,b,c=(E[i][0,0] for i in range(3))
print('mean time =',a,'/ kappa +',b,'+',c,'* kappa')
assert b==0 and a==n and c>0
print('optimum kappa',s.sqrt(a/c).evalf(12),'minimum mean', (2*s.sqrt(a*c)).evalf(12))
