"""Test the FCC scalar Ward generators on exact flat-background Killing fields."""
from fractions import Fraction
from itertools import combinations, product
import json

import numpy as np
from scipy.optimize import brentq
import sympy as sp
from sympy.polys.matrices import DomainMatrix

from toe_20261130_fcc_scalar_ward_vertex import (
    TIME_SQUARED, accumulate, add_shift, metric, stencil_and_bare_vertex,
)


DIM = 4


def generators(kinetic):
    g = metric(TIME_SQUARED)
    d = [{} for _ in range(DIM)]
    for offset, coefficient in kinetic.items():
        vector = -g*sp.Matrix(offset)/2
        for i,component in enumerate(vector):
            accumulate(d[i],offset,Fraction(component)*coefficient)
    assert sp.Matrix(DIM,DIM,lambda i,j: sum(value*a[j] for a,value in d[i].items())) == sp.eye(DIM)
    generators = []
    for i,j in combinations(range(DIM),2):
        skew = sp.zeros(DIM)
        skew[i,j],skew[j,i] = 1,-1
        rotation = g.inv()*skew
        assert rotation.T*g+g*rotation == sp.zeros(DIM)
        generators.append(((i,j),rotation))
    return d, generators


def commutator_multipliers(d, rotation):
    """[affine Killing generator, translation] as an exact diagonal Fourier operator."""
    affine = [{} for _ in range(DIM)]
    for i,j in product(range(DIM),repeat=2):
        weight = Fraction(rotation[j,i])
        if weight:
            for offset,coefficient in d[j].items():
                accumulate(affine[i],offset,weight*coefficient)
    result = [{} for _ in range(DIM)]
    for i,j in product(range(DIM),repeat=2):
        for b,coefficient_b in d[i].items():
            if b[j]:
                for a,coefficient_a in affine[j].items():
                    accumulate(result[i],add_shift(a,b),-coefficient_a*coefficient_b*b[j])
    return result


def off_shell_columns(d, multipliers):
    exponents = sorted(set().union(*(set(row) for row in d),
                                    *(set(m) for rotation in multipliers for m in rotation)))
    translation = sp.Matrix([[row.get(exp,0) for row in d] for exp in exponents])
    # An independent candidate translation bracket may be used for each input translation.
    possible = sp.diag(*(translation for _ in range(DIM)))
    commutators = sp.Matrix([[rotation[i].get(exp,0) for rotation in multipliers]
                             for i in range(DIM) for exp in exponents])
    return possible, commutators


def shell_remainder(row, point, modulus, t):
    time_terms = {}
    for powers,c in row.items():
        term = c
        for x,n in zip(point,powers[1:]):
            term *= x**n
        accumulate(time_terms,powers[0],term)
    # t is a unit in the quotient since the shell modulus has nonzero constant.
    domain = modulus.domain
    direct_t = sp.Poly(t,t,domain=domain)
    inverse_t = sp.invert(direct_t,modulus)
    remainder = sp.Poly(0,t,domain=domain)
    for power,c in time_terms.items():
        base = direct_t if power >= 0 else inverse_t
        remainder = (remainder+c*base**abs(power)).rem(modulus)
    return [remainder.nth(0),remainder.nth(1)]


def on_shell_columns(kinetic,d,multipliers,physical=False):
    t = sp.Symbol("t")
    samples = [(2,1,1),(1,2,1),(1,1,2),(2,3,1),(2,1,3),(1,2,3),(2,3,5),(3,5,2)]
    domain = sp.QQ_I if physical else sp.QQ
    translations, evaluated = [], []
    for point in samples:
        if physical:
            values = [sp.I*sp.Rational(v-1,20) for v in point]
            point = tuple(sp.expand_complex((1+v)/(1-v)) for v in values)
        else:
            point = tuple(map(Fraction,point))
        shell = sp.Poly(sum(c*t**(offset[0]+1)*sp.prod(x**n for x,n in zip(point,offset[1:]))
                            for offset,c in kinetic.items()), t,domain=domain)
        assert shell.degree() == 2 and shell.nth(0) and shell.gcd(shell.diff()).degree() == 0
        if physical:
            a,b,c = shell.all_coeffs()
            assert c == a.conjugate() and b == b.conjugate()
            assert sp.expand(4*a*c-b*b) > 0
        translations.extend(sp.Matrix([shell_remainder(row,point,shell,t) for row in d]).T.tolist())
        evaluated.append([[shell_remainder(row,point,shell,t) for row in rotation]
                          for rotation in multipliers])
    possible = sp.diag(*(sp.Matrix(translations) for _ in range(DIM)))
    commutators = sp.Matrix([[ev[j][i][coefficient] for j in range(len(multipliers))]
                             for i in range(DIM) for ev in evaluated for coefficient in range(2)])
    return possible, commutators, samples


def infrared_test(d, rotations, multipliers):
    # Check the ordinary affine bracket at first order and the first cubic correction.
    count = 0
    power = (1,2,-1,3)
    for (_,rotation),m in zip(rotations,multipliers):
        for i,row in enumerate(m):
            difference = row.copy()
            for j in range(DIM):
                for offset,value in d[j].items():
                    accumulate(difference,offset,Fraction(rotation[j,i])*value)
            assert sum(difference.values()) == 0
            assert all(sum(value*offset[j] for offset,value in difference.items()) == 0 for j in range(DIM))
            assert all(value == -difference.get(tuple(-v for v in offset),0) for offset,value in difference.items())
            if sum(value*sum(a*b for a,b in zip(offset,power))**3 for offset,value in difference.items()):
                count += 1
    assert count > 0
    return count


def shell_charge_casimir(kinetic, quartic_improved=False):
    g_exact = metric(TIME_SQUARED)
    inv_exact = g_exact.inv()
    g = np.asarray(g_exact,dtype=float)
    inverse = np.asarray(inv_exact,dtype=float)
    offsets = np.array(list(kinetic))
    coefficients = np.array(list(kinetic.values()),dtype=float)
    rays = [sp.Matrix([sp.Rational(1,8),1,1,0]),
            sp.Matrix([sp.Rational(1,8),1/sp.sqrt(2),-1/sp.sqrt(2),0])]
    results = []
    for ray in rays:
        assert ray.dot(inv_exact*ray) == 0
        quartic = sp.simplify(sum(value*ray.dot(offset)**4/24 for offset,value in kinetic.items()))
        assert bool(quartic) != quartic_improved
        q = np.array(ray,dtype=float).ravel()
        samples = []
        for scale in [.15,.075,.0375]:
            p = q*scale

            def shell(temporal):
                phase = offsets @ np.r_[temporal,p[1:]]
                return (-2*np.sin(phase/2)**2) @ coefficients

            p[0] = brentq(shell,.95*p[0],1.05*p[0],xtol=2e-16)
            charge = -g @ (offsets.T @ (coefficients*np.sin(offsets@p)))/2
            invariant = charge @ inverse @ charge
            samples.append({"scale":scale,"charge_casimir_over_scale_four":float(invariant/scale**4)})
        expected = float(3*quartic)
        assert abs(samples[-1]["charge_casimir_over_scale_four"]-expected) < .002
        results.append({"null_ray":[str(x) for x in ray],"kinetic_quartic":str(quartic),
                        "leading_physical_charge_casimir":str(3*quartic),"samples":samples})
    if not quartic_improved:
        assert sp.Rational(results[0]["kinetic_quartic"])*sp.Rational(results[1]["kinetic_quartic"]) < 0
    return results


def improve_scalar_kinetic(kinetic):
    momenta = sp.symbols("p:4")
    p = sp.Matrix(momenta)
    quadratic = p.dot(metric(TIME_SQUARED).inv()*p)
    quartic = sp.expand(sum(c*p.dot(a)**4/24 for a,c in kinetic.items()))
    quotient,remainder = sp.div(quartic,quadratic,momenta[0])
    assert sp.Poly(remainder,momenta[0]).degree() == 1
    improved = kinetic.copy()
    # Each quartic sine monomial has four factors 1/(2i), whose product is 1/16.
    for powers,c in sp.Poly(remainder,*momenta).terms():
        axes = [i for i,count in enumerate(powers) for _ in range(count)]
        assert len(axes) == 4
        for signs in product((-1,1),repeat=4):
            a = tuple(sum(sign for axis,sign in zip(axes,signs) if i == axis) for i in range(DIM))
            weight = signs[0]*signs[1]*signs[2]*signs[3]
            accumulate(improved,a,-Fraction(c)*weight/16)
    assert all(abs(a[0]) <= 1 for a in improved)
    assert all(value == improved[tuple(-v for v in a)] for a,value in improved.items())
    assert sp.expand(sum(c*p.dot(a)**4/24 for a,c in improved.items())-quotient*quadratic) == 0
    assert sp.expand(-sum(c*p.dot(a)**2/2 for a,c in improved.items())-quadratic) == 0
    assert sum(improved.values()) == 0
    return improved


def improved_grid(kinetic, side):
    spatial = 2*np.pi*np.array(list(product(range(side),repeat=3))[1:])/side
    stencil = np.array(list(kinetic))
    weights = np.array(list(kinetic.values()),dtype=float)
    phases = np.exp(1j*spatial@stencil[:,1:].T)
    positive = stencil[:,0] == 1
    zero = stencil[:,0] == 0
    upper = phases[:,positive]@weights[positive]
    middle = phases[:,zero]@weights[zero]
    assert np.max(np.abs(middle.imag)) < 1e-12
    margin = 2*np.abs(upper)-np.abs(middle.real)
    assert np.min(margin) > 0
    return {"grid_side":side,"nonzero_spatial_modes":len(margin),
            "minimum_two_unit_circle_roots_margin":float(np.min(margin))}


if __name__ == "__main__":
    kinetic, _ = stencil_and_bare_vertex()
    d, rotation_basis = generators(kinetic)
    multipliers = [commutator_multipliers(d,rotation) for _,rotation in rotation_basis]
    off_t, off_c = off_shell_columns(d,multipliers)
    on_t, on_c, points = on_shell_columns(kinetic,d,multipliers)
    real_t, real_c, _ = on_shell_columns(kinetic,d,multipliers,physical=True)
    off_rank, on_rank = off_t.rank(), on_t.rank()
    off_aug, on_aug = off_t.row_join(off_c).rank(), on_t.row_join(on_c).rank()
    assert off_rank == on_rank == 16 and off_aug == on_aug == 22
    physical_rank = DomainMatrix.from_Matrix(real_t,extension=True).rank()
    physical_aug = DomainMatrix.from_Matrix(real_t.row_join(real_c),extension=True).rank()
    assert physical_rank == 16 and physical_aug == 22
    # A displayed single high-shift witness cannot appear in a translation generator.
    j, offset, val = next((j,offset,val) for j,row in enumerate(multipliers[0])
                          for offset,val in sorted(row.items())
                          if offset[0] == 2 and all(offset not in d_i for d_i in d))
    improved = improve_scalar_kinetic(kinetic)
    print(json.dumps({"status":"PASS","translation_bracket_candidate_rank":off_rank,
                      "off_shell_augmented_rank":off_aug,"on_shell_augmented_rank":on_aug,
                      "physical_unit_circle_shell_candidate_rank":physical_rank,
                      "physical_unit_circle_shell_augmented_rank":physical_aug,
                      "on_shell_spatial_character_samples":points,
                      "maximal_background_affine_algebra_containing_translations_dimension":4,
                      "boost_01_double_time_shift":{"input_translation_axis":j,"offset":offset,"coefficient":str(val)},
                      "ordinary_lorentz_bracket_linear_momentum_match":True,
                      "nonzero_cubic_defects_on_test_ray":infrared_test(d,rotation_basis,multipliers),
                      "on_shell_translation_charge_casimir":shell_charge_casimir(kinetic),
                      "improved_scalar_kinetic":{"terms":len(improved),"maximum_temporal_shift":1,
                                                 "coefficients":[[a,str(c)] for a,c in sorted(improved.items())],
                                                 "grid":improved_grid(improved,17),
                                                 "charge_casimir":shell_charge_casimir(improved,True)}},
                     indent=2))
