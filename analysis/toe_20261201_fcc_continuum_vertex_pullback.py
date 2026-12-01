"""A metric congruence that transports the continuum scalar vertex to FCC edges."""
from functools import lru_cache
import json

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import null_space
from scipy.special import expit
import sympy as sp

from toe_20261130_fcc_conserved_exchange import PAIRS
from toe_20261130_fcc_shared_graviton_cone import edge_map_exact
from toe_20261130_fcc_soft_charge_obstruction import FIRST, SECOND
from toe_20261201_fcc_hard_scalar_exchange import (
    ETA, ETA_INV, G, GRAVITY, collision, continuum_exchange, hard_exchange, massless, vertex,
)
from toe_20261201_fcc_smooth_exact_cone import B, LOW, U, hodge_at, scalar_and_multiplier, ward_vertex


Z, MAP = edge_map_exact()
EDGE_MAP = sp.lambdify(Z,MAP,"numpy")
GAUSS_X,GAUSS_W = np.polynomial.legendre.leggauss(12)


def factor(p):
    v = np.sqrt(U*(p[1:]@ETA_INV[1:,1:]@p[1:]))
    theta = p[0]
    return np.sinc((v+theta)/(2*np.pi))*np.sinc((v-theta)/(2*np.pi))


def chart_metric(p):
    center = np.exp(-.5j*p[1:])
    inverse = ETA_INV.copy()
    inverse[1:,1:] = (center[:,None]*hodge_at(p[1:])*center.conj()[None,:]).real
    diagonal = np.sinc(p/(2*np.pi))
    return inverse,diagonal,(diagonal[:,None]*inverse*diagonal[None,:])/factor(p)


@lru_cache(maxsize=192)
def map_for_momentum(momentum):
    p = np.array(momentum)
    assert max(abs(B@p[1:]))<LOW and abs(p[0])<.5
    inverse,diagonal,chart = chart_metric(p)
    difference = chart-ETA_INV
    assert abs(p@difference@p)<1e-13
    assert abs(scalar_and_multiplier(p)[0]-factor(p)*(p@ETA_INV@p))<2e-13

    def tangent(x):
        return (chart_metric(x)[2]-ETA_INV)@x

    skew = np.zeros((4,4))
    step = 1e-5
    if np.linalg.norm(p):
        for x,w in zip((GAUSS_X+1)/2,GAUSS_W/2):
            point = x*p
            derivative = np.column_stack([(tangent(point+step*e)-tangent(point-step*e))/(2*step)
                                         for e in np.eye(4)])
            skew += w*x*(derivative-derivative.T)
        # Eliminate harmless differentiation roundoff in the exact Koszul identity.
        residue = difference@p-skew@p
        assert np.linalg.norm(residue)<1e-9
        skew += (np.outer(residue,p)-np.outer(p,residue))/(p@p)

    def flow(t,flat):
        velocity = np.linalg.solve(ETA_INV+t*difference,(skew-difference)/2)
        return (velocity@flat.reshape(4,4)).ravel()

    integrated = solve_ivp(flow,(0,1),np.eye(4).ravel(),rtol=2e-12,atol=2e-14)
    assert integrated.success
    matrix = diagonal[:,None]*integrated.y[:,-1].reshape(4,4)
    np.testing.assert_allclose(matrix@p,2*np.sin(p/2),atol=1e-12)
    np.testing.assert_allclose(matrix.T@inverse@matrix,factor(p)*ETA_INV,atol=2e-10,rtol=2e-11)
    return matrix


def covariants(p):
    matrix = map_for_momentum(tuple(p))
    i = np.linalg.inv(matrix)
    mapped = EDGE_MAP(*np.exp(1j*p))[:10]
    phase = np.exp(-.5j*np.array([p[a]+p[b] for a,b in PAIRS]))

    def transform(row):
        h = np.zeros((4,4),dtype=complex)
        for (a,b),value in zip(PAIRS,row):
            h[a,b] = h[b,a] = value
        return i@h@i.T

    return factor(p)**1.5*np.array([transform(c) for c in (phase[:,None]*mapped).T])


def continuum_vertex(p,q):
    raised_p,raised_q = ETA_INV@p,ETA_INV@q
    stress = np.outer(raised_p,raised_q)+np.outer(raised_q,raised_p)-ETA_INV*(p@raised_q)
    return np.sqrt(factor(p)*factor(q))/2*np.einsum("aij,ij->a",covariants(-p-q),stress)


def cutoff(x,inner,outer):
    t = (abs(float(x))-inner)/(outer-inner)
    if t<=0:
        return 1.
    if t>=1:
        return 0.
    return float(expit(1/t-1/(1-t)))


def filter_momentum(p):
    p = (p+np.pi)%(2*np.pi)-np.pi
    return cutoff(p[0],.28,.45)*np.prod([cutoff(k,.84,.96) for k in B@p[1:]])


def patched_vertex(p,q):
    p = (p+np.pi)%(2*np.pi)-np.pi
    q = (q+np.pi)%(2*np.pi)-np.pi
    combined = filter_momentum(p)*filter_momentum(q)*filter_momentum(p+q)
    if combined == 0:
        return vertex(p,q)
    if combined == 1:
        return continuum_vertex(p,q)
    return combined*continuum_vertex(p,q)+(1-combined)*vertex(p,q)


def transported_ward_target(p,q):
    total = p+q
    a = map_for_momentum(tuple(-total))
    phase = np.exp(.5j*total)
    gauge_map = factor(total)**1.5*np.linalg.solve(a,phase[:,None]*ETA)
    k,l = p@ETA_INV@p,q@ETA_INV@q
    return -1j*np.sqrt(factor(p)*factor(q))*gauge_map.T@(k*(ETA_INV@q)+l*(ETA_INV@p))


def photon_curvature(p,link):
    transform = map_for_momentum(tuple(p))
    continuum = factor(p)*np.linalg.solve(transform,np.exp(-.5j*p)*link)
    return 1j*(np.outer(p,continuum)-np.outer(continuum,p))


def photon_vertex(p,q,left,right):
    p = (p+np.pi)%(2*np.pi)-np.pi
    q = (q+np.pi)%(2*np.pi)-np.pi
    blend = filter_momentum(p)*filter_momentum(q)*filter_momentum(p+q)
    if not blend:
        return np.zeros(15,dtype=complex)
    a,b = photon_curvature(p,left),photon_curvature(q,right)
    stress = ETA_INV@(a@ETA_INV@b.T+b@ETA_INV@a.T)@ETA_INV
    stress -= ETA_INV*np.sum(a*(ETA_INV@b@ETA_INV))/2
    return blend*np.einsum("aij,ij->a",covariants(-p-q),stress)/2


def physical_photon(p,index):
    d = np.expm1(1j*p[1:])
    m = hodge_at(p[1:])
    screen = null_space((d.conj()@m)[None,:])
    return np.r_[0,screen[:,index]]


def check_photon_vertex():
    p,q = [massless(x) for x in [np.array([.2,.04,-.1]),np.array([-.08,.27,.06])]]
    a,b = physical_photon(p,0),physical_photon(q,1)
    source = photon_vertex(p,q,a,b)
    _,gauge = GRAVITY(p+q,3)
    on_shell = np.linalg.norm(gauge.conj().T@source)
    assert np.linalg.norm(source)>1e-4 and on_shell < 1e-10
    em = max(np.linalg.norm(photon_vertex(p,q,*pair)-source) for pair in
             [(a+np.expm1(1j*p),b),(a,b+np.expm1(1j*q))])
    assert em<1e-12
    p = p+np.array([.04,0,0,0])
    q = q-np.array([.02,0,0,0])
    k = p+q
    f,h = photon_curvature(p,a),photon_curvature(q,b)
    ff,hh = ETA_INV@f@ETA_INV,ETA_INV@h@ETA_INV
    r,s = p@ff,q@hh
    gauge_map = factor(k)**1.5*np.linalg.solve(map_for_momentum(tuple(-k)),np.exp(.5j*k)[:,None]*ETA)
    expected = -1j*gauge_map.T@(hh@ETA@r+ff@ETA@s)
    _,gauge = GRAVITY(k,3)
    residual = np.linalg.norm(expected-gauge.conj().T@photon_vertex(p,q,a,b))
    assert residual<1e-10
    centered = np.exp(-.5j*p)*a
    wave = 2*np.sin(p/2)
    lattice_curvature = 1j*(np.outer(wave,centered)-np.outer(centered,wave))
    inverse,_,_ = chart_metric(p)
    kinetic_error = abs(np.vdot(lattice_curvature,inverse@lattice_curvature@inverse) -
                        np.vdot(f,ETA_INV@f@ETA_INV))
    assert kinetic_error<1e-11
    return {"electromagnetic_ward_residual":float(em),"on_shell_gravitational_ward_residual":float(on_shell),
            "off_shell_gravitational_ward_residual":float(residual),
            "off_shell_maxwell_action_residual":float(kinetic_error)}


def check_cubic_noether():
    rows = []
    for p,q in [(np.array([.05,.4,.1,.12]),np.array([-.11,-.12,.16,-.2])),
                (np.array([.05,.47,.1,.12]),np.array([-.11,.43,.16,.2])),
                (np.array([-.07,1.18,-.31,.1]),np.array([.12,.27,.11,-.14]))]:
        total = p+q
        blend = filter_momentum(p)*filter_momentum(q)*filter_momentum(total)
        _,gauge = GRAVITY(total,3)
        expected = blend*transported_ward_target(p,q) if blend else 0
        if blend < 1:
            expected = expected+(1-blend)*(ETA@ward_vertex(p,q)[1])/2
        actual = gauge.conj().T@patched_vertex(p,q)
        residual = np.linalg.norm(actual-expected)
        assert residual<1e-9
        rows.append({"protected_vertex_weight":float(blend),"off_shell_ward_residual":float(residual)})
    assert rows[0]["protected_vertex_weight"]==1 and rows[-1]["protected_vertex_weight"]==0
    assert 0<rows[1]["protected_vertex_weight"]<1
    return rows


def collinear():
    rows = []
    for scale in [1.,.5,.25]:
        p,q = [massless(scale*x*np.array([1.,.37,-.29])) for x in (.21,.33)]
        h,g = GRAVITY(p+q,3)
        basis = null_space(g.conj().T)
        vals,modes = np.linalg.eigh(basis.conj().T@h@basis)
        screen = basis@modes[:,np.argsort(abs(vals))[:2]]
        raw = np.linalg.norm(screen.conj().T@vertex(p,q))
        transported = np.linalg.norm(screen.conj().T@patched_vertex(p,q))
        assert raw>1e-7 and transported<2e-12
        rows.append({"scale":scale,"old_tensor_residue_norm":float(raw),"pulled_back_tensor_residue_norm":float(transported)})
    return rows


def tree_scattering():
    scale = 2*np.arctan(.1)
    a,b = scale*np.array(FIRST),scale*np.array(SECOND)
    cyclic = [massless(a),massless(b),-massless(np.roll(a,1)),-massless(np.roll(b,1))]
    noncyclic = collision(.16,.023)
    spatial_frame = np.linalg.cholesky(G).T
    inverse = np.linalg.inv(spatial_frame)
    t = .035
    rot = np.array([[np.cos(t),0,np.sin(t)],[0,1,0],[-np.sin(t),0,np.cos(t)]])
    rotated = [np.r_[p[0],spatial_frame.T@rot@inverse.T@p[1:]] for p in noncyclic]
    rows = []
    for label,hard in [("cyclic",cyclic),("nearby",noncyclic),("rotated",rotated)]:
        amp,ward = hard_exchange(hard,source=patched_vertex)
        pivot,_ = hard_exchange(hard,"edge_pivot",source=patched_vertex)
        norm = np.prod([np.sqrt(factor(p)) for p in hard])
        target = -.25*continuum_exchange(hard)
        assert abs(amp/norm-target)<2e-10 and abs(amp-pivot)<2e-10
        rows.append({"case":label,"canonical_tree_exchange":[float((amp/norm).real),float((amp/norm).imag)],
                     "continuum_exchange":float(target),"max_edge_ward_residual":ward})
    assert abs(rows[-1]["canonical_tree_exchange"][0]-rows[-2]["canonical_tree_exchange"][0])<2e-10
    return rows


if __name__ == "__main__":
    print(json.dumps({"status":"PASS","off_shell_cubic_noether_controls":check_cubic_noether(),
                      "collinear_controls":collinear(),"continuum_matched_hard_exchange":tree_scattering(),
                      "photon_cubic_ward":check_photon_vertex()},
                     indent=2))
