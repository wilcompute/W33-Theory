"""Exact zero-energy coarse-graining covariance and uniqueness of endpoint clock dressing."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sympy as sp
import numpy as np
import json

def uniqueness():
    vals=[1,4,9,16,25];tests=0;fail=0;reversal=0
    for x,y,z in product(vals,repeat=3):
        geom=lambda a,b:sp.sqrt(a*b)
        arith=lambda a,b:F(a+b,2)
        assert geom(x,z)*geom(z,y)/z==geom(x,y)
        if arith(x,z)*arith(z,y)/z!=arith(x,y):fail+=1
        if x==y:
            assert geom(x,z)**2/z==x
            reversal+=1
        tests+=1
    return {'coarse_graining_triples':tests,'geometric_mean_failures':0,'arithmetic_mean_failures':fail,
            'backtracking_unique_force_cases':reversal,'explicit_arithmetic_counterexample':'(1,4,9): 65/18 != 5/2'}

def schur():
    rng=np.random.default_rng(177);exact=0;finites=0;norms=0;energy_changed=0
    for r,a in ((1,1),(2,2),(3,3),(4,2)):
        for _ in range(6):
            K=sp.Matrix(rng.integers(-3,4,(a,a)).tolist());C=K.T*K+2*sp.eye(a)
            A=sp.Matrix(rng.integers(-4,5,(r,r)).tolist());A=A+A.T
            B=sp.Matrix(rng.integers(-2,3,(r,a)).tolist());H=A.row_join(B).col_join(B.T.row_join(C))
            sR=sp.diag(*[int(i) for i in rng.integers(1,5,r)]);sA=sp.diag(*[int(i) for i in rng.integers(1,5,a)])
            S=sp.diag(sR,sA);L=S*H*S
            def cond(E):
                return L[:r,:r]-E*sp.eye(r)-L[:r,r:]*(L[r:,r:]-E*sp.eye(a)).inv()*L[r:,:r]
            bare=A-B*C.inv()*B.T
            assert cond(0)==sR*bare*sR;exact+=1
            e=sp.Rational(1,3)
            red=sR*(A-B*(C-e*sA.inv()**2).inv()*B.T)*sR-e*sp.eye(r)
            assert cond(e)==red;finites+=1
            # norm of reconstructed full vector = negative derivative Schur pencil.
            z=sp.Matrix([int(i) for i in rng.integers(-2,3,r)])
            w=-(L[r:,r:]-e*sp.eye(a)).inv()*L[r:,:r]*z
            norm=(z.T*z+w.T*w)[0]
            normal=sp.eye(r)+L[:r,r:]*(L[r:,r:]-e*sp.eye(a)).inv()**2*L[r:,:r]
            assert norm==(z.T*normal*z)[0];norms+=1
            if red!=(sR*(A-B*(C-e*sp.eye(a)).inv()*B.T)*sR-e*sp.eye(r)):energy_changed+=1
    return {'random_rational_schur_zero_energy_covariances':exact,'finite_energy_Feshbach_identities':finites,
            'exact_reconstruction_norm_identities':norms,'finite_energy_auxiliary_clock_dependence_detected':energy_changed}

def dynamic_norm():
    # Positive diagonal lapse N(t) with connection. Canonical phi=N^-1/2 psi.
    rng=np.random.default_rng(51);maxres=0
    for _ in range(40):
        n=8;s=rng.uniform(.5,2,n);ds=rng.normal(size=n);Z=rng.normal(size=(n,n));H=Z+Z.T
        phi=rng.normal(size=n)+1j*rng.normal(size=n);psi=s*phi
        # i psi_dot = N H psi + i dotS/S psi
        pdot=-1j*s*s*(H@psi)+ds/s*psi
        phidot=pdot/s-ds/s*phi
        target=-1j*s*(H@(s*phi));maxres=max(maxres,np.max(abs(phidot-target)))
    assert maxres<1e-12
    return float(maxres)
def main():
    out={'endpoint_uniqueness':uniqueness(),'coarse_graining':schur(),'dynamic_weighted_norm_connection_residual':dynamic_norm()}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',out)
if __name__=='__main__':main()
