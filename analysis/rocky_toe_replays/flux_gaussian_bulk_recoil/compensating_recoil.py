"""Exact neutral projection and transverse hybrid pole controls."""
from fractions import Fraction as Q
from itertools import product
neutral=hybrid=0
for a,b,p in product(range(1,10),range(1,10),range(1,5)):
    e=(a,b); q=(b,-a)
    matrix=[[-e[i]*e[j]+p*q[i]*q[j] for j in range(2)] for i in range(2)]
    assert sum(e[i]*matrix[i][j]*e[j] for i in range(2) for j in range(2))==-(a*a+b*b)**2
    neutral+=1
for s,t,P in product(range(1,10),range(1,10),range(1,6)):
    D=lambda w:(w-s)*(w-t)-P*w
    assert D(0)>0 and D(s)<0 and D(t)<0 and D(s+t+P)>0
    hybrid+=1
s,t,P=Q(1,4),Q(1),Q(45,16)
D=lambda w:(w-s)*(w-t)-P*w
lo,hi=Q(1,16),Q(4)
assert D(lo)==D(hi)==0
Zlo=(s-lo)/(hi-lo); Zhi=(hi-s)/(hi-lo)
assert Zlo==Q(1,21) and Zhi==Q(20,21)
print(neutral,"neutral mixtures;",hybrid,"positive hybrid stiffness cases")
print("exact transverse pole squares",lo,hi,"and photon weights",Zlo,Zhi)
