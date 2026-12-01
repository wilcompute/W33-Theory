"""Exact elastic FCC collisions and the soft spin-2 Ward charge test."""
from fractions import Fraction
from functools import lru_cache
import json
from math import factorial

import sympy as sp

from toe_20261130_fcc_scalar_cone import TIME_SQUARED, arcsine_coefficient, spatial_stencil


FIRST = (2,1,0)
SECOND = (2,3,4)
RAYS = (FIRST,SECOND)
G = sp.eye(3)+sp.ones(3)
TWIST = sp.Matrix([[0,0,1],[1,0,0],[0,1,0]])
ONE = sp.ones(3,1)


def momentum_checks():
    a,b = map(sp.Matrix,RAYS)
    inverse = G.inv()
    assert TWIST*(a+b) == a+b and TWIST.T*inverse*TWIST == inverse
    assert TWIST*a != a and TWIST*b != b
    assert [p.dot(inverse*p) for p in (a,b)] == [sp.Rational(11,4),sp.Rational(35,4)]
    # The continuum mixed-species Ward matrix has kernel (1,1).
    difference = sp.Matrix.hstack(a-TWIST*a,b-TWIST*b)
    assert difference.rank() == 1 and difference.nullspace() == [sp.Matrix([1,1])]
    # Continuum Einstein exchange of identical massless scalars is nonzero here.
    s = (sp.sqrt(sp.Rational(11,4))+sp.sqrt(sp.Rational(35,4)))**2-(a+b).dot(inverse*(a+b))
    t = -(a-TWIST*a).dot(inverse*(a-TWIST*a))
    u = -s-t
    assert s>0 and t<0 and u<0
    exchange = s*u/t+s*t/u+t*u/s
    assert exchange>0
    return {"s":str(sp.simplify(s)),"t":str(t),"u":str(sp.simplify(u)),
            "nonzero_tree_exchange_factor":float(exchange)}


@lru_cache(maxsize=1)
def cayley_phases():
    # q = (1+i/10)/(1-i/10) = (99+20i)/101.
    phases = [(Fraction(1),Fraction(0))]
    for _ in range(50):
        a,b = phases[-1]
        phases.append(((99*a-20*b)/101,(20*a+99*b)/101))
    return phases


def exact_charge_on_collision(stencil,m):
    spatial_symbol = Fraction(0)
    gradient = [Fraction(0)]*3
    phases = cayley_phases()
    for a,c in stencil.items():
        exponent = sum(i*j for i,j in zip(a,m))
        cosine,sine = phases[abs(exponent)]
        if exponent < 0:
            sine = -sine
        spatial_symbol += c*(cosine-1)
        for i in range(3):
            gradient[i] -= c*a[i]*sine
    s = spatial_symbol*TIME_SQUARED
    assert 0 < s < 1
    # The temporal phase is on the positive-frequency shell by construction.
    # P0=sin(theta), with its square rational in the spatial characters.
    return s*(1-s/4), G*sp.Matrix(gradient)/2


def coefficient_certificate(stencil,order):
    t = sp.Symbol("t",real=True)
    rays = tuple(map(sp.Matrix,RAYS))
    spatial_charges = []
    normalized_charges = []
    for p in rays:
        series = sp.zeros(3,1)
        spatial_symbol = 0
        for r in range(order+1):
            power = 2*r+1
            moment = sum((c*sp.Matrix(a)*p.dot(a)**power for a,c in stencil.items()),sp.zeros(3,1))
            series += -(-1)**r*G*moment*t**power/(2*factorial(power))
            scalar_moment = sum(c*p.dot(a)**(power+1) for a,c in stencil.items())
            spatial_symbol += (-1)**(r+1)*scalar_moment*t**(power+1)/factorial(power+1)
        assert series.diff(t).subs(t,0) == p
        spatial_charges.append(series)
        # θ/sin θ = (1/u)·d(θ²)/dS, θ²=4 arcsin²(sqrt(uS)/2).
        multiplier = sum(4*j*arcsine_coefficient(j)*TIME_SQUARED**(j-1)*spatial_symbol**(j-1)/4**j
                         for j in range(1,order+2))
        multiplier = sp.series(multiplier,t,0,2*order+1).removeO()
        normalized_charges.append((multiplier*series).applyfunc(
            lambda f: sp.series(f,t,0,2*order+2).removeO().expand()))
    a,b = spatial_charges
    difference_a,difference_b = TWIST*a-a,TWIST*b-b
    area = sp.Poly(sp.det(sp.Matrix.hstack(ONE,difference_a,difference_b)),t)
    leading = 2*order+2
    assert all(area.nth(i)==0 for i in range(leading)) and area.nth(leading)
    time_factor = (3*sp.sqrt(11)-sp.sqrt(35))/16
    mismatch = (a+b-TWIST*(a+b)).applyfunc(sp.expand)
    mismatch_order = min(k for k in range(2*order+2) if any(expr.coeff(t,k) for expr in mismatch))
    a_bar,b_bar = normalized_charges
    normalized_mismatch = (a_bar+b_bar-TWIST*(a_bar+b_bar)).applyfunc(sp.expand)
    assert all(all(expr.coeff(t,k)==0 for expr in normalized_mismatch) for k in range(leading-1))
    assert any(expr.coeff(t,leading-1) for expr in normalized_mismatch)
    return {"spatial_difference_area_leading_order":leading,
            "spatial_difference_area_coefficient":str(area.nth(leading)),
            "four_charge_determinant_leading_order":leading+2,
            "four_charge_determinant_leading_coefficient":str(sp.simplify(time_factor*area.nth(leading))),
            "canonical_equal_charge_defect_leading_order":mismatch_order,
            "energy_normalized_equal_charge_defect_leading_order":leading-1,
            "energy_normalized_equal_charge_defect_leading_vector":
                [str(expr.coeff(t,leading-1)) for expr in normalized_mismatch]}


def test_collision(order):
    stencil = spatial_stencil(order)
    t1,a = exact_charge_on_collision(stencil,FIRST)
    t2,b = exact_charge_on_collision(stencil,SECOND)
    assert exact_charge_on_collision(stencil,tuple(TWIST*sp.Matrix(FIRST))) == (t1,TWIST*a)
    assert exact_charge_on_collision(stencil,tuple(TWIST*sp.Matrix(SECOND))) == (t2,TWIST*b)
    delta_a,delta_b = TWIST*a-a,TWIST*b-b
    signed_area = sp.det(sp.Matrix.hstack(ONE,delta_a,delta_b))
    diagonal_a,diagonal_b = sum(a)/3,sum(b)/3
    invariant = diagonal_b**2*t1-diagonal_a**2*t2
    assert signed_area and invariant
    determinant = signed_area*(diagonal_b*sp.sqrt(t1)-diagonal_a*sp.sqrt(t2))
    assert determinant.evalf(20) > 0
    residual = -(delta_a+delta_b)
    assert residual.dot(residual) > 0
    return {"order":order,"conserved_momentum_and_energy":True,
            "normalized_ward_charge_columns_rank":4,
            "exact_rational_area_nonzero":True,
            "exact_rational_invariant_minor_squares_difference_nonzero":True,
            "four_charge_determinant":float(determinant),
            "equal_coupling_charge_defect_norm":float(sp.sqrt(residual.dot(residual))),
            **coefficient_certificate(stencil,order)}


if __name__ == "__main__":
    invariants = momentum_checks()
    print(json.dumps({"status":"PASS","incoming_primitive_ray_momenta":RAYS,
                      "outgoing_generated_by":"cyclic permutation (x,y,z) -> (z,x,y)",
                      "primitive_phase":"(99+20i)/101",
                      "continuum_two_species_universality_kernel":[1,1],
                      "continuum_scalar_exchange_control":invariants,
                      "elastic_collision_cases":[test_collision(n) for n in (1,2,3)]},indent=2))
