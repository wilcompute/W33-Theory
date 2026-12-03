"""Exact quartic coefficient of the cospherical Regge caustic, with Airy phase test."""
from itertools import combinations
from sympy import Matrix, Rational as Q, eye, ones, sqrt, simplify
import mpmath as m
V=[Matrix([1,0,0]),Matrix([0,1,0]),Matrix([0,0,1]),Matrix([Q(-1,3),Q(-2,3),Q(-2,3)])]
theta1=theta2=0
for ss in combinations(range(4),3):
    B=Matrix([[V[i].dot(V[j]) for j in ss] for i in ss])
    G=B.inv(); A=ones(3)/4
    G1=G*A*G;G2=2*G*A*G*A*G
    d1=d2=0
    for i,j in combinations(range(3),2):
        r=sqrt(G[i,i]*G[j,j]);z=-G[i,j]/r
        l=(G1[i,i]/G[i,i]+G1[j,j]/G[j,j])/2
        l1=(G2[i,i]/G[i,i]-(G1[i,i]/G[i,i])**2+G2[j,j]/G[j,j]-(G1[j,j]/G[j,j])**2)/2
        z1=-G1[i,j]/r-z*l
        z2=-G2[i,j]/r+2*G1[i,j]*l/r+z*(l*l-l1)
        s=sqrt(1-z*z)
        d1=simplify(d1-z1/s);d2=simplify(d2-z2/s-z*z1*z1/s**3)
    theta1+=d1;theta2+=d2
    print('equatorial triple',ss,'sum theta prime, double-prime',d1,d2)
assert theta1==16
# Schlaefli: S' = A' * sum(deficit), A'(u)= -u/16 +O(u^3).
beta=simplify(theta2/128)
assert beta==Q(11,16)
m.mp.dps=38
co=4*m.pi*m.mpf(11)/16*m.airyai(0,1)
print('quartic action coefficient',beta,'scaled first imaginary correction',m.nstr(co,20))
print('predicted imaginary part at h=1e-9',m.nstr(co*m.mpf('0.001'),17))
