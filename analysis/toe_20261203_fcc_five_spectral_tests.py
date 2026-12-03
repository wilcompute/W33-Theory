"""Executable controls for null shear, FCC cuts, residues and factorization."""
import json
from itertools import product
from math import log1p, pi, sqrt

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import null_space
from scipy.optimize import brentq

from toe_20261202_fcc_cubic_resonance import deformed_vertex, on_shell, pole_screen
from toe_20261201_fcc_continuum_vertex_pullback import filter_momentum, patched_vertex
from toe_20261201_fcc_hard_scalar_exchange import ETA_INV, GRAVITY, hard_exchange
from toe_20261201_fcc_smooth_exact_cone import B, U


def coordinate_cut():
    # Total maximum bond .98 lies inside the exact cone but beyond the gate.
    spatial = .98*np.array([1.,.37,-.29])/1.29
    total = on_shell(spatial)
    screen, slope, _ = pole_screen(total)
    frame = np.linalg.cholesky(ETA_INV[1:,1:]).T
    axis = frame@spatial
    length = np.linalg.norm(axis)
    tangent = np.linalg.solve(frame, null_space(axis[None,:]))
    prefactor = length**2/(8*sqrt(U)*np.linalg.det(frame)*(2*pi)**2*2)
    report = []
    for order, detuning in [(12,0.),(24,0.),(16,1e-7),(16,1e-6)]:
        xi = 1+detuning/total[0]
        k = total+np.array([detuning,0.,0.,0.])
        kernel,gauge = GRAVITY(k,3)
        basis = screen-gauge@np.linalg.lstsq(gauge,screen,rcond=None)[0]
        external_spatial = (1+.14*xi)*spatial/2
        external_spatial += .5*length*sqrt((xi*xi-1)*(1-.14**2))*tangent[:,0]
        external = (on_shell(external_spatial),on_shell(spatial-external_spatial))
        vertices = (patched_vertex,deformed_vertex)
        if detuning:
            complement = null_space(gauge.conj().T)
            reduced = complement.conj().T@kernel@complement
            responses = [detuning*complement@np.linalg.solve(
                reduced,complement.conj().T@vertex(*external)) for vertex in vertices]
        else:
            responses = [screen@np.linalg.solve(slope,screen.conj().T@vertex(*external))
                         for vertex in vertices]
        nodes, weights = leggauss(order)
        matrices = np.zeros((2,2,2),complex)
        forward = np.zeros(2)
        azimuths = 8 if detuning else 1
        for eta, weight in zip(nodes,weights):
            radial = .5*length*sqrt((xi*xi-1)*(1-eta*eta))
            for phi in np.arange(azimuths)*(2*pi/azimuths):
                spatial_p = (1+xi*eta)*spatial/2+radial*(tangent@np.array([np.cos(phi),np.sin(phi)]))
                p,q = on_shell(spatial_p),on_shell(spatial-spatial_p)
                assert np.linalg.norm(p+q-k)<5e-13
                assert max(np.max(np.abs(B@a[1:])) for a in (p,q))<1
                physical_measure = prefactor*weight*(xi*xi-eta*eta)/azimuths
                physical_measure *= U**2/(4*np.sin(p[0])*np.sin(q[0]))
                for index, vertex in enumerate(vertices):
                    source = vertex(p,q)
                    vector = basis.conj().T@source
                    matrices[index] += physical_measure*np.outer(vector,vector.conj())
                    forward[index] += physical_measure*abs(np.vdot(source,responses[index]))**2
        traces = [float(np.trace(np.linalg.solve(slope,c)).real) for c in matrices]
        normalization = np.linalg.inv(np.linalg.cholesky(slope))
        normalized_eigenvalues = np.linalg.eigvalsh(normalization@matrices[0]@normalization.conj().T)
        assert traces[0]>1e-9 and traces[1]<1e-19
        report.append({"order":order, "detuning":detuning, "positive_cut_traces":traces,
                       "forward_cut_times_detuning_squared":forward.tolist(),
                       "patched_normalized_cut_eigenvalues":normalized_eigenvalues.tolist()})
    assert abs(report[0]["positive_cut_traces"][0]/report[1]["positive_cut_traces"][0]-1)<.005
    assert abs(report[-1]["positive_cut_traces"][0]/report[1]["positive_cut_traces"][0]-1)<.01
    assert abs(report[2]["forward_cut_times_detuning_squared"][0]/
               report[1]["forward_cut_times_detuning_squared"][0]-1)<.005
    return report


def edge_pole_comparator(cut):
    # A bare oscillator exactly at the pair threshold and a flat continuum
    # matched to each of the two normalized right limits, in a supplied window.
    window = .001
    rows = []
    for coefficient in cut[1]["patched_normalized_cut_eigenvalues"]:
        assert coefficient>0
        for coupling in [1.,.25,.0625]:
            weight = coefficient*coupling**2
            x = brentq(lambda d:d-weight*log1p(window/d),1e-19,window,xtol=1e-19)
            residue = 1/(1+weight*window/(x*(x+window)))
            assert 0<x<window and 0<residue<1
            rows.append({"input_cut_eigenvalue":coefficient,"coupling":coupling,
                         "binding_below_edge":x,"bound_state_residue":residue})
    return {"matched_flat_window":window,"controls":rows}


def shear_packets():
    # In variables X=w z^1, the transported bulk kernel is
    # -gamma sign(w-w') cos(m(w-w')) for constant second shear m.
    nodes, weights = leggauss(48)
    f = lambda x:(1-x*x)**3
    df = lambda x:-6*x*(1-x*x)**2
    dg = lambda x:f(x)+x*df(x)
    fn = np.sqrt(weights@(f(nodes)**2))
    gn = np.sqrt(weights@((nodes*f(nodes))**2))
    y = -1+(nodes[:,None]+1)*(nodes[None,:]+1)/2
    w = weights[:,None]*weights[None,:]*(nodes[:,None]+1)/2
    x = nodes[:,None]
    form = (df(x)*dg(y)-dg(x)*df(y))/(fn*gn)
    constant = -2*(weights@(df(nodes)*nodes*f(nodes)))/(fn*gn)
    report = []
    for width in [.08,.02,.005,.00125]:
        # Area and transport correlated across two area sectors. Each has
        # positive bounded inverse area. The bracket is block diagonal here.
        total = sum(probability/area*np.sum(w*form*np.cos(shear*width*(x-y)))
                    for probability,area,shear in [(.35,.8,4.),(.65,1.7,-7.)])
        leading = constant*(.35/.8+.65/1.7)
        report.append({"width":width,"scaled_bracket_over_contact":float(-total/leading)})
    assert abs(report[-1]["scaled_bracket_over_contact"]-1)<.0001
    return report


def alias_spin_test():
    report = []
    for p in [np.array([.31,.52,-.73]), np.array([1.2,-1.4,.61])]:
        masses = sorted(8*sum(np.sin((p/2+pi*np.array(b))/2)**2)
                        for b in product([0,1],repeat=3))[1:]
        assert len(set(masses))==7
        low, high = masses[0], masses[-1]
        # Coefficient of 1/(high-t) in the first-mass angular residue.
        coefficient = 2*low**4/((low-high)*(2*low+high))
        coefficient *= (high+low)*2*high*(-low)/((high-low)*(2*high+low))
        for mass in masses[1:-1]:
            coefficient *= ((mass+low)*(mass+high)*(mass-low-high)/
                            ((mass-low)*(mass-high)*(mass+low+high)))
        assert abs(coefficient)>1e-6
        report.append({"coarse_momentum":p.tolist(),"high_squared_frequencies":masses,
                       "first_residue_largest_crossed_pole_weight":float(coefficient)})
    return report


def six_leg_factorization():
    directions = [np.array([1.,.33,-.21]),np.array([.29,1.,-.19])]
    incoming = [on_shell(.995*d/np.max(np.abs(B@d))) for d in directions]
    a,b = (k[1:] for k in incoming)
    total = sum(incoming)
    shift = np.array([.014,.043,-.051])
    axis = np.array([1.,0.,0.])
    def out(value):
        c = a+shift+value*axis
        return on_shell(c),on_shell(a+b-c)
    value = brentq(lambda h: sum(p[0] for p in out(h))-total[0],-.22,.22,xtol=1e-14)
    central = [*incoming,*[-k for k in out(value)]]
    assert np.linalg.norm(sum(central))<1e-13
    external = [(on_shell(.975*p[1:]),on_shell(.025*p[1:])) for p in incoming]
    report = {}
    for name,vertex in (("patched",patched_vertex),("deformed",deformed_vertex)):
        weights = []
        for parent,(grav,scalar) in zip(incoming,external):
            assert filter_momentum(grav)==0 and np.linalg.norm(parent-grav-scalar)<1e-14
            screen,slope,gauge = pole_screen(grav)
            source = vertex(parent,-scalar)
            assert np.linalg.norm(gauge.conj().T@source)<2e-10
            vector = screen.conj().T@source
            weights.append(float(np.vdot(vector,np.linalg.solve(slope,vector)).real))
        amp,_ = hard_exchange(central,source=vertex)
        norm = abs(amp)**2*np.prod(weights)*np.prod([(U/(2*np.sin(p[0])))**2 for p in incoming])
        report[name] = {"central_exchange":[amp.real,amp.imag],"outer_tensor_weights":weights,
                        "exchange_seed_double_residue_squared":float(norm)}
    assert report["patched"]["exchange_seed_double_residue_squared"]>1e-18
    assert max(report["deformed"]["outer_tensor_weights"])<1e-22
    return report


if __name__=="__main__":
    cut = coordinate_cut()
    print(json.dumps({"status":"PASS", "null_packet_control":shear_packets(),
                      "canonical_pair_cut":cut,"finite_alias_spin":alias_spin_test(),
                      "threshold_edge_pole_comparator":edge_pole_comparator(cut),
                      "six_leg_factorization":six_leg_factorization()},indent=2))
