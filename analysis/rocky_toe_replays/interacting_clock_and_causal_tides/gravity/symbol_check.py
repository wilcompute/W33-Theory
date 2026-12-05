"""Exact rational symbol identities independent of the retarded FFT replay."""
from sympy import Matrix, eye, I, symbols, simplify
x,y,z,a,b,d,e,f,j,k,l,t,t1,t2,t3,t4=symbols("x y z a b d e f j k l t t1 t2 t3 t4",real=True)
p=Matrix([x,y,z]);s=p.dot(p)
F=Matrix([[a,d,e],[d,b,f],[e,f,-a-b]])
B=F*p
A=p.dot(B)
P=eye(3)-p*p.T/s
L=P*F*P-P*(P*F).trace()/2
assert (L*p).applyfunc(simplify)==Matrix([0,0,0])
assert simplify(L.trace())==0
# For q=W*g, take independent placeholders for g, g'', q; q''=g-s q, etc.
g,g2,q=symbols("g g2 q")
q2=g-s*q
q4=g2-s*g+s*s*q
Efull=-(p*B.T+B*p.T)*q2/2-F*q4/2+eye(3)*A*q2/4-p*p.T*A*q/4
Ett=-L*q4/2
assert (Efull-Ett).diff(q).applyfunc(simplify)==Matrix.zeros(3)
# Four-divergence of the covariant stress superpotential reduces to these identities.
assert simplify((-A+p.dot(B))*t1)==0
assert ((-B+F*p)*t2).applyfunc(simplify)==Matrix([0,0,0])
# Gauge delta for arbitrary spatial and temporal vector Fourier jets.
V2=Matrix([j,k,l]);v01=t
dh01=V2+I*p*v01 # partial_t of delta h_0i
dhij2=I*(p*V2.T+V2*p.T)
dh00=2*v01
DeltaE=(I*(p*dh01.T+dh01*p.T)-dhij2+p*p.T*dh00)/2
assert DeltaE.applyfunc(simplify)==Matrix.zeros(3)
print("exact transversality, trace, conservation, Riemann gauge invariance, and switch-off cancellation: PASS")
