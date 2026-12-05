"""Exact two-block H27 charge book-keeping and an exact-return half-turn pulse."""
import math
from itertools import product
import numpy as np
from scipy.linalg import expm
import sympy as s
F=range(3)
d=s.symbols('d',positive=True)
t=2*d/9
for r in (2,-1):
    assert s.simplify((d-r*t)**2+8*r*r*t*t)==17*d*d/9
    assert s.simplify(8*r*r*t*t/(17*d*d/9))==s.Rational(32*r*r,153)
T=6*s.pi/(d*s.sqrt(17))
assert s.simplify(3*t*T/2)==2*s.pi/s.sqrt(17)
# Check action on computational code support and two intermediate electric-sign syndromes.
cases=0
om=np.exp(2j*np.pi/3)
u=4/9
t_end=3*np.pi/np.sqrt(17)
P=np.roll(np.eye(3),1,axis=0)
energy=np.diag([0.,2.,2.]).astype(complex)
amplitudes=[]
for a,b in product(F,F):
    w=om**(b-a)
    for x,y in product(F,F):
        A=(x,(x+a)%3,(x+2*a)%3); B=(y,(y+b)%3,(y+2*b)%3)
        assert (A[0]-B[0]-A[1]+B[1])%3==(b-a)%3
        cases+=1
    Q=w*P.conj().T
    H=energy-u*(P+P.conj().T+Q+Q.conj().T)
    state=expm(-1j*t_end*H)[:,0]
    assert np.linalg.norm(state[1:])<2e-14
    amplitudes.append(state[0])
gamma=2*np.pi/np.sqrt(17)
expected=np.array([1 if a==b else np.exp(-1j*gamma) for a,b in product(F,F)])
assert np.max(np.abs(np.array(amplitudes)/amplitudes[0]-expected))<2e-14
import json
print(json.dumps(dict(code_support_phase_tests=cases,logical_cases=len(amplitudes),
    time_times_penalty=t_end,each_local_exchange_over_penalty=u,phase_gamma=gamma,
    max_transient_leakage_equal="128/153",max_transient_leakage_unequal="32/153",
    two_level_subspace_concurrence=abs(math.sin(gamma))),indent=2))
