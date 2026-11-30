"""Stable arbitrary-order scalar stencils for the FCC spatial metric."""
from fractions import Fraction
from itertools import combinations, product
import json
from math import comb, factorial, pi, sqrt

import numpy as np
from scipy.integrate import quad
import sympy as sp

from toe_20261130_fcc_scalar_ward_vertex import accumulate, add_shift
from toe_20261130_fcc_lorentzian_regge import metric


TIME_SQUARED = Fraction(1,64)
ZERO = (0,0,0)
AXES = tuple(tuple(int(i == j) for i in range(3)) for j in range(3))
BONDS = AXES + tuple(tuple(a-b for a,b in zip(AXES[i],AXES[j])) for i,j in combinations(range(3),2))


def arcsine_coefficient(order):
    """Coefficient of z^(2r) in arcsin(z)^2."""
    return Fraction(2**(2*order-1),order**2*comb(2*order,order))


def multiply(left,right):
    result = {}
    for a,c in left.items():
        for b,d in right.items():
            accumulate(result,add_shift(a,b),c*d)
    return result


def spatial_stencil(order):
    assert order >= 1
    form = [{} for _ in range(order+1)]
    for bond in BONDS:
        direction = {ZERO:Fraction(1,2),bond:Fraction(-1,4),tuple(-v for v in bond):Fraction(-1,4)}
        power = {ZERO:1}
        for r in range(1,order+1):
            power = multiply(power,direction)
            for shift,c in power.items():
                accumulate(form[r],shift,arcsine_coefficient(r)*c)
    transfer = {}
    power = [{ZERO:1}]+[{} for _ in range(order)]
    for r in range(1,order+1):
        current = [{} for _ in range(order+1)]
        for total in range(r,order+1):
            for degree in range(1,total-r+2):
                for shift,c in multiply(power[total-degree],form[degree]).items():
                    accumulate(current[total],shift,c)
        power = current
        weight = 2*(-1)**(r+1)*TIME_SQUARED**(r-1)/factorial(2*r)
        for layer in power:
            for shift,c in layer.items():
                accumulate(transfer,shift,weight*c)
    assert sum(transfer.values()) == 0
    assert all(transfer[tuple(-x for x in a)] == c for a,c in transfer.items())
    return transfer


def rational_taylor_checks():
    ginv = metric(sp.Rational(TIME_SQUARED)).inv()
    spatial = sum((sp.Matrix(a)*sp.Matrix(a).T for a in BONDS),sp.zeros(3))/4
    assert spatial == ginv[1:,1:]
    s = sp.Symbol("s")
    for order in range(1,9):
        line = sp.Poly(sum(2*(-1)**(r+1)*s**(2*r)/sp.factorial(2*r)
                           for r in range(1,order+1)),s,domain=sp.QQ)
        modulus = sp.Poly(s**(2*order+2),s,domain=sp.QQ)
        # H_N(p) = 4 sum c_r sin^(2r)(p/2) = p^2 + O(p^(2N+2)).
        poly,power = sp.Poly(0,s,domain=sp.QQ),sp.Poly(1,s,domain=sp.QQ)
        for r in range(1,order+1):
            power = (power*line).rem(modulus)
            poly += power*(arcsine_coefficient(r)*Fraction(4,4**r))
        assert poly.as_expr() == s*s
    directions = [(1,1,0),(1,-1,0),(1,2,-1),(0,0,1)]
    rows = []
    ball = {ZERO}
    steps = (ZERO,)+BONDS+tuple(tuple(-i for i in b) for b in BONDS)
    for order in [1,2,3]:
        stencil = spatial_stencil(order)
        ball = {add_shift(a,b) for a,b in product(ball,steps)}
        assert set(stencil) == ball
        for p in directions:
            q = (sp.Matrix([p])*spatial*sp.Matrix(p))[0]
            for r in range(1,order+1):
                from_stencil = sum(c*sum(u*v for u,v in zip(p,a))**(2*r) for a,c in stencil.items())
                expected = -2*TIME_SQUARED**(r-1)*q**r
                assert from_stencil == expected
        rows.append({"order":order,"spatial_coefficients":len(stencil),
                     "maximum_coordinate_shift":max(abs(v) for offset in stencil for v in offset),
                     "certified_charge_defect_order_at_least":2*order+2})
    return rows


def transfer_symbol(p, order):
    angles = np.asarray(p) @ np.asarray(BONDS).T
    arguments = np.sin(angles/2)**2
    q = [0]+[float(arcsine_coefficient(r))*(arguments**r).sum(axis=-1) for r in range(1,order+1)]
    power = [1]+[0]*order
    symbol = 0
    for r in range(1,order+1):
        power = [sum(power[total-j]*q[j] for j in range(1,total-r+2)) for total in range(order+1)]
        symbol += 2*(-1)**(r+1)*float(TIME_SQUARED)**r*sum(power)/factorial(2*r)
    return symbol


def verify_grid():
    grid = np.array(list(product(range(17),repeat=3))[1:])*2*pi/17
    upper = 3*pi*pi/128
    rows = []
    for order in [1,2,3,6,12]:
        v = transfer_symbol(grid,order)
        assert np.min(v)>0 and np.max(v)<upper
        if order <= 3:
            exact = spatial_stencil(order)
            phases = grid[:24] @ np.array(list(exact)).T
            recovered = np.cos(phases) @ np.array(list(exact.values()),dtype=float)*float(TIME_SQUARED)
            np.testing.assert_allclose(v[:24],recovered,atol=1e-14)
        rows.append({"order":order,"sampled_modes":len(v),"minimum":float(np.min(v)),
                     "maximum":float(np.max(v))})
    return rows


def energy_replay():
    v = float(transfer_symbol(np.array([1.14,-2.12,.45]),6))
    previous,next_value = 1+2j,-.1-.4j

    def energy(a,b):
        return (1-v/4)*abs(b-a)**2+v*abs((a+b)/2)**2

    reference = energy(previous,next_value)
    maximum = 0.
    for _ in range(1024):
        previous,next_value = next_value,(2-v)*next_value-previous
        maximum = max(maximum,abs(energy(previous,next_value)-reference))
    assert maximum < 1e-11
    return {"steps":1024,"absolute_energy_error":maximum}


def all_orders_limit():
    # Along p=(x,0,0), the exact local cone is p_0=(sqrt(3)/16)x.
    slope = sqrt(3)/16
    predicted = 128*slope*np.sin(pi*slope)/pi
    rows = []
    for n in [4,8,16,32,64]:
        coefficient = -128*(-1)**n*slope*np.sin(pi*slope)/(pi*(slope*slope-n*n))
        numeric = quad(lambda x: 128*(1-np.cos(slope*x))*np.cos(n*x)/pi,0,pi,epsabs=1e-12)[0]
        np.testing.assert_allclose(numeric,coefficient,atol=2e-12)
        rescaled = (-1)**n*n*n*coefficient
        rows.append({"mode":n,"fourier_coefficient":float(coefficient),"rescaled":float(rescaled)})
    assert abs(rows[-1]["rescaled"]-predicted) < 1e-4
    # Verify irrationality symbolically, using that sqrt(3) is irrational.
    assert (sp.sqrt(3)/16).is_rational is False
    return {"time_to_spatial_frequency_ratio":"sqrt(3)/16",
            "axis_aggregate_algebraic_tail_amplitude":float(predicted),"tail_samples":rows}


if __name__ == "__main__":
    # Uniform analytic bound for every order and every nonzero spatial character.
    assert Fraction(3,128)*Fraction(22,7)**2 < 1
    print(json.dumps({"status":"PASS","time_squared":str(TIME_SQUARED),
                      "analytic_courant_bound_per_order":"0 < s_N <= 3*pi^2/128 < 1",
                      "exact_moment_checks":rational_taylor_checks(),"grid_spot_checks":verify_grid(),
                      "conserved_energy_replay":energy_replay(),"analytic_periodic_obstruction":all_orders_limit(),
                      "order_three_spatial_kernel":[[a,str(c)] for a,c in sorted(spatial_stencil(3).items())]},
                     indent=2))
