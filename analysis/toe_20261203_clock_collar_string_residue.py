"""Clock-capped gluing and finite-level string residue controls."""
import json
from math import ceil, e, exp, pi, sin

import mpmath as mp
import numpy as np
from scipy.integrate import quad
import sympy as sp

from toe_20261201_fcc_high_band_memory import (
    BETA, GEOMETRIC, SLOPE, THRESHOLD, WIDTH, scaled_density,
)


def log_partition(exponents):
    return float(-np.log(-np.expm1(-exponents)).sum())


def clock_collar():
    # E=dGamma(n) is the collar generator. Q=dGamma(n^-p) is the
    # clock above its summable positive vacuum value.
    p, tau, cap = 2., .7, .3
    asymptotic = pi*pi/6
    coefficient = pi/sin(pi/(p+1))
    rows = []
    for beta in [1e-2,1e-3,1e-4,1e-5,2e-6]:
        energies = np.arange(1,ceil(42/beta)+1,dtype=float)
        cutoff = ceil((2/(p*beta*cap))**(1/p))
        full = log_partition(beta*energies)
        weighted = log_partition(beta*energies+tau*energies**(-p))
        # The Markov lower bound uses the Gibbs ensemble of modes n>cutoff.
        lower = log_partition(beta*energies[cutoff:])-np.log(2)
        rows.append({"collar_beta":beta,"excluded_low_modes_for_lower_bound":cutoff,
                     "clock_damping_loss_over_asymptotic":
                         (full-weighted)/(coefficient*(tau/beta)**(1/(p+1))),
                     "beta_log_sharp_cap_lower":float(beta*lower),
                     "beta_log_sharp_cap_upper":beta*full})
    assert abs(rows[-1]["clock_damping_loss_over_asymptotic"]-1)<.06
    assert rows[-1]["beta_log_sharp_cap_lower"]>.97*asymptotic
    return {"clock_power":p,"clock_cap_above_vacuum":cap,"clock_damping":tau,
            "sharp_cap_leading_coefficient":asymptotic,
            "soft_damping_subleading_coefficient":coefficient,"controls":rows}


def string_residue():
    t = sp.symbols("t")
    for count in range(1,9):
        factors = sp.prod((n+1)*(n+t)*(n-1-t)/((n-1)*(n-t)*(n+1+t))
                          for n in range(2,count+1))
        residue = 2*factors/((1-t)*(2+t))
        expected = count*(count+1)/((count-t)*(count+1+t))
        assert sp.cancel(residue-expected)==0

    with mp.workdps(65):
        rows = []
        for count in [1,2,4,16,64,256]:
            def weighted_legendre(z, spin):
                return 4*count*(count+1)*mp.legendre(spin,z)/((2*count+1)**2-z*z)

            spins = [0,2,4,6,8]
            coefficients = [(2*spin+1)*mp.quad(lambda z:weighted_legendre(z,spin),[0,1])
                            for spin in spins]
            assert all(value>0 for value in coefficients)
            errors = [mp.zeta(s)-mp.fsum(mp.mpf(n)**(-s) for n in range(1,count+1))
                      for s in [3,5,9]]
            rows.append({"mass_levels":count,"crossed_pole_angular_coordinate":2*count+1,
                         "legendre_coefficients":[float(x) for x in coefficients],
                         "forward_zeta_tail":[float(x) for x in errors]})
        assert rows[-1]["legendre_coefficients"][0]>.99999
        assert rows[-1]["legendre_coefficients"][1]<3e-6
    return {"spins":spins,"forward_zeta_indices":[3,5,9],"controls":rows}


def fcc_spectral_jump():
    density_coefficient = GEOMETRIC*2*THRESHOLD/sin(THRESHOLD)*2*e/(WIDTH*SLOPE**2)
    rows = []
    for delta in [.001,.00025,.0000625,.000015625]:
        def scaled(y):
            r = delta/(1+y*delta/BETA)
            return exp(-y)*scaled_density(r)*r*r/(density_coefficient*delta**4)

        # Removing exp(-beta/delta) avoids underflow close to the edge.
        ratio = quad(scaled,0,60,epsabs=1e-11)[0]
        rows.append({"edge_detuning":delta,"cumulative_measure_over_leading":ratio})
    assert abs(rows[-1]["cumulative_measure_over_leading"]-1)<.01
    return {"controls":rows}


if __name__=="__main__":
    print(json.dumps({"status":"PASS","clock_collar":clock_collar(),
                      "finite_level_string_residue":string_residue(),
                      "fcc_forward_measure_surrogate":fcc_spectral_jump()},indent=2))
