"""Resolve the three FCC tensor saddles at the antipodal two-plus-two split."""
import json
from math import cos, pi, sin, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
import sympy as sp

from toe_20261201_fcc_smooth_exact_cone import B, U, bond_energy


PHASE = sqrt(4*U)
MULTIPLICITY = 3


def check_chart():
    first, second, gap, scale = sp.symbols("u v s t", real=True)
    q = first**2+second**2+2+2*sp.cos(gap)*sp.cos(first)*sp.cos(second)
    scaled = q.subs({first:first*scale, second:second*scale, gap:gap*scale**2})
    leading = sp.series(scaled, scale, 0, 5).removeO().coeff(scale, 4)
    assert sp.expand(leading-(first**4+second**4)/12-first**2*second**2/2+gap**2)==0
    for u,v,s in [(.16,.12,.19),(-.08,.19,-.23),(.03,-.18,.13)]:
        coords = np.array([2*u,pi+s+u+v,pi+s+u-v])
        for roll in range(3):
            angles = B@np.roll(coords, roll)
            value = bond_energy(angles)[0].sum()/4
            np.testing.assert_allclose(value, u*u+v*v+2+2*cos(s)*cos(u)*cos(v),
                                       atol=2e-15, rtol=0.)
    return str(leading)


def log_coefficient():
    angular = 8*quad(lambda a: 1/sqrt((cos(a)**4+sin(a)**4)/12
                                              +(cos(a)*sin(a))**2/2), 0, pi/4)[0]
    return MULTIPLICITY*(2*PHASE/sin(PHASE))*angular/(2*pi)**3


def density(phase, radius):
    eta = (phase-PHASE)*(phase+PHASE)/U

    def radial(angle):
        c,s = cos(angle),sin(angle)

        def excess(y):
            u,v = sqrt(y)*c,sqrt(y)*s
            su,sv = sin(u/2)**2,sin(v/2)**2
            return (u*u-4*su)+(v*v-4*sv)+8*su*sv

        low = brentq(lambda y: excess(y)-eta, 0, radius**2, xtol=1e-15) if eta>0 else 0.

        def integral(t):
            y = low+t*t
            u,v = sqrt(y)*c,sqrt(y)*s
            g = cos(u)*cos(v)
            diff = excess(y)-eta
            # y=r^2 and y-low=t^2 absorb the radial fold. The other
            # Jacobian is the sum for both signs of the normal phase gap.
            return t/sqrt(diff*(g-diff/4))

        return quad(integral, 0, sqrt(radius**2-low), epsabs=1e-7)[0]

    return MULTIPLICITY*4*(2*phase/sin(phase))*8*quad(radial, 0, pi/4)[0]/(2*pi)**3


if __name__ == "__main__":
    leading = check_chart()
    coefficient = log_coefficient()
    rows = []
    for radius in [.22,.28]:
        for sign in [-1,1]:
            # All normal roots are within |s|<.25, so the control contains
            # both roots of the exact saddle in the original bond chart.
            phases = [PHASE+sign*detuning for detuning in [1e-6,1e-7,1e-8]]
            values = [density(phase, radius) for phase in phases]
            ratios = np.diff(values)/(np.log(10)*coefficient)
            assert abs(ratios[-1]-1)<.015
            rows.append({"chart_radius":radius, "side":sign,
                         "density":values, "log_slope_over_leading":ratios.tolist()})
    print(json.dumps({"status":"PASS", "phase":PHASE, "saddles":MULTIPLICITY,
                      "weighted_leading_Q_minus_4":leading, "log_coefficient":coefficient,
                      "localized_complex_time_amplitude":pi*coefficient,
                      "detunings":[1e-6,1e-7,1e-8], "controls":rows}, indent=2))
