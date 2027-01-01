"""Explicit complex Klein bridge for the actual three-spin DeWitt symbol."""
import sympy as s,numpy as np,json
from pathlib import Path
from itertools import combinations
P=Path(__file__).parent
I=s.I;j=s.Rational(3,2);rt=s.sqrt;Jp=s.zeros(4);m=[j-i for i in range(4)]
for i in range(1,4):Jp[i-1,i]=rt(j*(j+1)-m[i]*(m[i]+1))
J=[(Jp+Jp.T)/2,(Jp-Jp.T)/(2*I),s.diag(*m)]
E=[s.diag(1,-1,0)/rt(2),s.diag(1,1,-2)/rt(6),s.Matrix([[0,1,0],[1,0,0],[0,0,0]])/rt(2),s.Matrix([[0,0,1],[0,0,0],[1,0,0]])/rt(2),s.Matrix([[0,0,0],[0,0,1],[0,1,0]])/rt(2)]
def simp(M):return M.applyfunc(s.simplify)
G=[simp(rt(s.Rational(2,3))*sum((e[k,l]*(J[k]*J[l]+J[l]*J[k])/2 for k in range(3) for l in range(3)),s.zeros(4))) for e in E]
A=s.zeros(4)
for i in range(4):A[i,3-i]=(-1)**i
assert A.T==-A and A*A==-s.eye(4)
assert all(simp(A*z.conjugate()*A.T)==-z for z in J)
assert all(simp(A*z.conjugate()*A.T)==z for z in G)
coords=list(combinations(range(4),2))
def pluck(M):return s.Matrix([M[i,j]for i,j in coords])
def pf(M):return M[0,1]*M[2,3]-M[0,2]*M[1,3]+M[0,3]*M[1,2]
B=[s.eye(4)]+G;S=[x*A for x in B];assert all(x.T==-x and simp(A*x.conjugate()*A.T)==x for x in S)
C=s.Matrix.hstack(*[pluck(x)for x in S]);assert C.det()!=0
t,*x=s.symbols('t x0:5',real=True);D=t*s.eye(4)+sum((a*g for a,g in zip(x,G)),s.zeros(4))
assert s.expand(pf(D*A)-pf(A)*(t*t-sum(a*a for a in x)))==0
# ordinary real Pluecker coordinates give opposite-pair hyperbolic planes
p=s.symbols('p0:6',real=True);q=p[0]*p[5]-p[1]*p[4]+p[2]*p[3];H=s.hessian(q,p);assert H.eigenvals()=={-1:3,1:3}
# Exact symbolic spinor image and the quaternionic line identity.
re=s.symbols('a0:4',real=True);im=s.symbols('b0:4',real=True);z=s.Matrix([a+I*b for a,b in zip(re,im)]);v=A*z.conjugate()
norm=s.expand((z.H*z)[0]);r=[s.expand((z.H*g*z)[0])for g in G]
assert s.expand(sum(a*a for a in r)-norm**2)==0
Pq=z*z.H+v*v.H;target=(norm*s.eye(4)+sum((a*g for a,g in zip(r,G)),s.zeros(4)))/2
assert simp(Pq-target)==s.zeros(4)
assert simp(Pq*A+z*v.T-v*z.T)==s.zeros(4)
out=dict(plucker_basis=[list(x)for x in coords],antiunitary_matrix=[[str(z)for z in row]for row in A.tolist()],map_matrix=[[str(z)for z in row]for row in C.tolist()],complex_basis_determinant=str(s.simplify(C.det())),pfaffian_normalization=str(pf(A)),ordinary_real_signature=[3,3],quaternionic_signature_after_pfaffian_normalization=[1,5],hopf_rank2_plucker_identity=True,exact_symbolic_checks='time reversal, real forms, Pfaffian, Hopf and wedge identity')
(P/'results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
