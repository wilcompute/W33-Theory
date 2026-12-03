"""Exact certificates for the quartic consistency, 3-3 scalar move and null corner."""
import json
from itertools import combinations

import sympy as sp


def quartic_consistency():
    results = []
    for length in [7,9,13]:
        t = sp.zeros(length)
        for i in range(length):
            t[i,(i+1)%length] = 1
        derivative = (t-t.T)/2
        kinetic = 2*sp.eye(length)-t-t.T
        x = sp.diag(*[int(i==1) for i in range(length)])@derivative
        y = sp.diag(*[int(i==2) for i in range(length)])@derivative
        def first(d):
            return -(d.T@kinetic+kinetic@d)
        difference = (x.T@first(y)+first(y)@x)-(y.T@first(x)+first(x)@y)
        bracket = x@y-y@x
        assert difference==bracket.T@kinetic+kinetic@bracket
        assert difference!=sp.zeros(length)
        # A bracket back into the original scalar generators is allowed
        # to differ by a transformation preserving the free quadratic form.
        candidates = [sp.diag(*[int(i==j) for i in range(length)])@derivative
                      for j in range(length)]
        ward_span = sp.Matrix.hstack(*[first(candidate).reshape(length**2,1)
                                      for candidate in candidates])
        rank = ward_span.rank()
        assert ward_span.row_join(difference.reshape(length**2,1)).rank()==rank+1
        # On a pure-gauge orbit, dress by exp(-D_chi). The mixed
        # seagull in h=D_chi is the quadratic derivative of the dressing.
        mixed = ((x@y+y@x).T@kinetic+kinetic@(x@y+y@x))/2
        mixed += x.T@kinetic@y+y.T@kinetic@x
        corrected = (mixed+x.T@first(y)+first(y)@x-
                     (bracket.T@kinetic+kinetic@bracket)/2)
        assert corrected==sp.zeros(length)
        results.append({"period":length,"nonzero_obstruction_entries":sum(v!=0 for v in difference),
                        "first_coefficient":str(next(v for v in difference if v)),
                        "original_generator_ward_rank":rank,
                        "rank_with_commutator":rank+1,
                        "pure_gauge_corrected_residual_zero":True})
    return results


def stiffness(points,cells,inverse_metric=None):
    n,d = points.shape
    matrix = sp.zeros(n)
    for cell in cells:
        basis = sp.Matrix.vstack(*[points[i,:]-points[cell[0],:] for i in cell[1:]])
        grad = basis.inv()
        grad = (-grad*sp.ones(d,1)).row_join(grad)
        metric = sp.eye(d) if inverse_metric is None else inverse_metric
        local = grad.T@metric@grad*abs(basis.det())/sp.factorial(d)
        for i,a in enumerate(cell):
            for j,b in enumerate(cell):
                matrix[a,b]+=local[i,j]
    return matrix


def scalar_pachner():
    rows = []
    for extra in [(1,1,1,-1),(2,1,1,-1),(1,2,3,-2),(1,2,3,-4)]:
        points = sp.zeros(1,4).col_join(sp.eye(4)).col_join(sp.Matrix([extra]))
        affine = sp.ones(6,1).row_join(points)
        relation = affine.T.nullspace()[0]
        parts = [[tuple(i for i in range(6) if i!=j) for j,c in enumerate(relation) if c*sign>0]
                 for sign in [1,-1]]
        assert all(len(part)==3 for part in parts)
        def boundary(part):
            counts = {}
            for c in part:
                for face in combinations(c,4):
                    counts[face] = counts.get(face,0)+1
            return {f for f,n in counts.items() if n==1}
        assert boundary(parts[0])==boundary(parts[1])
        first,second = [stiffness(points,part) for part in parts]
        delta = first-second
        coefficient = delta[5,5]/relation[5]**2
        a,b,c,negative = map(sp.Integer,extra)
        expected = (4/(a+b+c+negative-1)-1/negative-1/a-1/b-1/c)/24
        assert coefficient==expected and delta==coefficient*relation@relation.T
        assert delta@affine==sp.zeros(6,5)
        inverse_metric = sp.diag(2,3,4,5)
        one = sp.ones(4,1)
        anisotropic = ((one.T@inverse_metric@one)[0]/(a+b+c+negative-1)
                       -5/negative-2/a-3/b-4/c)/24
        anisotropic_delta = stiffness(points,parts[0],inverse_metric)-stiffness(
            points,parts[1],inverse_metric)
        assert anisotropic_delta==anisotropic*relation@relation.T
        rows.append({"extra_vertex":list(extra),"affine_circuit":[str(v) for v in relation],
                     "rank":delta.rank(),"difference_coefficient":str(coefficient),
                     "anisotropic_coefficient_per_volume_density":str(anisotropic)})
    return rows


def scalar_stellar_composition():
    vertices = sp.zeros(1,4).col_join(sp.eye(4))
    centroid = sp.ones(1,4)/5
    vertices = vertices.col_join(centroid)
    cells = [tuple(i for i in range(6) if i!=j) for j in range(5)]
    split = cells.pop(0)
    interior = sum((vertices[i,:] for i in split),sp.zeros(1,4))/5
    vertices = vertices.col_join(interior)
    cells += [tuple(i for i in split if i!=j)+(6,) for j in split]
    fine = stiffness(vertices,cells)
    coarse = stiffness(vertices[:5,:],[tuple(range(5))])
    products = []
    for first,second in [(5,6),(6,5)]:
        order = [*range(5),second,first]
        ordered = fine.extract(order,order)
        first_pivot = ordered[6,6]
        after_first = ordered[:6,:6]-ordered[:6,6:]@ordered[6:,:6]/first_pivot
        second_pivot = after_first[5,5]
        final = after_first[:5,:5]-after_first[:5,5:]@after_first[5:,:5]/second_pivot
        assert final==coarse
        products.append(str(first_pivot*second_pivot))
    assert products[0]==products[1]==str(fine[5:,5:].det())
    return {"two_elimination_pivot_products":products,"coarse_stiffness_identical":True}


def corner_inverse():
    radiative = sp.diag(*[sp.Matrix([[0,p],[-p,0]]) for p in [2,3,7]])
    mix = sp.Matrix(6,3,lambda i,j: (i+1)*(j+1)-int(i==j)*3)
    corner_twoform = sp.Matrix([[0,1,2],[-1,0,-3],[-2,3,0]])
    d = sp.eye(3)
    z = sp.zeros(3)
    omega = sp.BlockMatrix([[radiative,mix,sp.zeros(6,3)],
                            [-mix.T,corner_twoform,-d],
                            [sp.zeros(3,6),d,z]]).as_explicit()
    inverse = omega.inv()
    r_inverse = radiative.inv()
    assert inverse[:6,:6]==r_inverse
    assert inverse[:6,6:9]==sp.zeros(6,3)
    assert inverse[:6,9:]==-r_inverse@mix
    # A momentum–shear coupling changes the radiative bracket. The
    # resulting correction goes through the finite corner block.
    u = sp.zeros(6,3)
    u[0,0],u[1,2] = 1,2
    amended = sp.Matrix(omega)
    amended[:6,9:] = u
    amended[9:,:6] = -u.T
    difference = amended.inv()[:6,:6]-r_inverse
    assert difference.rank()>0 and difference.rank()<=6
    return {"radiative_dimension":6,"area_and_embedding_pairs":3,
            "radiative_schur_correction_without_momentum_coupling":0,
            "mixed_shear_boost_nonzero_entries":sum(v!=0 for v in inverse[:6,9:]),
            "example_momentum_coupling_correction_rank":difference.rank()}


if __name__=="__main__":
    print(json.dumps({"status":"PASS","quartic_consistency":quartic_consistency(),
                      "scalar_pachner":scalar_pachner(),"stellar_composition":scalar_stellar_composition(),
                      "corner_inverse":corner_inverse()},indent=2))
