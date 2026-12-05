"""Arbitrary commuting spatial symbols prove linear staggered dS gauge/Bianchi identities."""
import sympy as S
from itertools import product
t=S.symbols("t",negative=True); p=S.symbols("px py pz"); sig=(-1,1,1,1); H=-1/t
rng=range(4)
D=lambda i,a:S.diff(a,t) if i==0 else p[i-1]*a
tr=lambda A:sum(sig[i]*A[i,i] for i in rng)
def conn(A,r,i,j):
    return sig[r]*(D(i,A[r,j])+D(j,A[r,i])-D(r,A[i,j]))/2
def ric(A):
    return S.Matrix(4,4,lambda i,j:sum(D(k,conn(A,k,i,j))-D(j,conn(A,k,i,k)) for k in rng))
def ein(A):
    R=ric(A); ct=sum(sig[k]*conn(A,0,k,k) for k in rng)
    return S.Matrix(4,4,lambda i,j:R[i,j]+2*H*conn(A,0,i,j)-
        (sig[i]*(tr(R)/2+3*H**2*A[0,0]+2*H*ct) if i==j else 0))
base={(i,j):S.Function(f'h{i}{j}')(t) for i in rng for j in range(i,4)}
A=S.Matrix(4,4,lambda i,j:base[min(i,j),max(i,j)])
F=ein(A)
for i in rng:
    assert S.expand(sum(sig[k]*D(k,F[k,i]) for k in rng)-2*H*F[0,i]-(H*tr(F) if i==0 else 0))==0
X=[S.Function(f'x{i}')(t) for i in rng]
gauge=S.Matrix(4,4,lambda i,j:D(i,X[j])+D(j,X[i])-(2*H*sig[i]*X[0] if i==j else 0))
assert all(S.expand(f)==0 for f in ein(gauge))
def electric(A,i,j):
    R=ric(A)
    C=(D(0,D(j,A[i,0]))+D(i,D(0,A[0,j]))-D(0,D(0,A[i,j]))-D(i,D(j,A[0,0])))/2
    return C+R[i,j]/2-(R[0,0]/2+tr(R)/6 if i==j else 0)
for i,j in product(range(1,4),repeat=2):
    assert S.expand(electric(gauge,i,j))==0
print('arbitrary spatial symbols: curved Bianchi, gauge-null Einstein, and gauge-null electric Weyl PASS')
s,w=S.symbols('s w',nonzero=True,real=True)
u=t-s
G=(t*s*S.sin(w*u)/w+(S.sin(w*u)-w*u*S.cos(w*u))/w**3)/s**2
assert S.simplify(S.diff(G,t,2)-2*S.diff(G,t)/t+w*w*G)==0
assert S.simplify(G.subs(t,s))==0
assert S.simplify(S.diff(G,t).subs(t,s))==1
W=t*t*(w*w*G-S.diff(G,t,2))/4
assert S.simplify(W-t**3*(w*s*S.sin(w*u)-S.cos(w*u))/(2*s*s))==0
p=S.Matrix(p); P=(p.dot(p))*S.eye(3)-p*p.T; F=S.diag(0,1,-1)
J=P*F*P-P*S.trace(P*F)/2
assert all(S.expand(v)==0 for v in J*p) and S.expand(S.trace(J))==0
assert S.expand(J[0,0]-(p[1]**2-p[2]**2)*(p.dot(p)+p[0]**2)/2)==0
print('TT source conservation and trace; de Sitter retarded Wronskian and exact tidal kernel PASS')
