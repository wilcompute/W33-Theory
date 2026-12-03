"""Finite auxiliary obstructions, mixed scalar gluing, and null cap reduction."""
from itertools import combinations
import json

import numpy as np
from scipy.integrate import quad
from scipy.special import polygamma
import sympy as sp

from toe_20261203_quartic_pachner_corner import stiffness


def local_auxiliaries():
    # On the FCC axial slice lambda=m^2+8*kappa*(1-cos(k)).
    # Both parity eigenvalues are positive sums of local Schur complements.
    half_length = .7
    lam = np.linspace(.09,.09+16,1001)
    root = np.sqrt(lam)
    results = []
    for shift in [0.,.5]:
        floor = (1 if shift==0 else 0)/half_length
        exact = root/np.tanh(half_length*root) if shift==0 else root*np.tanh(half_length*root)
        sweep = []
        for count in [4,8,16,32]:
            sigma = (np.pi*(np.arange(1,count+1)-shift)/half_length)**2
            terms = lam[:,None]/(lam[:,None]+sigma)
            raw = floor+2/half_length*terms.sum(axis=1)
            positive_tail = (2*half_length/np.pi**2)*polygamma(1,count+1-shift)*lam
            accelerated = raw+positive_tail
            error_bound = (half_length**3/(3*np.pi**4))*polygamma(3,count+1-shift)*max(lam)**2
            assert np.all(raw<=exact+1e-12) and np.all(exact<=accelerated+1e-12)
            error = float(max(abs(accelerated-exact)))
            assert error<=error_bound+1e-12
            sweep.append({"auxiliaries":count,"plain_uniform_error_on_grid":float(max(exact-raw)),
                          "tail_uniform_error_on_grid":error,"tail_bound_on_interval":float(error_bound)})
        results.append({"channel":"odd" if shift==0 else "even","sweep":sweep})
    return results


def mixed_pachner():
    # Independent rational reconstruction of the parallel curved_hinge_transport
    # height chambers. Omitted interior vertices carry no integration variable.
    q = sp.Rational
    points = sp.Matrix([[0,0,0,0],[1,0,0,0],[0,2,0,0],[0,0,3,0],[0,0,0,4],
                        [q(2,19),q(6,19),q(3,19),q(16,19)],
                        [q(5,23),q(2,23),q(21,23),q(12,23)]])
    affine = sp.ones(7,1).row_join(points)
    heights = [(9909884,1339477),(-7071068,7071068),(-9164449,-4001608),
               (-8457178,-5336304),(-6633747,-7482874),(-3060942,-9520012),
               (-855148,-9963369)]
    chambers = []
    boundary = tuple(range(5))
    coarse = stiffness(points,[boundary])[:5,:5]
    pivots = []
    for hl,hr in heights:
        lift = sp.Matrix([0,0,0,0,0,hl,hr])
        cells = set()
        for cell in combinations(range(7),5):
            outside = sorted(set(range(7))-set(cell))
            plane = affine[list(cell),:].inv()*lift[list(cell),:]
            delta = lift[outside,:]-affine[outside,:]*plane
            if all(x>0 for x in delta):
                cells.add(cell)
        assert cells
        chambers.append(cells)
        active = sorted(set().union(*map(set,cells))-set(boundary))
        k = stiffness(points,sorted(cells))
        effective = k[:5,:5]
        pivot = sp.Integer(1)
        if active:
            interior = k.extract(active,active)
            assert interior.is_positive_definite
            cross = k.extract(boundary,active)
            effective -= cross@interior.inv()@cross.T
            pivot = interior.det()
        assert effective==coarse
        pivots.append((len(active),pivot))
    moves = []
    for i,one in enumerate(chambers):
        j = (i+1)%len(chambers)
        two = chambers[j]
        removed,added = one-two,two-one
        region = sorted(set().union(*map(set,removed|added)))
        circuit = affine[region,:].T.nullspace()[0]
        assert len(region)==6 and all(circuit)
        signs = [sp.sign(v) for v in circuit]
        expected_parts = {frozenset(tuple(v for v in region if v!=index)
                                    for index,sign in zip(region,signs) if sign==side)
                          for side in [-1,1]}
        assert {frozenset(removed),frozenset(added)}==expected_parts
        def boundary_faces(cells):
            faces = [face for cell in cells for face in combinations(cell,4)]
            return {face for face in faces if faces.count(face)==1}
        assert boundary_faces(removed)==boundary_faces(added)
        rank = (stiffness(points,sorted(added))-stiffness(points,sorted(removed))).rank()
        assert rank==1
        moves.append({"removed":len(removed),"added":len(added),"stiffness_jump_rank":rank,
                      "power_of_2pi_in_amplitude_ratio":str(q(pivots[j][0]-pivots[i][0],2)),
                      "determinant_ratio_for_squared_amplitude":str(pivots[i][1]/pivots[j][1])})
    assert sp.prod(q(m["determinant_ratio_for_squared_amplitude"]) for m in moves)==1
    assert sum(q(m["power_of_2pi_in_amplitude_ratio"]) for m in moves)==0
    assert [m["removed"] for m in moves]==[1,1,2,3,4,5,5]
    # Keep the flipped region fixed and alter a positive exterior quadratic
    # environment at the retained interior vertex 5. The needed determinant
    # correction changes, even though the circuit stiffness jump is unchanged.
    pair = [stiffness(points,sorted(chambers[index]))[5:,5:] for index in [2,3]]
    ratios = []
    for pin in [0,1,2]:
        before,after = [block+sp.diag(pin,0) for block in pair]
        delta = after-before
        assert delta.rank()==1
        ratio = sp.factor(after.det()/before.det())
        assert ratio==1+sp.trace(before.inv()@delta)
        ratios.append(str(ratio))
    assert len(set(ratios))==len(ratios)
    return {"boundary_hessian_equals_coarse_at_every_chamber":True,"moves":moves,
            "interior_mode_counts":[n for n,p in pivots],
            "interior_determinants":[str(p) for n,p in pivots],
            "after_over_before_determinants_for_external_pins_0_1_2":ratios}


def null_cap_and_packets():
    r,c,a,b,tau = sp.symbols("r c a b tau",nonzero=True)
    base = sp.Matrix([[0,r,c,0],[-r,0,0,0],[-c,0,0,-1],[0,0,1,0]])
    pair = sp.Matrix([[0,1],[-1,0]])
    poisson = sp.diag(base,pair).inv()
    constraint = sp.Matrix([0,-b,-a,0,0,1])
    flow = poisson@constraint
    projection = sp.eye(6)-flow@sp.eye(6)[4,:]/flow[4]
    assert projection@flow==sp.zeros(6,1)
    # z1,z2 corrected by transport to the beta=0 section are relational.
    for gauge in [sp.eye(6)[4,:],sp.Matrix([[0,0,0,-tau,1,0]])]:
        conditions = constraint.T.col_join(gauge)
        gram = conditions@poisson@conditions.T
        reduced = poisson-poisson@conditions.T@gram.inv()@conditions@poisson
        invariant = projection[:2,:]@reduced@projection[:2,:].T
        assert (invariant-base.inv()[:2,:2]).applyfunc(sp.simplify)==sp.zeros(2)
    raw_tied = sp.factor(reduced[0,1])
    assert sp.simplify(raw_tied+1/(r-tau*b*c/(1+tau*a)))==0

    x = sp.Symbol("x")
    profile = (x-1)**2*(2-x)**2
    energy = sp.diff(profile,x)**2
    primitive = sp.integrate(energy,x)
    weighted = sp.integrate(x*energy,x)
    total = sp.integrate(energy,(x,1,2))
    from_x = sp.lambdify(x,primitive.subs(x,2)-primitive,"numpy")
    weighted_from_x = sp.lambdify(x,weighted.subs(x,2)-weighted,"numpy")
    rows = []
    for fraction in [.5,1.,1.5]:
        controls = []
        for h in [1e-4,1e-8,1e-16,1e-32]:
            scale = fraction*np.log(1/h)/float(total)
            def focusing(position):
                position = max(position,1.)
                return scale*(from_x(position)-h*weighted_from_x(position))
            excess = h*(np.expm1(focusing(1.))+quad(lambda x:np.expm1(focusing(x)),1,2)[0])
            controls.append({"width":h,"clock_excess_over_shear_free":float(excess),
                             "log_slope_from_origin":float(np.log(excess)/np.log(h))})
        assert abs(controls[-1]["log_slope_from_origin"]-(1-fraction))<.02
        rows.append({"fraction_of_critical_amplitude_squared":fraction,"controls":controls})
    return {"raw_tied_section_bracket":str(raw_tied),"relational_bracket":"-1/r",
            "profile_derivative_squared_integral":str(total),
            "critical_law":"amplitude^2=4*h*log(1/h)/profile_derivative_squared_integral",
            "nonlinear_corner_clock":rows}


if __name__=="__main__":
    print(json.dumps({"fcc_auxiliaries":local_auxiliaries(),"mixed_pachner":mixed_pachner(),
                      "null_cap_and_corner":null_cap_and_packets()},indent=2))
