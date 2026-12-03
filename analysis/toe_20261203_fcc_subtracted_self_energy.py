"""Subtracted two-scalar self-energy comparator using the entire FCC zone."""
import json
from math import log, pi, sqrt

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import null_space
from scipy.optimize import brentq
from scipy.stats import qmc

from toe_20261201_fcc_hard_scalar_exchange import ETA, ETA_INV, vertex
from toe_20261201_fcc_smooth_exact_cone import B, EDGE_ARRAY, U
from toe_20261202_fcc_cubic_resonance import on_shell, pole_screen, wrap


def tensor_cut():
    spatial = np.array([.98,.58,.43])
    edge = on_shell(spatial)
    screen,slope,_ = pole_screen(edge)
    screen = screen@np.linalg.inv(np.linalg.cholesky(slope).conj().T)
    metric = np.linalg.cholesky(ETA_INV[1:,1:]).T
    axis = metric@spatial
    length = np.linalg.norm(axis)
    tangent = np.linalg.solve(metric,null_space(axis[None,:]))
    near = min(.001,(sqrt(U/2)-edge[0])/2)
    assert near>0
    xi = 1+near/edge[0]
    # Global bond-energy bound excludes every momentum outside the
    # linear dispersion chart from this near-edge interval.
    assert xi*edge[0]<sqrt(U/2)
    bond = abs(B@spatial)
    assert np.max((bond+np.sqrt(bond*bond+(xi*xi-1)*length*length*2))/2)<1
    covectors = EDGE_ARRAY@ETA

    def weighted_outer(p,q):
        p,q = on_shell(p),on_shell(q)
        total = edge.copy()
        total[0] = p[0]+q[0]
        gauge = 2*np.expm1(1j*EDGE_ARRAY@total)[:,None]*covectors
        transverse = screen-gauge@np.linalg.lstsq(gauge,screen,rcond=None)[0]
        source = vertex(p,q)
        assert np.linalg.norm(gauge.conj().T@source)<1e-8
        s = transverse.conj().T@source
        return U**2/(8*np.sin(p[0])*np.sin(q[0]))*np.outer(s,s.conj())

    def density(delta):
        xi = 1+delta/edge[0]
        a,w = leggauss(10)
        result = np.zeros((2,2),complex)
        azimuths = 6 if delta else 1
        factor = length**2/(8*sqrt(U)*np.linalg.det(metric)*(2*pi)**2)
        for eta,weight in zip(a,w):
            radial = .5*length*sqrt((xi*xi-1)*(1-eta*eta))
            for phi in 2*pi*np.arange(azimuths)/azimuths:
                p = (1+xi*eta)*spatial/2+radial*tangent@np.array([np.cos(phi),np.sin(phi)])
                result += factor*weight*(xi*xi-eta*eta)/azimuths*weighted_outer(p,spatial-p)
        return result

    anchor = density(0.)
    nodes,weights = leggauss(10)
    detuning = (1+nodes)*near/2
    correction = np.array([density(d)-anchor for d in detuning])
    momenta = qmc.Sobol(3,scramble=True,seed=713).random_base2(10)*2*pi-pi
    tail_detuning,tail_matrices = [],[]
    for p in momenta:
        q = wrap(spatial-p)
        delta = on_shell(p)[0]+on_shell(q)[0]-edge[0]
        tail_detuning.append(delta)
        tail_matrices.append(weighted_outer(p,q) if delta>=near else np.zeros((2,2),complex))
    tail_detuning = np.asarray(tail_detuning)
    tail_matrices = np.asarray(tail_matrices)
    reference = .03
    controls = []
    g = .12
    for count in [256,512,1024]:
        def self_energy(binding):
            difference = 1/(binding+detuning)-1/(reference+detuning)
            near_correction = np.einsum("a,aij->ij",weights*difference,correction)*near/2
            threshold = anchor*(log(1+near/binding)-log(1+near/reference))
            d = tail_detuning[:count]
            tail = np.einsum("a,aij->ij",1/(binding+d)-1/(reference+d),tail_matrices[:count])/count
            return threshold+near_correction+tail
        roots = [brentq(lambda x:x-g*g*np.linalg.eigvalsh(self_energy(x))[j],
                        1e-12,reference,xtol=1e-15) for j in range(2)]
        residues = []
        for j,x in enumerate(roots):
            step = x/200
            derivative = (np.linalg.eigvalsh(self_energy(x+step))[j]-
                          np.linalg.eigvalsh(self_energy(x-step))[j])/(2*step)
            residues.append(float(1/(1-g*g*derivative)))
        assert all(0<z<1 for z in residues)
        controls.append({"whole_zone_points":count,"binding_phases":roots,
                         "projected_pole_residues":residues})
    np.testing.assert_allclose(controls[-1]["binding_phases"],controls[-2]["binding_phases"],
                               rtol=.03,atol=0.)
    return {"status":"PASS","threshold_phase":float(edge[0]),"exact_ellipsoid_window":near,
            "subtraction_below_threshold":reference,"coupling":g,
            "constant_cut_eigenvalues":np.linalg.eigvalsh(anchor).tolist(),"controls":controls}


if __name__=="__main__":
    print(json.dumps(tensor_cut(),indent=2))
