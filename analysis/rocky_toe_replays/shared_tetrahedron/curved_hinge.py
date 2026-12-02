"""Exact single-root development obstruction on a legal near-flat four-cell hinge star."""
from fractions import Fraction as F
from math import acos,pi
# Hinge vertices 0,e1,e2. Each exterior vertex has squared distances 1,2,2.
# Neighbor exterior squared distance 2-2c. Every cell edge Gram has determinant 1-c²>0.
# In a single common development, four consistently oriented normal-plane
# steps must multiply to identity; each step's complex form is c+i*sqrt(1-c²).
for c in (F(1,10),F(1,100),F(1,1000),F(0)):
    def mul(z,w):
        a,b=z;p,q=w
        return a*p-(1-c*c)*b*q,a*q+b*p
    z=(c,F(1)); zz=mul(z,z); z4=mul(zz,zz)
    assert (z4==(F(1),F(0)))==(c==0)
    assert 1-c*c>0
    print('c',c,'edge_sq',2-2*c,'Gram_det',1-c*c,'four-step cosine, sine coefficient',z4,'deficit',2*pi-4*acos(c))
