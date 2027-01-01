"""Hurwitz compensation of clock order: exact product, support and infinite orbit."""
from closure import mesh
import numpy as np
from fractions import Fraction
from pathlib import Path
import json
def move(g,i):
    g=list(g);a,b=g[i:i+2];g[i:i+2]=[b,b.conj().T@a@b];return g
def apply(g,word):
    for i in word:g=move(g,i)
    return g
def prod(g):
    x=np.eye(len(g[0]),dtype=complex)
    for a in g:x=x@a
    return x
def check(L):
    sites,pairs,D=mesh(L);idx={x:i for i,x in enumerate(sites)};m=L//2
    ids=[3*idx[(0,j,0)] for j in range(m+1)]
    v=np.array([D[:,e].toarray().ravel() for e in ids]);loc=np.flatnonzero(v.any(axis=0));u=v[:,loc]/2
    th=.73
    gs=[np.eye(len(loc))+(np.exp(-1j*th)-1)*np.outer(x,x) for x in u]
    if len(gs)>=3:
        a=apply(gs[:3],[0,1,0]);b=apply(gs[:3],[1,0,1])
        assert max(np.linalg.norm(x-y) for x,y in zip(a,b))<1e-13
        assert np.linalg.norm(prod(a)-prod(gs[:3]))<1e-13
    z=u[0].astype(complex);pred=1+0j
    for j in range(1,m+1):
        z=gs[j].conj().T@z;pred*=((np.exp(1j*th)-1)*(u[j]@u[j-1]))
    fm=3*idx[(0,m,0)]+pairs.index((0,2));f=int(np.where(loc==fm)[0][0])
    assert abs(z[f]-pred/2)<1e-14 and abs(z[f])>1e-12
    # exact nonzero at pi without rounding: (−2)^m times product of signed overlaps ±1/4 /2
    tail=Fraction(1,2)
    for j in range(1,m+1):tail*= -2*Fraction(int(v[j]@v[j-1]),4)
    return {'L':L,'distance':m,'remote_component_at_theta_0p73':abs(z[f]),'remote_component_theta_pi_exact':str(tail)}
# Two reflections with |u.v|=1/4 have rotation eigenvalues λ,λ⁻¹.
# If finite order, λ+λ⁻¹ must be an algebraic integer. Rational −7/4 is not.
trace2=4*Fraction(1,4)**2-2
assert trace2==Fraction(-7,4)
out={'cases':[check(L) for L in (4,6,8,12,16)],'pair_rotation_trace':str(trace2),'infinite_projector_orbit':True}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',out)
