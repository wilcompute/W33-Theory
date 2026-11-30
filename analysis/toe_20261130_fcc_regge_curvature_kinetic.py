"""A displacement-invariant curvature kinetic term for the FCC Regge update."""
from collections import defaultdict
from itertools import combinations, permutations, product
import json

import numpy as np
from scipy.linalg import null_space, qr
import sympy as sp
from sympy.polys.matrices import DomainMatrix

from toe_20261130_fcc_lorentzian_regge import (
    SPATIAL_METRIC, STEPS, STEP_INDEX, gauge, lattice_coefficients, metric_compatibility_row,
    squared_edge_to_gram, symbol,
)


SPATIAL = [i for i, step in enumerate(STEPS) if not step[0]]
TIME_EDGE = STEP_INDEX[1,0,0,0]


def spatial_deficit_coefficients():
    """Each row is the deficit derivative times sqrt(edge length squared)/2."""
    local_edges = tuple(combinations(range(4),2))
    barycentric = (-sp.ones(1,3)).col_join(sp.eye(3))
    d_grams = squared_edge_to_gram(3, local_edges)
    blocks = defaultdict(lambda: sp.zeros(15))
    for permutation in permutations(range(3)):
        nodes = [(0,0,0)]
        for direction in permutation:
            node = list(nodes[-1])
            node[direction] += 1
            nodes.append(tuple(node))
        frame = sp.Matrix(nodes[1:]).T
        T = barycentric*(frame.T*SPATIAL_METRIC*frame).inv()
        Q = T*barycentric.T
        dQ = [-T*dG*T.T for dG in d_grams]
        types = [STEP_INDEX[(0,*(b-a for a,b in zip(nodes[i],nodes[j])))]
                 for i,j in local_edges]
        for hinge,(i,j) in enumerate(local_edges):
            a,b = (l for l in range(4) if l not in (i,j))
            for edge,(m,_) in enumerate(local_edges):
                delta = tuple(x-y for x,y in zip(nodes[m],nodes[i]))
                dq = dQ[edge]
                blocks[delta][types[hinge],types[edge]] -= (
                    dq[a,b] - Q[a,b]*(dq[a,a]/Q[a,a]+dq[b,b]/Q[b,b])/2)
    result = {shift:block for shift,block in blocks.items() if not block.is_zero_matrix}
    q = sp.symbols("q1:4")
    J = spatial_symbol(result,q)
    assert (J*gauge((1,*q),25)).applyfunc(sp.expand).is_zero_matrix
    diagonal = STEP_INDEX[0,1,1,1]
    assert (J[diagonal,:]+3*metric_compatibility_row(q)).applyfunc(sp.expand).is_zero_matrix

    # Check the long-wave order on compatible metric perturbations. The
    # centered sampling only needs to be accurate to first order in q-1.
    centered_metric = sp.zeros(15,6)
    pairs = [(i,j) for i in range(3) for j in range(i,3)]
    for row in SPATIAL:
        directions = STEPS[row][1:]
        phase = 1+sum((z-1)*s/2 for z,s in zip(q,directions))
        centered_metric[row,:] = sp.Matrix(
            [[phase*directions[i]*directions[j]*(1 if i == j else 2) for i,j in pairs]])
    centered_metric[diagonal,:] -= metric_compatibility_row(q)*centered_metric
    curvature = (J*centered_metric).applyfunc(sp.expand)
    homogeneous = dict.fromkeys(q,1)
    assert curvature.subs(homogeneous).is_zero_matrix
    assert all(curvature.diff(z).subs(homogeneous).is_zero_matrix for z in q)
    return result


def spatial_symbol(coefficients,q):
    return sum((sp.prod(z**s for z,s in zip(q,shift))*block
                for shift,block in coefficients.items()),sp.zeros(15))


def corrected_symbol(base, curvature_gram, t, u, strength):
    return base + strength*(2-t-1/t)*curvature_gram/u


def exact_nyquist(coefficients):
    u,t,strength = sp.symbols("u t a")
    q = (sp.S.One,-sp.S.One,-sp.S.One)
    J = spatial_symbol(coefficients,q)
    keep = [i for i,s in enumerate(STEPS)
            if s not in ((1,0,0,0),(0,0,1,0),(0,0,0,1),(0,1,1,0))]
    row = metric_compatibility_row(q)[:,keep]
    diagonal = keep.index(STEP_INDEX[0,1,1,1])
    identity = sp.eye(11)
    basis = sp.Matrix.hstack(*(identity[:,i]-row[i]*identity[:,diagonal]
                               for i in range(11) if i != diagonal))
    g = gauge((t,*q),u)
    assert sp.factor(g.extract([i for i in range(15) if i not in keep],range(4)).det()) != 0
    base = symbol(lattice_coefficients(u),(t,*q))
    kernel = corrected_symbol(base,J.T*J,t,u,strength).extract(keep,keep)
    polynomial = (t*basis.T*kernel*basis).applyfunc(sp.cancel)
    f = 3*strength*(t-1)**2+t*u
    h = (80*strength+3)*(t-1)**2+8*t*u
    det = polynomial.det(method="domain-ge")
    assert sp.cancel(det+81*t**7*(t-1)**2*f*h/(16*u**10)) == 0
    fixed = corrected_symbol(base,J.T*J,t,u,sp.Rational(1,20)).subs(t,1).applyfunc(sp.cancel)
    full_row = metric_compatibility_row(q)
    augmented = fixed.row_join(full_row.T).col_join(full_row.row_join(sp.zeros(1)))
    assert DomainMatrix.from_Matrix(augmented.subs(u,sp.Rational(1,64))).rank() == 12
    return {"squared_frequencies": ["1/(3*a)","8/(3+80*a)"],
            "at_strength_1_over_20": ["20/3","8/7"], "stationary_root_is_gauge_chart_artifact":True}


def exact_line(coefficients):
    u,z,t,c,lam,y = sp.symbols("u z t c lambda y")
    q = (sp.S.One,z,1/z)
    keep = [i for i,s in enumerate(STEPS)
            if s not in ((1,0,0,0),(0,0,1,0),(0,0,0,1),(0,1,1,0))]
    row = metric_compatibility_row(q)[:,keep]
    diagonal = keep.index(STEP_INDEX[0,1,1,1])
    identity = sp.eye(11)
    basis = sp.Matrix.hstack(*(identity[:,i]-row[i]*identity[:,diagonal]
                               for i in range(11) if i != diagonal))
    dual = basis.T.xreplace({z:1/z})
    field = sp.QQ.frac_field(u,z,t)

    def domain(matrix):
        return DomainMatrix.from_Matrix(matrix).convert_to(field)

    T = DomainMatrix.zeros((11,11),field).to_dense()
    for shift,block in lattice_coefficients(u).items():
        phase = field.from_sympy(t**(shift[0]+1)*z**(shift[2]-shift[3]))
        T += domain(block.extract(keep,keep)).scalarmul(phase)
    J = spatial_symbol(coefficients,q)[:,keep]
    correction_scale = field.from_sympy(t*(2-t-1/t)/(20*u))
    kinetic = (domain(J.T.xreplace({z:1/z}))*domain(J)).scalarmul(correction_scale)
    projected = domain(dual)*(T+kinetic)*domain(basis)
    A = 288*c**5+1536*c**4-5184*c**3+12416*c**2-13664*c+7808
    B = -3840*c**4-30080*c**3+103680*c**2-127360*c+57600
    C = 12800*(1-c)**2*(5-c)
    dispersion = (A*lam**2-B*lam+C)/800
    change = {c:(z+1/z)/2,lam:(2-t-1/t)/u}
    expected = (-sp.Rational(27,2048)*t**9*(t-1)**2*(1-c)**3/u**8*dispersion).subs(change)
    assert projected.det() == field.from_sympy(sp.cancel(expected))
    assert sp.solve(dispersion.subs(c,-1),lam) == [sp.Rational(8,7),sp.Rational(20,3)]

    # Put c=(1-y)/(1+y), y>0, so positivity follows from coefficients.
    certificates = {}
    for name,p in (("leading",A),("negative_linear",B),("constant",C),
                   ("discriminant",B**2-4*A*C),("nine_times_leading_minus_negative_linear",9*A-B)):
        polynomial = sp.Poly(p,c)
        degree = polynomial.degree()
        transformed = sp.Poly(sum(coef*(1-y)**power[0]*(1+y)**(degree-power[0])
                                  for power,coef in polynomial.terms()),y)
        assert all(value>=0 for value in transformed.all_coeffs()) and transformed.LC()>0
        certificates[name] = [int(v) for v in reversed(transformed.all_coeffs())]
    return {"momentum_line":["1","z","1/z"],"physical_polynomial":str(sp.collect(sp.expand(dispersion),lam)),
            "positive_polynomial_certificates":certificates,"squared_frequency_upper_bound":9,
            "sufficient_time_step_along_line":"2/3"}


def grid_check(coefficients, side):
    u, strength = sp.Rational(1,64), sp.Rational(1,20)
    base = lattice_coefficients(u)
    shifts = np.array(list(base))
    blocks = np.array([np.array(block,dtype=float) for block in base.values()])
    space_shifts = np.array(list(coefficients))
    space_blocks = np.array([np.array(block,dtype=float) for block in coefficients.values()])
    edges = np.array(STEPS)
    inverse = np.linalg.inv(np.array([[4,-2,1],[0,0,1],[1,1,1]]))
    samples = ((np.pi,-2),(np.pi/2,0),(np.pi/3,1),(2*np.pi/3,-1))
    cases, degenerate = 0, 0
    worst_fit, largest_momentum_eigenvalue = 0.0, 0.0
    min_slope = float("inf")
    for indices in product(range(side),repeat=3):
        if not any(indices):
            continue
        phases = np.array(indices)*2*np.pi/side
        q = np.exp(1j*phases)
        tangent = (np.exp(1j*edges[SPATIAL,1:]@phases)-1)[:,None]*edges[SPATIAL,1:]
        _,_,pivot = qr(tangent.T,pivoting=True)
        drop = {SPATIAL[i] for i in pivot[:3]} | {TIME_EDGE}
        keep = [i for i in range(15) if i not in drop]
        row = np.array(metric_compatibility_row(q),dtype=complex)[:,keep]
        basis = null_space(row)
        J = np.einsum("i,ijk->jk",np.exp(1j*space_shifts@phases),space_blocks)
        projected = J[:,keep]@basis
        kinetic = float(strength/u)*projected.conj().T@projected
        spatial_weights = np.exp(1j*shifts[:,1:]@phases)

        def evaluate(theta):
            weights = spatial_weights*np.exp(1j*shifts[:,0]*theta)
            full = np.einsum("i,ijk->jk",weights,blocks)
            reduced = basis.conj().T@full[np.ix_(keep,keep)]@basis
            return reduced + 2*(1-np.cos(theta))*kinetic

        def derivative(theta):
            weights = 1j*shifts[:,0]*spatial_weights*np.exp(1j*shifts[:,0]*theta)
            full = np.einsum("i,ijk->jk",weights,blocks)
            reduced = basis.conj().T@full[np.ix_(keep,keep)]@basis
            return reduced + 2*np.sin(theta)*kinetic

        vals = [np.linalg.det(evaluate(theta)).real/(x-2) for theta,x in samples]
        polynomial = inverse@vals[:3]
        scale = max(abs(polynomial))
        assert abs(polynomial[0]) > 1e-6*scale
        worst_fit = max(worst_fit,abs(np.polyval(polynomial,-1)-vals[3])/max(abs(v) for v in vals))
        a,b,c = polynomial/scale
        discriminant = b*b-4*a*c
        if abs(discriminant) < 1e-11:
            branches = [(-b/(2*a),2)]
            degenerate += 1
        else:
            assert discriminant > 0
            branches = [(x,1) for x in np.roots([a,b,c])]
        for index,(x,multiplicity) in enumerate(branches):
            assert -2 < x < 2, (indices,x,polynomial)
            theta = np.arccos(x/2)
            if multiplicity == 1:
                midpoint = (theta+np.arccos(branches[1-index][0]/2))/2
                original_side = theta-midpoint
                for _ in range(3):
                    values,vectors = np.linalg.eigh(evaluate(theta))
                    nearest = np.argmin(abs(values))
                    mode = vectors[:,nearest]
                    slope = (mode.conj().T@derivative(theta)@mode).real
                    assert abs(slope) > 1e-8
                    theta -= values[nearest]/slope
                assert original_side*(theta-midpoint) > 0
            largest_momentum_eigenvalue = max(largest_momentum_eigenvalue,2*(1-np.cos(theta))/float(u))
            values,vectors = np.linalg.eigh(evaluate(theta))
            close = np.argsort(abs(values))
            residual = abs(values[close[multiplicity-1]])
            assert residual < 1e-7*max(abs(values))
            assert abs(values[close[multiplicity]]) > 8*max(residual,1e-12), (
                indices,x,multiplicity,discriminant,values[close[:3]])
            modes = vectors[:,close[:multiplicity]]
            slopes = np.linalg.eigvalsh(modes.conj().T@derivative(theta)@modes)
            min_slope = min(min_slope,float(min(slopes)))
        cases += 1
    assert worst_fit < 1e-6 and min_slope > 0
    return {"side":side,"tested_nonzero_characters":cases,"twofold_roots_checked_by_nullity":degenerate,
            "characters_with_two_oscillatory_modes":cases,"minimum_on_shell_slope":min_slope,
            "maximum_squared_frequency":largest_momentum_eigenvalue,"maximum_relative_fit_error":worst_fit}


if __name__ == "__main__":
    coefficients = spatial_deficit_coefficients()
    print(json.dumps({"status":"PASS","spatial_deficit_laurent_shifts":len(coefficients),
                      "exact_nyquist":exact_nyquist(coefficients),"exact_momentum_line":exact_line(coefficients),
                      "numerical_brillouin_grids":[grid_check(coefficients,n) for n in (12,17)]},indent=2))
