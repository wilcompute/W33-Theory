"""Fusion-independent endpoint-controlled CZ: exact signal blocks and coherent flag bound."""
from fractions import Fraction as F
from math import sqrt
import numpy as np
import json

def run():
    c=[F(1),F(1,2),F(1,5),F(-1,30),F(0)];sign=[1,-1,1,1,-1]
    rows=[];I=np.eye(2);R=np.diag([1,-1]);k=10
    for C,s in zip(c,sign):
        aa=[s*x for x in (1,-C,-C,C*C-C/2)]
        ff=[int(abs(x)==1) for x in aa]
        marked=[int(not ff[j] and ff[j^3]) for j in range(4)]
        assert marked==[0,0,0,1]
        assert all(abs(x)==1 or abs(x)<=F(1,2) for x in aa)
        errors=[]
        for x in aa:
            a=float(x);S=np.array([[a,sqrt(max(0,1-a*a))],[sqrt(max(0,1-a*a)),-a]])
            W=R@S
            assert np.linalg.norm(W.T@W-I)<1e-14
            # Exact all-zero branch of k Hadamard tests controlled W^2.
            A=(I+W@W)/2
            assert np.linalg.norm(A-a*W)<1e-14
            success=np.linalg.matrix_power(A,k)
            assert np.linalg.norm(success.T@success-(a**(2*k))*I)<1e-13
            # Compute flag if every scratch bit zero, then reverse the tests.
            # Wrong-flag amplitude error norm sqrt(2) |a|^k interior, zero endpoints.
            errors.append(0 if abs(x)==1 else sqrt(2)*abs(a)**k)
        rows.append(dict(swap_eigenvalues=list(map(str,aa)),endpoint_bits=ff,opposite_corner_bits=[ff[j^3] for j in range(4)],
            CZ_marked=marked,max_flag_error=max(errors)))
    # Two flags then reverse both: four compute/uncompute operations.
    # Each flag uses k controlled W^2, its inverse, or 4k W queries.
    bound=4*sqrt(2)*2**(-k)
    assert bound<.01 and 4*sqrt(2)*2**(-(k-1))>.01
    # Positive LCU polynomial in z=W^2. For a=0 use (1+z)/2.
    # For nonzero interior a, z eigenvalues are roots of
    # z^2-2(2a^2-1)z+1, normalized at z=1.
    def mul(p,q):
        r=[F(0)]*(len(p)+len(q)-1)
        for i,x in enumerate(p):
            for j,y in enumerate(q):r[i+j]+=x*y
        return r
    def factor(a):
        if a==0:return [F(1,2),F(1,2)]
        return [F(1,4)/(1-a*a),(1-2*a*a)/(2*(1-a*a)),F(1,4)/(1-a*a)]
    interiors=sorted({abs(F(a)) for row in rows for a in row['swap_eigenvalues'] if abs(F(a))!=1})
    assert interiors==[0,F(4,225),F(1,30),F(3,50),F(1,5),F(1,2)]
    def make(roots):
        p=[F(1)]
        for a in roots:p=mul(p,factor(a))
        assert min(p)>=0 and sum(p)==1
        return p
    def check(roots):
        p=make(roots);d=len(p)-1;amps=[]
        for a in interiors:
            # Absolute magnitude of each normalized quadratic on unit circle
            # is |a²-b²|/(1-b²), linear zero factor magnitude |a|.
            amp=F(1)
            for b in roots:amp*=a if b==0 else abs(a*a-b*b)/(1-b*b)
            amps.append(amp)
            z=complex(2*float(a*a)-1,2*float(a)*sqrt(1-float(a*a)))
            assert abs(abs(sum(float(v)*z**j for j,v in enumerate(p)))-float(amp))<1e-12
        return dict(degree=d,coefficients=list(map(str,p)),max_interior_amplitude=str(max(amps)),
            full_state_error_bound=4*sqrt(2)*float(max(amps)),controlled_walk_queries=16*d,
            prepare_scratch_qubits=d.bit_length(),flag_qubits=2)
    exact=check(interiors);approx=check([F(0),F(1,5),F(1,2)])
    assert exact['degree']==11 and exact['full_state_error_bound']==0
    assert approx['degree']==5 and approx['full_state_error_bound']<.01
    # Reuse prior complete four-adjoint Casimir spectrum certificate.
    shifts=[-30,18,30,32,42,50,60,63,66,68,70,75,82,84,90,94,96,98,102]
    assert all(x%13 for x in shifts) and all(x%64 for x in shifts)
    # Coherently compute both modular residues, phase on both zero, uncompute.
    # Each controlled global filter uses 4 compute/uncompute sets of powers.
    for entry in (exact,approx):
        n=entry['controlled_walk_queries'];entry['controlled_total_Casimir_calls_mod13']=16*n
        entry['controlled_total_Casimir_calls_mod64']=24*n
        entry['mod13_absolute_Casimir_time_over_pi']=str(F(120*n,13))
        entry['mod64_absolute_Casimir_time_over_pi']=str(F(63*n,8))
    return dict(rows=rows,test_repetitions=k,controlled_walk_queries=16*k,
        positive_LCU_exact=exact,positive_LCU_approximate=approx,
        controlled_swap_queries=16*k,controlled_sector_reflection_queries=16*k,
        max_full_state_error_bound=bound,leakage_probability_bound=bound**2,
        test_scratch_qubits=k,flag_qubits=2,prior_reflection_queries=106244848,
        scope='coherent controlled physical swap and global sector reflection available; logical X extended unitarily; ideal ancillas; no actual hardware synthesis or Casimir filter gate counts')
if __name__=='__main__':print(json.dumps(run(),indent=2))
