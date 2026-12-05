"""Exact history-layer and Heawood rotor checks; eigensolver checks optional."""
import argparse
from collections import Counter
from math import comb, log, pi, sqrt, sin
import json

edges=[(m,7+(m+t)%7) for m in range(7) for t in (0,6,4)]
ports=[sorted((e for e,(a,b) in enumerate(edges) if v in (a,b)),
              key=lambda e:e%3) for v in range(14)]
assert all(len(p)==3 for p in ports)
darts=[(v,e) for v,p in enumerate(ports) for e in p]
other={(v,e):a+b-v for v,e in darts for a,b in (edges[e],)}
px={(v,e):i for v,ps in enumerate(ports) for i,e in enumerate(ps)}
F=30
D=6*F+1

def operations(state,mask,root,t,inverse=False):
    v,j,park=state
    if inverse and v==root and (park==0 or park==t):
        park=t-park
    if park==0:
        if inverse:
            v=other[v,j]
        delta=1-2*(mask>>v&1)
        j=ports[v][(px[v,j]+(-delta if inverse else delta))%3]
        if not inverse:
            v=other[v,j]
    if not inverse and v==root and (park==0 or park==t):
        park=t-park
    return v,j,park

def endpoint_reference(mask,root,inlet):
    v,j=root,inlet
    for t in range(1,43):
        j=ports[v][(px[v,j]+1-2*(mask>>v&1))%3]
        v=other[v,j]
        if v==root:
            return v,j,t
    raise AssertionError('walk should first return')

def execute(mask,root,inlet):
    z=(root,inlet,0)
    for t in range(1,F+1):
        z=operations(z,mask,root,t)
    # Root copies the returned port into a separate qutrit.
    copied=z
    assert z[0]==root and z[2]>0
    for t in range(F,0,-1):
        z=operations(z,mask,root,t,True)
    assert z==(root,inlet,0)
    return copied

def numerical():
    import numpy as np
    out={}
    for N in (D,D+60):
        # J is set to one; multiplying all couplings rescales time.
        g=np.sqrt(np.arange(1,N+1)*np.arange(N,0,-1))
        H=np.diag(g,+1)+np.diag(g,-1)
        E,V=np.linalg.eigh(H)
        amp=V@(np.exp(-1j*pi*E/2)*V[0,:])
        goal=np.zeros(N+1,dtype=complex)
        goal[-1]=(-1j)**N
        err=np.linalg.norm(amp-goal)
        assert err < 1e-11
        if N>D:
            theta=np.arcsin(np.sqrt(.9))
            a=V@(np.exp(-1j*theta*E)*V[0,:])
            b=np.array([comb(N,k)*(.9**k)*(.1**(N-k)) for k in range(N+1)])
            assert np.max(np.abs(np.abs(a)**2-b))<1e-13
        out[N]=err
    return out

def main():
    a=argparse.ArgumentParser()
    a.add_argument('--quick',action='store_true')
    a.add_argument('--numerical',action='store_true')
    args=a.parse_args()
    stats=Counter()
    masks=range(64) if args.quick else range(1<<14)
    # Global stage maps must be bijective, not just on their used input subspaces.
    for mask in (0,5,21,0x1555,0x3fff):
        for t in range(1,F+1):
            for v,j in darts:
                for park in range(F+1):
                    z=(v,j,park)
                    assert operations(operations(z,mask,7,t),mask,7,t,True)==z
    # Exhaustively compare every geometry, addressed vertex and starting port.
    for mask in masks:
        for v,j in darts:
            out=execute(mask,v,j)
            assert out==endpoint_reference(mask,v,j)
            stats[out[-1]]+=1
    assert max(stats)<=F
    if not args.quick:
        assert sum(stats.values())==688128 and max(stats)==30
    for mask,expected in ((5,11),(21,0)):
        assert execute(mask,7,0)[1]==expected
    N=D+60
    p=.9
    a=(D-1)/N
    KL=a*log(a/p)+(1-a)*log((1-a)/(1-p))
    result={'first_return_lengths':dict(sorted(stats.items())),
      'configuration_inlet_cases':sum(stats.values()),'active_clock_transitions':D,
      'padded_clock_transitions':N,'padded_min_advance_probability':p,
      'exact_padded_error_at_window_edge':sum(comb(N,k)*p**k*(1-p)**(N-k) for k in range(D)),
      'chernoff_bound':__import__('math').exp(-N*KL),
      'local_term_norm_bound_for_J_one':(N+1)/2,
      'dimension_single_register':(N+1)*42*(F+1)}
    if args.numerical:result['eigensolver_transfer_vector_error']=numerical()
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
