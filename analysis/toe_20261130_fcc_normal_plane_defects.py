"""Check the normal-space defect resolvent and crossed FCC plane instability."""
from fractions import Fraction
from itertools import combinations
import json

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import digamma, erfc, gamma
import sympy as sp

from toe_20261130_fcc_helicity_bianchi_gluing import FCC


def boundary_response():
    rows = []
    time = .7
    for coupling in (-1., 0., .35, 2., 3.):
        kappa = coupling/2
        test_energy = -.4
        pole = 0.
        pole_heat = 0.
        if coupling > 0:
            bound_energy = 3-kappa*kappa
            pole = kappa/(bound_energy-test_energy)
            pole_heat = kappa*np.exp(-time*bound_energy)
        else:
            bound_energy = None

        def continuum_in_momentum(p):
            return 1/np.pi if coupling == 0 else 4*p*p/(np.pi*(coupling*coupling+4*p*p))

        spectral_resolvent = pole + quad(lambda p: continuum_in_momentum(p)/(3+p*p-test_energy),
                                         0, np.inf, epsabs=1e-12)[0]
        expected_resolvent = 1/(2*np.sqrt(3-test_energy)-coupling)
        spectral_heat = pole_heat + quad(lambda p: continuum_in_momentum(p)*np.exp(-time*(3+p*p)),
                                         0, np.inf, epsabs=1e-12)[0]
        expected_heat = np.exp(-3*time)/np.sqrt(4*np.pi*time)
        expected_heat += coupling/4*np.exp(-(3-kappa*kappa)*time)*erfc(-kappa*np.sqrt(time))
        np.testing.assert_allclose(spectral_resolvent, expected_resolvent, atol=2e-12)
        np.testing.assert_allclose(spectral_heat, expected_heat, atol=2e-12)
        rows.append({"coupling": coupling, "bound_energy": bound_energy,
                     "boundary_pole_weight": max(kappa, 0), "heat_at_time_0.7": float(spectral_heat)})
    return rows


def cross_plane_trace(angle, kappa, projected=False):
    """Trace density of a normalized centered bound state on another plane."""
    if angle == 0:
        return kappa
    sin_angle = np.sin(angle)
    cos_angle = np.cos(angle)

    def integrate_along_plane(v):
        radial = np.arcsinh(sin_angle*np.sinh(v))
        ch = np.cosh(radial)
        scale = np.cosh(v)/ch**2 * np.exp(-2*kappa*radial)
        if projected:
            cosine = cos_angle/ch
            scale *= (1+6*cosine**2+cosine**4)/8
        integral = quad(lambda u: (2/(1+np.cosh(v)*np.cosh(u)/ch))**4,
                        0, 25, epsabs=2e-12)[0]
        return scale*integral

    # Signed distance and coordinates along the intersection are independently even.
    return 3*kappa/np.pi * quad(integrate_along_plane, 0, 25, epsabs=2e-12)[0]


def perpendicular_trace(kappa, spin=2):
    profile_integral = 2*np.sqrt(np.pi)*gamma(2*spin)/gamma(2*spin+.5)
    radial_integral = digamma(kappa/2+.75)-digamma(kappa/2+.25)
    return kappa*(2*spin-1)/(4*np.pi)*profile_integral*radial_integral


def fcc_crossing():
    angles = [np.arccos(float(abs(FCC[0].dot(e))/(FCC[0].norm()*e.norm()))) for e in FCC[1:]]
    assert np.count_nonzero(np.isclose(angles, np.pi/2)) == 1
    assert np.count_nonzero(np.isclose(angles, np.pi/3)) == 4
    for i, j in combinations(range(6), 2):
        assert abs(FCC[i].dot(FCC[j])) in (0, 1)

    def variational(coupling, projected=False):
        kappa = coupling/2
        right = perpendicular_trace(kappa)/(8 if projected else 1)
        return 3-kappa*kappa-coupling*(4*cross_plane_trace(np.pi/3, kappa, projected)+right)

    low = []
    for g in [.05, .5, 1., 1.5, 2., 3., np.sqrt(12)]:
        kappa = g/2
        trace_right = cross_plane_trace(np.pi/2, kappa)
        trace_sixty = cross_plane_trace(np.pi/3, kappa)
        np.testing.assert_allclose(trace_right, perpendicular_trace(kappa), rtol=2e-10, atol=1e-12)
        np.testing.assert_allclose(cross_plane_trace(np.pi/2, kappa, True), trace_right/8, atol=2e-12)
        low.append({"coupling": g, "single_plane_protected_energy": 3-kappa*kappa,
                    "perpendicular_trace": trace_right, "sixty_degree_trace": trace_sixty,
                    "two_perpendicular_plane_energy_upper_bound": 3-kappa*kappa-g*trace_right,
                    "six_plane_energy_upper_bound": 3-kappa*kappa-g*(trace_right+4*trace_sixty),
                    "six_plane_projected_energy_upper_bound": variational(g, projected=True)})
    assert low[4]["six_plane_energy_upper_bound"] < 0
    assert low[5]["two_perpendicular_plane_energy_upper_bound"] < 0
    # At g=2 monotonicity in angle bounds every crossing by the perpendicular trace.
    rig_six = 2 - 10*48/(35*np.pi)*(4-np.pi)
    rig_two = .75 - 4.5*48/(35*np.pi)*(2-2*np.log(2))
    rig_projected = .75 - (15/8)*perpendicular_trace(1.5)
    assert rig_six < 0 and rig_two < 0 and rig_projected < 0
    projected_rational_upper = (Fraction(3, 4) -
                                Fraction(15, 8)*Fraction(72, 110)*(2-2*Fraction(6932, 10000)))
    assert projected_rational_upper < 0
    return {"samples": low, "six_plane_trial_zero": brentq(variational, 1, 2, xtol=1e-11),
            "six_plane_projected_trial_zero": brentq(lambda g: variational(g, True), 2, 3, xtol=1e-11),
            "analytic_six_plane_upper_bound_at_g_2": rig_six,
            "analytic_orthogonal_pair_upper_bound_at_g_3": rig_two,
            "analytic_six_projected_plane_upper_bound_at_g_3": rig_projected,
            "rational_six_projected_plane_upper_bound_at_g_3": str(projected_rational_upper),
            "six_plane_guaranteed_nonnegative_through_g": 3/(6*np.sqrt(2))}


def spin_universality():
    x, y = sp.symbols("x y", real=True)
    i = sp.I
    u = sp.Matrix([1, i, 0])
    axes = sp.eye(3)
    generators = [axes[:, a]*axes[:, 2].T - axes[:, 2]*axes[:, a].T for a in range(2)]
    rows = []
    for spin in range(1, 6):
        profile = y**spin*(x+i*y)**2
        dx = lambda f: y*sp.diff(f, x)-i*spin*f
        dy = lambda f: y*sp.diff(f, y)
        assert sp.expand(dx(profile)+i*dy(profile)) == 0
        assert sp.expand(-dx(dx(profile))-dy(dy(profile))+dy(profile)-spin*profile) == 0
        top = u
        for _ in range(spin-1):
            top = sp.kronecker_product(top, u)
        # Acting in each slot separately gives sum of one-slot squares and
        # the two-slot terms. The latter vanish since 1+i^2=0.
        assert sum((sp.kronecker_product(j*u, j*u) for j in generators), sp.zeros(9, 1)) == sp.zeros(9, 1)
        assert sum((-j*j*u for j in generators), sp.zeros(3, 1)) == u
        assert top.rows == 3**spin and top[0] == 1
        rows.append({"spin": spin, "curvature_threshold": spin+1,
                     "zero_pole_coupling": float(2*np.sqrt(spin+1))})
    return rows


if __name__ == "__main__":
    print(json.dumps({"status": "PASS", "single_plane": boundary_response(),
                      "fcc_intersections": fcc_crossing(),
                      "top_weight_spin_tower": spin_universality()}, indent=2))
