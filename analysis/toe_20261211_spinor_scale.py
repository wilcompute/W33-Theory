"""Spinor charging-gap bound and parameter sweep using existing virtual-path verifier."""
import json
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import numpy as np
from toe_20261211_anomalous_bath import run as original
import inspect

def run():
    # 10 normalized pair tensors mutually orthogonal, norm^2=16.
    # K <= 16 n_up n_down <= 16 floor(n^2/4), since the two-body
    # pair projector is bounded by identity. Particle-hole maps
    # K(n) -> K(32-n)+10(n-16), from sum [B,Bdag]=10(16-n).
    def direct(n):return 16*(n//2)*(n-n//2)
    def upper(n):return min(direct(n),direct(32-n)+10*(n-16),2560)
    assert all(upper(n)>=0 for n in range(33))
    def bound(U):
        mu=F(3*U+83,4)
        return min((U*(n-4)**2+mu*(n-4)-upper(n)+48,n) for n in range(33) if n!=4)
    threshold=next(U for U in range(1,12001) if bound(U)[0]>=20)
    assert threshold==99
    # Run exact same fifth-order path computation with new charging scale.
    source=inspect.getsource(original)
    results=[]
    for U in (12000,1000,250,99):
        ns=dict(original.__globals__)
        exec(source.replace('12000*(n-4)**2+36083/4*(n-4)',f'{U}*(n-4)**2+{3*U+83}/4*(n-4)'),ns)
        a=ns['run']();gap,n=bound(U)
        eps=F(1,1000)
        # ||Q+Qdag|| <= 5120 as in previous proof.
        results.append(dict(U=U,mu=str(F(3*U+83,4)),unperturbed_global_gap_lower=str(min(F(20),gap)),
            limiting_occupation=n,other_sector_gap_lower=str(gap),perturbed_global_gap_lower=str(min(F(20),gap)-10240*eps),
            Delta_minus=str(F(U+13,4)),quartic_coefficient=a['effective_Bdag_squared_coefficient'],residual=a['max_relative_resolvent_residual']))
    for a in results:a['amplification']=a['quartic_coefficient']/results[0]['quartic_coefficient']
    # A unitary change of down modes puts each B_a into 16 independent
    # pair pseudospins. Max eigenvalue of B_a^dag B_a is 8*9=72.
    # Any blocked singly occupied sites only lower this maximum.
    assert max(k*(17-k) for k in range(17))==72
    eps=F(1,200);improved_gap=20-2*1440*eps
    from toe_20261211_full_bath import run as bath
    src=inspect.getsource(bath)
    ns=dict(bath.__globals__)
    exec(src.replace('12000*(nc-4)**2+36083/4*(nc-4)','99*(nc-4)**2+95*(nc-4)').replace('(5.,15.,30.)','(.5,1.,2.)'),ns)
    small=ns['run']()
    # Compare vacuum->normalized invariant quartet coupling to the signed
    # one-particle fourth-order shift, not to a many-body gap.
    ratio=results[-1]['quartic_coefficient']*float(eps)*np.sqrt(7680)/abs(small['addition_coefficients'][4])
    return dict(minimum_integer_U_certified_for_gap20=threshold,rows=results,pair_operator_norm_squared_bound=72,
        quartic_hermitian_norm_bound=1440,epsilon=str(eps),improved_perturbed_gap_bound=str(improved_gap),
        reduced_U_full_bath=small,anomalous_to_signed_addition_coefficient_ratio=ratio,
        scope='unchanged quartic cluster, exact bound; leading perturbative coefficients numerical; no finite epsilon full bath spectrum')
if __name__=='__main__':print(json.dumps(run(),indent=2))
