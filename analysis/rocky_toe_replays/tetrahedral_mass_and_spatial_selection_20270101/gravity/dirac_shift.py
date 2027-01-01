"""Minimal Hodge-Dirac extension, normal shift closure, and fixed-frame obstruction."""
import numpy as np
from itertools import product
from pathlib import Path
import json
I=np.eye(8,dtype=complex)
G=[]
for j in range(3):
    c=np.zeros((8,8),complex)
    for S in range(8):
        if not (S>>j)&1:
            c[S|(1<<j),S]=(-1)**((S&((1<<j)-1)).bit_count())
    G.append(1j*(c-c.T))
G=np.array(G)
def C(k):return np.einsum('i,ijk->jk',k,G)
for i,j in product(range(3),repeat=2):
    assert np.array_equal(G[i]@G[j]+G[j]@G[i],2*I*(i==j))
def comm(a,b):return a@b-b@a
def symbol(k,a):
    return C(k if a==0 else 2*np.sin(np.array(k)*a/2)/a)
def normal(k,q,r,a):
    return ((symbol(k+q+r,a)+symbol(k+r,a))@(symbol(k+r,a)+symbol(k,a))-
            (symbol(k+q+r,a)+symbol(k+q,a))@(symbol(k+q,a)+symbol(k,a)))/4
def continuum(k,q,r):
    return ((r-q)@(k+(q+r)/2))*I+comm(C(q),C(r))/4
rng=np.random.default_rng(703)
cases=rng.integers(-4,5,(200,3,3))
for k,q,r in cases:assert np.array_equal(4*normal(k,q,r,0),4*continuum(k,q,r))
rows=[]
for a in [1/4,1/8,1/16,1/32,1/64]:
    d=max(np.linalg.norm(normal(k,q,r,a)-continuum(k,q,r),2) for k,q,r in cases)
    rows.append([a,float(d)])
assert rows[-2][1]/rows[-1][1]>3.9
# D6 misses longitudinal components; on transverse restriction a local
# symmetrized lapse no longer preserves its active image.
ix=[s for s in range(8) if s.bit_count() in (1,2)]
def D6(k):return C(k)[np.ix_(ix,ix)]
k=np.array([1,0,0]);q=np.array([0,1,0]);l=k+q
A=D6(k);B=D6(l);P=A@A/(k@k);P2=B@B/(l@l)
assert np.linalg.matrix_rank((k@k)*np.eye(6)-A@A)==2
assert np.array_equal(np.linalg.eigvalsh(A),[-1,-1,0,0,1,1])
leak=(np.eye(6)-P2)@(A+B)/2@P
assert np.linalg.norm(leak)>0.1
# Tangent bracket at fixed frame: shear vectors b=B x,c=C x have no spin
# rotation separately, but their bracket is an antisymmetric rotation.
A=np.diag([1,-1,0]);B=np.array([[0,1,0],[1,0,0],[0,0,0]])
J=B@A-A@B
spin=sum(comm(G[i],G[j])*J[j,i]/8 for i,j in product(range(3),repeat=2))
assert np.linalg.norm(spin,2)==1
out={'exact_continuum_Fourier_brackets':len(cases),'finite_lattice_normal_bracket_errors':rows,
     'minimal_extra_components':2,'coexact_only_lapse_leakage_norm':float(np.linalg.norm(leak,2)),
     'shear_bracket_missing_spin_norm':float(np.linalg.norm(spin,2))}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',out)
