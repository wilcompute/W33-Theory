#!/usr/bin/env python3
"""Exact forced spatial conservation checks in the two-field recoil control."""
from fractions import Fraction as F
from itertools import product
import math
count=0
for k in product(range(-2,3),repeat=3):
    K=sum(x*x for x in k)
    if not K: continue
    x,y,z=k
    W=(x+3*y-2*z,2*x-y+z+5,z-2*y+3)
    Wl=[F(j*sum(a*b for a,b in zip(k,W)),K) for j in k]
    Wt=[a-b for a,b in zip(W,Wl)]
    for w in (F(1,7),F(1,2),F(1),F(7,3),F(K)):
        H=1+F(9*K,16)-w
        A=(F(K,4),F(K,8))
        D=[(a-w)*H-a for a in A]
        u=[-H*(Wl[j]/D[0]+Wt[j]/D[1]) for j in range(3)]
        T=[[-(1-1/H)*(k[i]*u[j]+k[j]*u[i])/8 for j in range(3)] for i in range(3)]
        assert all(-w*u[i]-sum(k[j]*T[i][j] for j in range(3))+W[i]==0 for i in range(3))
        count+=1
print(count,"exact rational forced Ward checks passed")
J=.01; c=.5; b=.75
# Solve for positive k² at det K=0.
kc2=(J*b*b+math.sqrt((J*b*b)**2+4*c*c*b*b*J))/(2*c*c*b*b)
k=.1
A=c*c*k*k-J
B=1+b*b*k*k
e=(A+B-math.hypot(A-B,2*c*k))/2
print("Jeans threshold",math.sqrt(kc2),"negative omega^2 at k=.1",e)
