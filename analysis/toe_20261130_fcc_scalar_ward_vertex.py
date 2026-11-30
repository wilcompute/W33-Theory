"""Build an exact finite-range scalar--Regge Ward vertex in the FCC coordinates."""
from fractions import Fraction
from itertools import combinations_with_replacement, permutations, product
import json
from math import prod
from pathlib import Path
import sys

import sympy as sp

from toe_20261130_fcc_conserved_exchange import BASIS, EDGES, STEPS, STEP_INDEX, TIME_SQUARED, metric_samples
from toe_20261130_fcc_lorentzian_regge import metric, positions


ZERO = (0,)*4
AXES = tuple(tuple(int(i == j) for i in range(4)) for j in range(4))
ORIGIN = ZERO+ZERO


def add_shift(a, b):
    return tuple(i+j for i, j in zip(a,b))


def accumulate(target, offset, value):
    if value:
        target[offset] = target.get(offset, 0)+value
        if not target[offset]:
            del target[offset]


def shifted(target, polynomial, shift=ORIGIN, scale=1):
    for offset, coefficient in polynomial.items():
        accumulate(target, add_shift(offset,shift), scale*coefficient)


def stencil_and_bare_vertex():
    """Use characters x and z=xy, with y the second scalar character."""
    ginv = metric(TIME_SQUARED).inv()
    kinetic = {}
    bare = [{} for _ in STEPS]
    for order in permutations(range(4)):
        nodes = positions(order)
        gram_inverse = sp.Matrix(nodes[1:]).inv()
        gradient = (-gram_inverse*sp.ones(4,1)).row_join(gram_inverse)
        kinetic_form = gradient.T*ginv*gradient/24
        steps = [add_shift(nodes[j], tuple(-v for v in nodes[i])) for i, j in EDGES]
        reconstruct = metric_samples(steps).inv()
        for a,b in product(range(5),repeat=2):
            momentum = add_shift(nodes[b], tuple(-v for v in nodes[a]))
            accumulate(kinetic, momentum, Fraction(kinetic_form[a,b]))
        for j_column, (_, endpoint) in enumerate(EDGES):
            h = sum((basis*coefficient for basis, coefficient in zip(BASIS,reconstruct[:,j_column])), sp.zeros(4))
            varied = 2*ginv*h*ginv-sp.trace(ginv*h)*ginv
            bare_form = gradient.T*varied*gradient/12
            target = bare[STEP_INDEX[steps[j_column]]]
            end = tuple(-v for v in nodes[endpoint])
            for a,b in product(range(5),repeat=2):
                accumulate(target, add_shift(nodes[a],tuple(-v for v in nodes[b]))+add_shift(nodes[b],end),
                           Fraction(bare_form[a,b]))
    assert all(kinetic[a] == kinetic[tuple(-v for v in a)] for a in kinetic)
    assert sum(kinetic.values()) == 0
    return kinetic, bare


def shell_target(kinetic):
    rhs = [{} for _ in AXES]
    for a, coefficient_a in kinetic.items():
        for b, coefficient_b in kinetic.items():
            offset = add_shift(a,tuple(-v for v in b))+b
            for i, exponent in enumerate(add_shift(a,b)):
                accumulate(rhs[i],offset,coefficient_a*coefficient_b*exponent)
    return rhs


def divergence(vertex):
    result = [{} for _ in AXES]
    for edge, polynomial in zip(STEPS,vertex):
        for i, bit in enumerate(edge):
            if bit:
                shifted(result[i],polynomial,ZERO+edge)
                shifted(result[i],polynomial,scale=-1)
    return result


def divide_differences(polynomial):
    """Return F at z=1 and the telescope F(z)-F(1)=sum (z_i-1) Q_i(z)."""
    current = polynomial
    quotients = []
    for i in range(4,8):
        evaluated, quotient = {}, {}
        for offset, coefficient in current.items():
            power = offset[i]
            cropped = offset[:i]+(0,)+offset[i+1:]
            accumulate(evaluated,cropped,coefficient)
            sign = 1 if power > 0 else -1
            for exponent in range(min(0,power),max(0,power)):
                accumulate(quotient,offset[:i]+(exponent,)+offset[i+1:],sign*coefficient)
        current = evaluated
        quotients.append(quotient)
    return current, quotients


def lift_symmetric_gradient(rhs):
    """Invert divergence on its image using only singleton and pair steps."""
    result = [{} for _ in STEPS]

    def symmetric_shift(polynomial, i, j, scale=1, difference=None):
        # S_ij = (z_j-1)e_i+(z_i-1)e_j; S_ii = 2(z_i-1)e_i.
        shifts = ((ORIGIN,scale),) if difference is None else ((ZERO+AXES[difference],scale),(ORIGIN,-scale))
        for offset, weight in shifts:
            if i == j:
                shifted(result[STEP_INDEX[AXES[i]]],polynomial,offset,2*weight)
            else:
                shifted(result[STEP_INDEX[add_shift(AXES[i],AXES[j])]],polynomial,offset,weight)
                shifted(result[STEP_INDEX[AXES[i]]],polynomial,add_shift(offset,ZERO+AXES[j]),-weight)
                shifted(result[STEP_INDEX[AXES[j]]],polynomial,add_shift(offset,ZERO+AXES[i]),-weight)

    linear = []
    for k,row in enumerate(rhs):
        constant, first = divide_differences(row)
        assert not constant
        linear.append([])
        for i, polynomial in enumerate(first):
            value, second = divide_differences(polynomial)
            linear[k].append(value)
            for j, coefficient in enumerate(second):
                symmetric_shift(coefficient,j,k,Fraction(1,2),difference=i)
                symmetric_shift(coefficient,i,k,Fraction(1,2),difference=j)
                symmetric_shift(coefficient,i,j,Fraction(-1,2),difference=k)
    for i in range(4):
        for j in range(i,4):
            assert linear[i][j] == linear[j][i]
            symmetric_shift(linear[i][j],i,j,Fraction(1,2) if i == j else 1)
    assert divergence(result) == rhs
    return result


def symmetric_matter(vertex):
    result = []
    for row in vertex:
        symmetric = {}
        for offset, coefficient in row.items():
            x,z = offset[:4],offset[4:]
            shifted_x = tuple(-v for v in x)
            accumulate(symmetric,offset,coefficient/2)
            accumulate(symmetric,shifted_x+add_shift(z,x),coefficient/2)
        result.append(symmetric)
    return result


def moments(polynomial, degree):
    """Exact log-character derivatives at x=z=1, including the value."""
    return [sum(coefficient*prod(offset[i] for i in indices) for offset,coefficient in polynomial.items())
            for count in range(degree+1) for indices in combinations_with_replacement(range(8),count)]


def centered_obstruction(kinetic):
    # The conventional coordinate central difference gives W=g^{-1} delta.
    x = list(map(Fraction,[2,3,1,1]))
    k_value = 0
    k_gradient = [0]*4
    for step,value in kinetic.items():
        term = value*sp.prod(a**b for a,b in zip(x,step))
        k_value += term
        for i in range(4):
            k_gradient[i] += step[i]*term
    inverse = metric(TIME_SQUARED).inv()
    w = inverse*sp.Matrix([(a-1/a)/2 for a in x])
    jacobian = inverse*sp.diag(*[(a+1/a)/2 for a in x])
    jet = k_value*jacobian-w*sp.Matrix([k_gradient])
    antisymmetric = jet-jet.T
    assert antisymmetric[1,2] != 0
    return str(antisymmetric[1,2])


def bare_commutator_obstruction(kinetic):
    assert all(abs(step[0]) <= 1 for step in kinetic)
    time_only = sp.Symbol("r", nonzero=True)
    derivative = sum(value*step[0]*time_only**step[0] for step,value in kinetic.items())*TIME_SQUARED/2
    assert sp.expand(derivative-(time_only-1/time_only)/2) == 0
    # Two time-directed parameters with independent characters 2 and 3.
    commutator = sp.expand(derivative*(derivative.subs(time_only,2*time_only)
                                          -derivative.subs(time_only,3*time_only)))
    assert commutator.coeff(time_only,2) == -sp.Rational(1,4)
    return str(commutator.coeff(time_only,2))


def main():
    kinetic, bare = stencil_and_bare_vertex()
    assert symmetric_matter(bare) == bare
    rhs = shell_target(kinetic)
    defect = [row.copy() for row in rhs]
    for target,source in zip(defect,divergence(bare)):
        shifted(target,source,scale=-1)
    assert any(defect)
    assert all(not any(moments(row,3)) for row in defect)
    correction = symmetric_matter(lift_symmetric_gradient(defect))
    assert all(not any(moments(row,3)) for row in correction)
    assert any(correction)
    ray = (1,2,0,-1,2,-1,1,3)
    quartic = [sum(value*sum(a*b for a,b in zip(offset,ray))**4 for offset,value in row.items())
               for row in correction]
    assert any(quartic)
    improved = [row.copy() for row in bare]
    for target,source in zip(improved,correction):
        shifted(target,source)
    assert divergence(improved) == rhs
    assert symmetric_matter(improved) == improved
    # Return the physical action vertex multiplying l(-p-q) phi(p) phi(q).
    action = []
    action_variation = [{} for _ in AXES]
    for edge,row in zip(STEPS,improved):
        fixed = {}
        shifted(fixed,row,ZERO+edge,Fraction(-1,8))
        for i,component in enumerate(edge):
            if component:
                shifted(action_variation[i],fixed,ZERO+tuple(-v for v in edge),2)
                shifted(action_variation[i],fixed,scale=-2)
        # Convert x^a z^b back to the independent scalar shifts x^(a+b) y^b.
        action.append({add_shift(key[:4],key[4:])+key[4:]: value for key,value in fixed.items()})
    assert action_variation == [{offset:value/4 for offset,value in row.items()} for row in rhs]
    radius = max(abs(a) for row in action for key in row for a in key)
    if len(sys.argv) == 2:
        payload = [{"edge":edge,"terms":[[key[:4],key[4:],str(value)] for key,value in sorted(row.items())]}
                   for edge,row in zip(STEPS,action)]
        Path(sys.argv[1]).write_text(json.dumps(payload,separators=(",",":"))+"\n",encoding="utf-8")
    print(json.dumps({"status":"PASS","kinetic_laurent_terms":len(kinetic),
                      "bare_action_terms":sum(map(len,bare)), "correction_terms":sum(map(len,correction)),
                      "corrected_action_terms":sum(map(len,action)), "maximum_coordinate_shift":radius,
                      "exact_full_laurent_ward_identity":True,
                      "correction_coefficients_vanish_through_total_degree":3,
                      "nonzero_quartic_derivative_fixture":str(next(value for value in quartic if value)),
                      "centered_difference_antisymmetric_first_jet_12":centered_obstruction(kinetic),
                      "bare_scalar_commutator_second_harmonic":bare_commutator_obstruction(kinetic)},
                     indent=2))


if __name__ == "__main__":
    main()
