#!/usr/bin/env python3
"""Exact polynomial bound for a fluctuating-link Wilson test interpolation."""
from collections import defaultdict
from fractions import Fraction as F
from math import ceil

def mul(a,b):
    out=defaultdict(F)
    for (i,j),u in a.items():
        for (k,l),v in b.items():
            out[i+k,j+l]+=u*v
    return {m:v for m,v in out.items() if v}

def add(a,b):
    return {m:a.get(m,0)+b.get(m,0) for m in a.keys()|b.keys()}

one={(0,0):F(1)}
# QWZ symbol H=sin(kx) sigma_x+sin(ky) sigma_y+
# (1-cos(kx)-cos(ky)) sigma_z. H^2=1+2(1-cos(kx))(1-cos(ky)).
a={(0,0):F(1),(1,0):F(-1,2),(-1,0):F(-1,2)}
b={(0,0):F(1),(0,1):F(-1,2),(0,-1):F(-1,2)}
h2=add(one,{m:2*v for m,v in mul(a,b).items()})
# Interpolation H_s=U_s H U_s^dagger + v_s I, |v_s|<=1/32.
# Here U_s is any constant-on-space unitary, v_s may vary continuously.
# An approximate inverse for H_s uses H_s*(H_s^2)^(-1)
# but use B_s=U_s B U_s^dagger instead, and bound extra term by
# |v_s| ||B||. For the exact nearest-neighbor H, ||H||<=3.
# For any fluctuating links, ||B~||<=p0 M0(H)=p0*5, but that
# bound may be loose. Use |v_s|<=1/32 for this replay.
S=add(one,{m:-v/5 for m,v in h2.items()})
sn=one
p={}
for n in range(1,81):
    p=add(p,{m:x/5 for m,x in sn.items()})
    sn=mul(sn,S)
    eta=sum(map(abs,sn.values()))
    p0=sum(map(abs,p.values()))
    p1=sum((abs(i)+abs(j))*abs(v) for (i,j),v in p.items())
    # Each nonzero-displacement Pauli coefficient has op norm 1.
    # M0(H)=5, M1(H)=4, and ordered lift of H is Hermitian.
    b0=5*p0
    b1=5*p1+4*p0
    shift=F(1,32)
    eta2=eta+shift*b0
    if eta2<F(1,2):
        break
else:
    raise AssertionError("Polynomial certificate did not clear margin")
eps_max=(1-eta2)/(4*b1)
eps=F(1,10000)
gap=(1-eta2-eps*4*b1)/b0
assert gap>0
print("degree",n,"eta",float(eta),"normB",float(b0),"M1B",float(b1))
print("relative charge-q plaquette epsilon <",float(eps_max))
print("at epsilon",float(eps),"certified gap >=",float(gap))
