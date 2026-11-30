"""Exact helicity gluing tests with several FCC rest-frame edge axes."""
from itertools import combinations, product
import json

import sympy as sp


I3 = sp.eye(3)
ETA = sp.diag(-1,1,1,1)
AXES = tuple(I3[:,i] for i in range(3))
FCC = tuple(AXES[i]+sign*AXES[j] for i,j in combinations(range(3),2) for sign in (-1,1))
STF = (sp.diag(1,-1,0),sp.diag(1,1,-2),
       *(AXES[i]*AXES[j].T+AXES[j]*AXES[i].T for i,j in combinations(range(3),2)))


def tensor_map(function):
    transformed = [function(basis) for basis in STF]
    return sp.Matrix([[sp.trace(a*b)/sp.trace(a*a) for b in transformed] for a in STF])


def transverse(edge):
    p = I3-edge*edge.T/edge.dot(edge)
    return tensor_map(lambda x:p*x*p-p*sp.trace(p*x)/2)


def projectors():
    nearest = [transverse(e) for e in FCC]
    axial = [transverse(e) for e in AXES]
    assert all(P*P==P and P.rank()==2 for P in nearest+axial)
    S = sum(nearest,sp.zeros(5))
    A = sum(axial,sp.zeros(5))
    assert S == sp.diag(*([sp.Rational(9,4)]*2+[sp.Rational(5,2)]*3))
    assert A == sp.diag(sp.Rational(3,2),sp.Rational(3,2),1,1,1)
    assert S/3+A/6 == sp.eye(5)
    x = sp.Symbol("x")
    for e,f in product(range(6),repeat=2):
        d2 = FCC[e].dot(FCC[f])**2/(FCC[e].dot(FCC[e])*FCC[f].dot(FCC[f]))
        overlap = nearest[e]*nearest[f]*nearest[e]
        assert sp.expand(overlap.charpoly(x).as_expr()-x**3*(x-d2)*(x-(1+d2)**2/4))==0
    return nearest,axial


def common_helicity():
    # The six-axis second moment is 2I. A state in every local |m|=2
    # space would have J²=12, hence spin three. Test that harmonic space.
    assert sum((v*v.T/v.dot(v) for v in FCC),sp.zeros(3)) == 2*I3
    x,y,z = sp.symbols("x y z")
    xyz = sp.Matrix([x,y,z])
    monomials = [x**i*y**j*z**(3-i-j) for i in range(4) for j in range(4-i)]
    coefficients = sp.symbols("c:10")
    form = sum(c*p for c,p in zip(coefficients,monomials))
    constraints = [sum(sp.diff(form,t,2) for t in xyz)]
    for e in FCC:
        rotation = e.cross(xyz)
        derivative = lambda p: rotation.dot(sp.Matrix([sp.diff(p,t) for t in xyz]))
        constraints.append(-derivative(derivative(form))-4*e.dot(e)*form)
    equations = [coefficient for polynomial in constraints for coefficient in sp.Poly(polynomial,*xyz).coeffs()]
    matrix,_ = sp.linear_eq_to_matrix(equations,coefficients)
    assert matrix.rank()==10
    return {"spin_for_common_charge_magnitude_two":3,"harmonic_polynomial_unknowns":10,
            "FCC_intersection_dimension":0}


def boost(axis,parameter):
    factor = 1-parameter**2
    cosine,sine = (1+parameter**2)/factor,2*parameter/factor
    B = sp.eye(4)
    B[0,0],B[axis,axis],B[0,axis],B[axis,0] = cosine,cosine,sine,sine
    return B


def spatial_rotation(first,second,parameter):
    factor = 1+parameter**2
    cosine,sine = (1-parameter**2)/factor,2*parameter/factor
    R = sp.eye(4)
    R[first,first],R[second,second],R[first,second],R[second,first] = cosine,cosine,-sine,sine
    return R


def standard_boost(normal):
    w = normal[1:,:]
    return normal.row_join(sp.Matrix.vstack(w.T,I3+w*w.T/(1+normal[0])))


def wigner(transport,normal):
    updated = transport*normal
    change = standard_boost(updated).inv()*transport*standard_boost(normal)
    assert change[:,0]==sp.eye(4)[:,0] and change.T*ETA*change==ETA
    rotation = change[1:,1:]
    return updated,tensor_map(lambda x:rotation*x*rotation.T)


def carry(sequence,normal,insertion=None):
    amplitude = sp.eye(5)
    for index,transform in enumerate(sequence):
        normal,rotation = wigner(transform,normal)
        amplitude = rotation*amplitude
        if insertion is not None and index<len(sequence)-1:
            amplitude = insertion[index]*amplitude
    return normal,amplitude


def incoherent_axis_channel(weighted):
    matrix = sum((weight*sp.kronecker_product(P.T,P) for weight,P in weighted),sp.zeros(25))
    x = sp.Symbol("x")
    factors = x*(x-1)*(2*x-1)**2*(3*x-2)**3*(8*x-1)**3*(16*x-11)
    factors *= (24*x-13)**3*(24*x-1)**3*(32*x-9)**2*(24*x**2-21*x+4)**3
    assert matrix.charpoly(x).as_poly().monic() == sp.Poly(factors,x).monic()
    return {"second_largest_eigenvalue":"11/16","unique_trace_one_fixed_point":"I/5",
            "factorized_characteristic_polynomial":str(factors)}


def check_ordered_gluing(nearest,axial):
    # A rational Lorentz fixture, including boosts in all three directions.
    links = {}
    for k,(i,j) in enumerate(combinations(range(4),2),1):
        links[i,j] = boost(1+k%3,sp.Rational(k,16))*spatial_rotation(
            1+k%3,1+(k+1)%3,sp.Rational(1,k+4))
        links[j,i] = links[i,j].inv()
    F = lambda i,j,k:links[i,j]*links[j,k]*links[k,i]
    past = (F(0,3,1),F(0,2,3),F(0,1,2))
    other = (links[1,0],F(1,2,3),links[0,1])
    assert past[2]*past[1]*past[0] == other[2]*other[1]*other[0]
    normal = boost(3,sp.Rational(1,7))[:,0]
    n,L = carry(past,normal)
    n_other,R = carry(other,normal)
    assert n==n_other and L==R
    metric = sp.diag(*(sp.trace(a*a) for a in STF))
    assert L.T*metric*L==metric

    # Sum each internal direction with the positive frame weights. Its
    # effect is exact identity, even with boosts changing the time normal.
    weighted = [(sp.Rational(1,3),P) for P in nearest]+[(sp.Rational(1,6),P) for P in axial]
    Q = sum((weight*P for weight,P in weighted),sp.zeros(5))
    assert carry(past,normal,(Q,Q))[1] == carry(other,normal,(Q,Q))[1] == L
    # Keeping just a specified hinge at each insertion is a distinct map.
    projected_L = carry(past,normal,nearest[:2])[1]
    projected_R = carry(other,normal,nearest[:2])[1]
    assert projected_L != projected_R

    def carry_density(sequence):
        current = normal
        seed = sp.eye(5)[:,0]
        rho = seed*seed.T*metric/(seed.T*metric*seed)[0]
        for index,transform in enumerate(sequence):
            current,D = wigner(transform,current)
            rho = D*rho*D.inv()
            if index<len(sequence)-1:
                rho = sum((weight*P*rho*P for weight,P in weighted),sp.zeros(5))
        assert sp.trace(rho)==1
        return rho
    difference = carry_density(past)-carry_density(other)
    square = sp.trace(difference**2)
    assert square>0
    return {"Lorentz_Wigner_cocycle_verified":True,"full_spin2_Bianchi_verified":True,
            "summed_positive_axis_resolution_verified":True,"fixed_axis_projection_breaks_Bianchi_in_fixture":True,
            "incoherent_axis_channel":incoherent_axis_channel(weighted),
            "incoherent_Bianchi_discrepancy_Hilbert_Schmidt_squared":float(square)}


if __name__ == "__main__":
    nearest,axial = projectors()
    print(json.dumps({"status":"PASS","nearest_frame_eigenvalues":["9/4","5/2"],
                      "weights_nearest_and_axial":["1/3","1/6"],"all_FCC_ordered_turns":36,
                      "orthogonal_turn_singular_values":["1/2","0"],
                      "sixty_degree_turn_singular_values":["5/8","1/2"],
                      "common_helicity":common_helicity(),
                      "Bianchi":check_ordered_gluing(nearest,axial)},indent=2))
