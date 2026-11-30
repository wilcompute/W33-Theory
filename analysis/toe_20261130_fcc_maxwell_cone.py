"""Positive FCC Maxwell Hodge operators with the same cone as the scalar stencil."""
from fractions import Fraction
from itertools import combinations, permutations, product
import json
from math import factorial

import numpy as np
from scipy.linalg import null_space
import sympy as sp

from toe_20261130_fcc_conserved_exchange import PAIRS, simplex_sources
from toe_20261130_fcc_lorentzian_regge import EDGES, STEPS, metric
from toe_20261130_fcc_scalar_cone import BONDS, TIME_SQUARED, arcsine_coefficient, transfer_symbol


FACE_PAIRS = list(combinations(range(3),2))
BOND_ARRAY = np.array(BONDS)


def hodge_symbol(momentum, order, inversion_symmetric=True):
    """The derivative of s_N along the radial x segment distributes its bond weights."""
    x = np.sin(np.asarray(momentum) @ BOND_ARRAY.T / 2)**2
    q = [0] + [float(arcsine_coefficient(j))*np.sum(x**j) for j in range(1,order+1)]
    derivative = [np.zeros(6)] + [j*float(arcsine_coefficient(j))*x**(j-1) for j in range(1,order+1)]
    powers = [1]+[0]*order
    weights = np.zeros(6)
    for r in range(1,order+1):
        weight = 2*(-1)**(r+1)*float(TIME_SQUARED)**(r-1)/factorial(2*r)
        for degree in range(r,order+1):
            weights += weight*r/degree*sum(
                (powers[degree-j]*derivative[j] for j in range(1,degree-r+2)), np.zeros(6))
        powers = [sum(powers[degree-j]*q[j] for j in range(1,degree-r+2)) for degree in range(order+1)]
    assert min(weights)>0
    hodge = (BOND_ARRAY.T * (weights/4)) @ BOND_ARRAY
    if inversion_symmetric:
        phase = np.exp(1j*np.asarray(momentum))
        hodge = hodge*(1+np.outer(phase,phase.conj()))/2
    return hodge


def exact_hodge_weights(order=3):
    variables = sp.symbols("x:6")
    q = sum(arcsine_coefficient(j)*x**j for j in range(1,order+1) for x in variables)
    kinetic = 0
    for r in range(1,order+1):
        coefficient = 2*(-1)**(r+1)*TIME_SQUARED**(r-1)/factorial(2*r)
        kinetic += sum(coefficient*c*sp.prod(x**k for x,k in zip(variables,powers))
                       for powers,c in sp.Poly(q**r,*variables).terms() if sum(powers)<=order)
    terms = sp.Poly(kinetic,*variables).terms()
    weights = [sp.Poly(sum(c*powers[i]/sum(powers)*sp.prod(x**(value-int(j == i))
                           for j,(x,value) in enumerate(zip(variables,powers)))
                           for powers,c in terms if powers[i]),*variables)
               for i in range(6)]
    assert sp.expand(kinetic-sum(w.as_expr()*x for w,x in zip(weights,variables))) == 0
    assert all(w.total_degree() <= order-1 and w.as_expr().subs(dict.fromkeys(variables,0)) == 1
               for w in weights)
    return [[[powers,str(c)] for powers,c in w.terms()] for w in weights]


def exterior_square(hodge):
    return np.array([[hodge[i,k]*hodge[j,l]-hodge[i,l]*hodge[j,k]
                      for k,l in FACE_PAIRS] for i,j in FACE_PAIRS])


def curl_matrix(delta):
    curl = np.zeros((3,3),dtype=complex)
    for row,(i,j) in enumerate(FACE_PAIRS):
        curl[row,i],curl[row,j] = -delta[j],delta[i]
    return curl


def exact_curl_check():
    h = sp.Matrix(3,3,sp.symbols("h0:9"))
    x = sp.Matrix(sp.symbols("d0:3"))
    y = sp.Matrix(sp.symbols("c0:3"))

    def curl(v):
        result = sp.zeros(3)
        for row,(i,j) in enumerate(FACE_PAIRS):
            result[row,i],result[row,j] = -v[j],v[i]
        return result

    compound = sp.Matrix([[h[i,k]*h[j,l]-h[i,l]*h[j,k] for k,l in FACE_PAIRS] for i,j in FACE_PAIRS])
    assert curl(x)*x == sp.zeros(3,1)
    equality = curl(y).T*compound*curl(x)-(y.T*h*x)[0]*h+h*x*y.T*h
    assert equality.applyfunc(sp.expand) == sp.zeros(3)


def matched_modes():
    rows = []
    for order in [1,2,3,6]:
        min_hodge,spread,cone_error,identity_error,inversion_error = 1.,0.,0.,0.,0.
        for ks in list(product(range(7),repeat=3))[1:]:
            p = 2*np.pi*np.array(ks)/7
            delta = np.exp(1j*p)-1
            g = hodge_symbol(p,order)
            u = np.diag(np.exp(-1j*p))
            inversion_error = max(inversion_error,np.max(np.abs(u.conj().T @ hodge_symbol(-p,order)@u-g)))
            min_hodge = min(min_hodge,np.linalg.eigvalsh(g)[0])
            s = (delta.conj() @ g @ delta).real
            curl = curl_matrix(delta)
            magnetic = curl.conj().T @ exterior_square(g) @ curl
            identity = s*g-np.outer(g@delta, (g@delta).conj())
            identity_error = max(identity_error,np.max(abs(magnetic-identity)))
            w = null_space((delta.conj()@g)[None,:])
            assert w.shape == (3,2)
            h = np.linalg.cholesky(w.conj().T @ g @ w)
            inverse = np.linalg.inv(h)
            physical = inverse @ (w.conj().T@magnetic@w) @ inverse.conj().T
            branches = float(TIME_SQUARED)*np.linalg.eigvalsh(physical)
            scalar = transfer_symbol(p,order)
            spread = max(spread,abs(branches[0]-branches[1]))
            cone_error = max(cone_error,np.max(abs(branches-scalar)))
        assert min_hodge>.24 and max(spread,cone_error,identity_error,inversion_error)<2e-14
        rows.append({"order":order,"spatial_modes":342,"minimum_electric_hodge_eigenvalue":min_hodge,
                     "max_photon_branch_splitting":spread,"max_scalar_photon_difference":cone_error,
                     "max_exterior_square_residual":identity_error,
                     "max_inversion_covariance_residual":inversion_error})
    return rows


def simplex_field(nodes,potential,momentum):
    """Whitney curvature from diagonal edge integrals averaged over primitive paths."""
    integrals = {}
    for i,j in EDGES:
        delta = nodes[j]-nodes[i]
        axes = np.flatnonzero(delta)
        paths = list(permutations(axes))
        total = 0j
        for path in paths:
            anchor = nodes[i].copy()
            for axis in path:
                total += np.exp(1j*anchor@momentum)*potential[axis]
                anchor[axis] += 1
        integrals[i,j] = total/len(paths)
    triangle = np.zeros((4,4),dtype=complex)
    for i,j in combinations(range(4),2):
        triangle[i,j] = integrals[0,i+1]+integrals[i+1,j+1]-integrals[0,j+1]
        triangle[j,i] = -triangle[i,j]
    arrows_inverse = np.linalg.inv(nodes[1:]-nodes[0])
    return arrows_inverse@triangle@arrows_inverse.T


def bare_gravity_stress(inversion_symmetric):
    g = np.asarray(metric(sp.Rational(TIME_SQUARED)),dtype=float)
    inverse = np.linalg.inv(g)
    simplices = list(simplex_sources())
    rows = []

    def photon(spatial, index):
        delta = np.exp(1j*spatial)-1
        h = hodge_symbol(spatial,3,inversion_symmetric=inversion_symmetric)
        p = np.r_[2*np.arcsin(np.sqrt(transfer_symbol(spatial,3))/2),spatial]
        transversal = null_space((delta.conj()@h)[None,:])
        a = transversal[:,index]
        norm = np.sqrt((a.conj()@h@a).real)
        return p,np.r_[0,a/norm]

    for scale in [.4,.2,.1,.05]:
        p,a = photon(scale*np.array([1.,.23,-.17]),0)
        q,b = photon(scale*np.array([.23,-.61,.41]),1)
        total = p+q
        source = np.zeros(15,dtype=complex)
        max_em = 0.
        for nodes,indices,anchors,reconstruct in simplices:
            f = simplex_field(nodes,a,p)
            k = simplex_field(nodes,b,q)
            pure = np.exp(1j*p)-1
            max_em = max(max_em,np.max(np.abs(simplex_field(nodes,a+pure,p)-f)))
            identity = np.sum(f*(inverse@k@inverse))
            stress = inverse@(f@inverse@k.T+k@inverse@f.T)@inverse - inverse*identity/2
            components = np.array([stress[i,j]*(1 if i == j else 2) for i,j in PAIRS])
            source[indices] += np.exp(-1j*(anchors @ total))*(reconstruct.T@components)/24
        gauge = 2*(np.exp(1j*np.array(STEPS)@total)-1)[:,None]*(np.array(STEPS)@g)
        residual = np.linalg.norm(gauge.conj().T@source)/(np.linalg.norm(gauge)*np.linalg.norm(source))
        assert max_em < 1e-13 and residual > 1e-8
        rows.append({"momentum_scale":scale,"max_electromagnetic_gauge_shift":max_em,
                     "relative_bare_gravitational_ward_residual":residual})
    ratios = [a["relative_bare_gravitational_ward_residual"]/b["relative_bare_gravitational_ward_residual"]
              for a,b in zip(rows,rows[1:])]
    if inversion_symmetric:
        assert all(3.8 < r < 4.2 for r in ratios)
    else:
        assert all(1.9 < r < 2.1 for r in ratios)
    return rows


def physical_shell_jet():
    """A derivative of the photon kinetic matrix on its screen is scalar."""
    inverse_u = 1/float(TIME_SQUARED)

    def symbols(p):
        g = hodge_symbol(p[1:],3)
        d = np.exp(1j*p[1:])-1
        c = curl_matrix(d)
        temporal = 4*np.sin(p[0]/2)**2*inverse_u
        photon = c.conj().T @ exterior_square(g) @ c - temporal*g
        scalar = transfer_symbol(p[1:],3)*inverse_u-temporal
        return photon,scalar

    error = 0.
    for spatial in [np.array([1.,.23,-.17]),np.array([.23,-.61,.41]),np.array([1.9,-.4,1.1])]:
        phase = 2*np.arcsin(np.sqrt(transfer_symbol(spatial,3))/2)
        p = np.r_[phase,spatial]
        hodge = hodge_symbol(spatial,3)
        d = np.exp(1j*spatial)-1
        screen = null_space((d.conj()@hodge)[None,:])
        for shift in 2e-5*np.eye(4):
            a,sa = symbols(p+shift)
            b,sb = symbols(p-shift)
            mismatch = screen.conj().T @ (a-b-(sa-sb)*hodge) @ screen
            error = max(error,np.max(np.abs(mismatch))/(4e-5))
    assert error < 2e-8
    return float(error)


if __name__ == "__main__":
    exact_curl_check()
    print(json.dumps({"status":"PASS","exact_polynomial_curl_identity":True,
                      "order_three_bond_weights":exact_hodge_weights(),
                      "matched_maxwell_modes":matched_modes(),
                      "max_physical_screen_derivative_mismatch":physical_shell_jet(),
                      "uncentered_bare_maxwell_stress_ward":bare_gravity_stress(False),
                      "inversion_symmetric_bare_maxwell_stress_ward":bare_gravity_stress(True)},
                     indent=2))
