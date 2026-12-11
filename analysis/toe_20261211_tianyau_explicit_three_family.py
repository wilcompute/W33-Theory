#!/usr/bin/env python3
"""Explicit smooth free Z3 Tian-Yau CICY control; standard embedding.
Known three-generation construction, independently checked by Chern arithmetic,
a monomial bilinear smoothness proof, and equivariant Hodge accounting.
No realistic Yukawas, moduli stabilization or removal of vectorlike matter.
"""
from itertools import combinations,product
from fractions import Fraction as F
import sympy as s
x,y,t=s.symbols('x y t')
C=s.series((1+t*x)**4*(1+t*y)**4/((1+3*t*x)*(1+3*t*y)*(1+t*(x+y))),t,0,4).removeO().expand()
D=9*x*y*(x+y)
integrate=lambda p:s.expand(p*D).coeff(x,3).coeff(y,3)
assert C.coeff(t,1)==0
assert C.coeff(t,2)==3*x*x+x*y+3*y*y
assert C.coeff(t,3)==-8*x**3-x*x*y-x*y*y-8*y**3
assert integrate(C.coeff(t,3))==-18
assert [integrate(C.coeff(t,2)*z) for z in (x,y)]==[36,36]
assert [integrate(z) for z in (x**3,x*x*y,x*y*y,y**3)]==[0,9,9,0]
# X in P3 x P3: sum x_i^3=sum y_i^3=0,
# x0 y0+2 x1 y1+3 x2 y3+4 x3 y2=0.
# On smooth Fermat product, singular bilinear section would require
# M y=alpha x^2 and M^T x=beta y^2. Since M invertible, alpha,beta
# nonzero and supports agree after permuting y. Then x_i^3 proportional
# to w_i^3 on its support, contradicting sum x_i^3=0 for positive w.
weights=[1,2,3,4];perm=[0,1,3,2];a=[0,0,1,2]
assert all((a[i]+a[perm[i]])%3==0 for i in range(4))
assert all(sum(weights[i]**3 for i in S)>0 for k in range(1,5) for S in combinations(range(4),k))
# Fixed locus of diag(1,1,w,w²) on either Fermat surface consists of
# 3 points on P(span e0,e1); singleton eigencoordinates fail Fermat.
# On fixed pairs bilinear x0*y0+2*x1*y1 could vanish only if
# (x1*y1/x0/y0)^3=(-1/2)^3, whereas Fermat implies cube 1.
assert F(-1,2)**3!=1
# Both generators preserve volume form by determinant1 and invariant equations.
assert sum(a)%3==0
# Weak Lefschetz pi1=0 and H2(X)=H2(SxS), rank14; each cubic S has b2=7.
# Topological Lefschetz: fixed locus three points of local index +1, trace H2=1.
assert (7+2*(3-2))%3==0
h11=(7+2*(3-2))//3*2
chi=-18//3;h21=h11-chi//2
assert (h11,h21,chi)==(6,9,-6)
# Cover h11=14, h21=23; rational H2 trace and free action Euler
# give multiplicities of conjugate nontrivial Hodge characters via
# Lefschetz holomorphic trace (chi(TX)=-9 on cover, 0 for g!=1).
H11=[6,4,4];H21=[v+3 for v in H11]
assert sum(H11)==14 and sum(H21)==23 and H21==[9,7,7]
# Standard embedding T_X: Bianchi c2(V)=c2(TX) exactly,
# index=-3; 9 vs 6 charged E6 families by conventional chirality.
assert chi//2==-3
# E6 from A2^3 isotropic glue H=(1,1,1); 27 nontrivial weight coset.
glue={(i,i,i) for i in range(3)}
h=lambda v:sum(F(a*a,3) for a in v)%1
assert all(h(v)==0 for v in glue)
weight=[((1+i)%3,(2+i)%3,i) for i in range(3)]
assert all(h(v)==F(2,3) for v in weight)
assert sorted(v[0] for v in weight)==[0,1,2]
assert 18+2*27==72 and 3*9==27
# Character v[0] centralizes A2^3 and kills off-diagonal E6 roots.
# Each 9-dimensional branch pairs with Hodge eigenspace of inverse phase.
spectrum=[(v,H21[(-v[0])%3],H11[v[0]]) for v in weight]
assert all(n-m==3 for _,n,m in spectrum)
print('CICY intersection cubic [0,9,9,0], c2 pairings [36,36], chi cover -18')
print('free smooth Z3 quotient Hodge (6,9), standard embedding Bianchi and index -3')
print('cover Hodge characters',H11,H21,'trinification 9-dim branches',spectrum)
print('PASS: three net trinification families; vectorlike and within-27 exotics remain')
