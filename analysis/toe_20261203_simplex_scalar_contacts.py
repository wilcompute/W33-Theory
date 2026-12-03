"""Microscopic scalar length derivatives and an exact-cone locality control."""
import json
from itertools import permutations

import numpy as np
import sympy as sp

from toe_20261130_fcc_conserved_exchange import BASIS, EDGES, STEPS, STEP_INDEX, metric_samples
from toe_20261130_fcc_lorentzian_regge import positions
from toe_20261201_fcc_hard_scalar_exchange import ETA, ETA_INV, GRAVITY
from toe_20261201_fcc_smooth_exact_cone import U, spatial_jet
from toe_20261202_fcc_cubic_resonance import bare_source, on_shell, pole_screen


def metric_weight(h):
    g = ETA+h
    return np.sqrt(np.linalg.det(g)/np.linalg.det(ETA))*np.linalg.inv(g)


def derivatives(h,j):
    e = ETA_INV
    a,b = e@h,e@j
    ta,tb = np.trace(a),np.trace(b)
    first = ta*e/2-a@e
    second = (a@b+b@a)@e-(ta*b+tb*a)@e/2
    second += (ta*tb/4-np.trace(a@b)/2)*e
    return first,second


def simplex_contacts(p,q,edge1,edge2,g1,g2):
    first,second = 0j,0j
    finite_first,finite_second = 0j,0j
    step = 2e-4
    tensor_basis = np.asarray([np.array(h,dtype=float) for h in BASIS])
    for order in permutations(range(4)):
        nodes = np.array(positions(order))
        differences = [tuple(nodes[b]-nodes[a]) for a,b in EDGES]
        reconstruction = np.array(metric_samples(differences).inv(),dtype=float)
        values = [np.array([amplitudes[STEP_INDEX[d]]*np.exp(1j*nodes[a]@momentum)
                            for (a,b),d in zip(EDGES,differences)])
                  for amplitudes,momentum in ((edge1,g1),(edge2,g2))]
        h,j = (np.einsum("a,aij->ij",reconstruction@v,tensor_basis) for v in values)
        gradients = [np.linalg.solve(nodes[1:],np.expm1(1j*(nodes[1:]@wave))) for wave in (p,q)]
        a,b = gradients
        f,s = derivatives(h,j)
        first += a@f@b/24
        second += a@s@b/24
        finite_first += a@(metric_weight(step*h)-metric_weight(-step*h))@b/(48*step)
        mixed = sum(u*v*metric_weight(step*(u*h+v*j)) for u in (-1,1) for v in (-1,1))
        finite_second += a@mixed@b/(96*step**2)
    return [first,second,finite_first,finite_second]


def replay():
    k = .98*np.array([1.,.37,-.29])/1.29
    p,q = (on_shell(t*k) for t in (.42,.58))
    screen,_,gauge = pole_screen(p+q)
    g1 = -p-q
    edge = screen[:,0].conj()
    bare = bare_source(p,q)
    three,_,three_finite,_ = simplex_contacts(p,q,edge,edge,g1,np.zeros(4))
    np.testing.assert_allclose(three,edge@bare,atol=1e-11)
    np.testing.assert_allclose(three_finite,three,atol=1e-8)
    ward = np.linalg.norm(gauge.conj().T@bare)
    assert ward>1e-4
    g1 = np.array([.031,.27,-.17,.11])
    g2 = -(p+q+g1)
    rng = np.random.default_rng(95)
    edge1,edge2 = rng.normal(size=(2,len(STEPS)))*.03
    _,quartic,_,quartic_fd = simplex_contacts(p,q,edge1,edge2,g1,g2)
    np.testing.assert_allclose(quartic,quartic_fd,atol=1e-8)
    _,crossed,_,_ = simplex_contacts(p,q,edge2,edge1,g2,g1)
    np.testing.assert_allclose(crossed,quartic,atol=1e-13)
    assert abs(quartic)>1e-7
    scale = sp.sqrt(3)/16
    axis = np.array([.71,0.,0.])
    phase = 2*np.arcsin(np.sqrt(U*spatial_jet(axis)[0])/2)
    np.testing.assert_allclose(phase,float(scale)*axis[0],atol=1e-14)
    diagonal = np.array([.71,.71,0.])
    diagonal_phase = 2*np.arcsin(np.sqrt(U*spatial_jet(diagonal)[0])/2)
    np.testing.assert_allclose(diagonal_phase,.71/8,atol=1e-14)
    ratio = (sp.Rational(1,8)/scale).simplify()
    assert ratio.is_rational is False
    # A rational slope in one direction alone can be supplied by q
    # internal shift states. The irrational ratio is the two-ray test.
    z,s = sp.symbols("z s")
    shift = sp.Matrix([[0,0,z],[1,0,0],[0,1,0]])
    assert shift.charpoly(s).as_expr()==s**3-z
    return {"status":"PASS","bare_on_shell_cubic":abs(three),"bare_on_shell_ward_residual":float(ward),
            "mixed_length_contact":abs(quartic),"mixed_length_fd_error":abs(quartic-quartic_fd),
            "exact_axis_slope":str(scale),"diagonal_to_axis_slope_ratio":str(ratio)}


if __name__=="__main__":
    print(json.dumps(replay(),indent=2))
