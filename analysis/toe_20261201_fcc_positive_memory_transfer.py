"""Positive boundary realization of retained and discarded FCC tensor pole data."""
import json
from math import factorial
from pathlib import Path

import numpy as np
from scipy.linalg import expm, null_space

from toe_20261130_fcc_conserved_exchange import matter_source, simplex_sources
from toe_20261201_fcc_cutoff_channel_completion import lattice_energy
from toe_20261201_fcc_hard_scalar_exchange import ETA, GRAVITY


DATA = Path(__file__).resolve().parents[1]/"data"


def pole_data(spatial,simplices):
    theta = lattice_energy(spatial)
    k = np.r_[theta,spatial]
    kernel,gauge = GRAVITY(k,3)
    complement = null_space(gauge.conj().T)
    values,vectors = np.linalg.eigh(complement.conj().T@kernel@complement)
    close = np.argsort(np.abs(values))
    assert max(abs(values[close[:2]])) < 1e-10 and abs(values[close[2]]) > 1e-5
    tensor_modes = complement@vectors[:,close[:2]]
    d = np.array([2e-6,0,0,0])
    slope = tensor_modes.conj().T@(GRAVITY(k+d,3)[0]-GRAVITY(k-d,3)[0])@tensor_modes/(2*d[0])
    assert min(np.linalg.eigvalsh(slope))>0

    frame = np.linalg.cholesky(abs(ETA)).T
    inv = np.linalg.inv(frame)
    a,b = null_space((inv.T@k)[None,1:]).T
    edge_sources = []
    for t in [np.outer(a,a)-np.outer(b,b),np.outer(a,b)+np.outer(b,a)]:
        source = np.zeros((4,4))
        source[1:,1:] = t
        edge_sources.append(matter_source(k,inv@source@inv.T,simplices))
    embedded = tensor_modes.conj().T@np.column_stack(edge_sources)
    residue = embedded.conj().T@np.linalg.solve(slope,embedded)
    # Use the real standing-wave spectral channels, calibrated to both
    # eigenvalues of the traveling-wave residue matrix.
    eigs = np.linalg.eigvalsh(residue)
    assert min(eigs)>0
    return float(theta),eigs


def euclidean_projection(low,high):
    theta_l,residue_l = low
    theta_h,residue_h = high
    a,b = np.exp(-theta_l),np.exp(-theta_h)

    def cov(n):
        return residue_l*a**abs(n)+residue_h*b**abs(n)

    times = np.arange(1,9)
    matrices = []
    for j in range(2):
        os = cov(times[:,None,None]+times[None,:,None])[:,:,j]
        vals = np.linalg.eigvalsh(os)
        assert vals[-2]>1e-6 and np.max(np.abs(vals[:-2]))<1e-13
        matrices.append(vals[-2:].tolist())
    markov_defect = cov(2)-cov(1)**2/cov(0)
    exact = residue_l*residue_h/(residue_l+residue_h)*(a-b)**2
    np.testing.assert_allclose(markov_defect,exact,atol=1e-14)
    assert min(markov_defect)>0
    return {"nonzero_reflection_eigenvalues_per_channel":matrices,"total_reflection_rank":4,
            "one_slice_markov_defect":markov_defect.tolist(),
            "minimum_retained_plus_auxiliary_state_dimension":4}


def inverse_memory(low,high):
    theta_l,residue_l = low
    theta_h,residue_h = high
    c_l,c_h = np.cosh([theta_l,theta_h])
    a_l,a_h = residue_l*np.sinh(theta_l),residue_h*np.sinh(theta_h)
    c_mem = (a_l*c_h+a_h*c_l)/(a_l+a_h)
    mu = np.arccosh(c_mem)
    spectrum_remainder = (c_l-c_mem)*(c_h-c_mem)/(a_l+a_h)
    assert all(mu>theta_l) and all(mu<theta_h) and all(spectrum_remainder<0)
    phase = 2*np.pi*np.arange(512)/512
    cov = a_l/(c_l-np.cos(phase[:,None]))+a_h/(c_h-np.cos(phase[:,None]))
    inverse = np.fft.fft(1/cov,axis=0).real/len(phase)
    delays = np.array([2,5,10,20])
    tail = spectrum_remainder*np.exp(-delays[:,None]*mu)/np.sinh(mu)
    np.testing.assert_allclose(inverse[delays],tail,atol=1e-13)
    return {"memory_exponents":mu.tolist(),"checked_delays":delays.tolist(),
            "inverse_temporal_tail":tail.tolist()}


def pulse_fixture(theta):
    n = np.arange(12)
    return np.column_stack((.63*np.cos(theta*n),.47*np.sin(theta*n+.36)))


def coherent_history(theta,residue,source):
    alpha = np.zeros(2,dtype=complex)
    phase = 0.
    for j in source:
        alpha *= np.exp(-1j*theta)
        kick = 1j*np.sqrt(residue)*j
        phase += np.imag(np.vdot(alpha,kick))
        alpha += kick
    return alpha,phase


def driven_unitarity(high):
    theta,residue = high
    pulses = pulse_fixture(theta)
    alpha,_ = coherent_history(theta,residue,pulses)
    occupancy = abs(alpha)**2
    times = np.arange(len(pulses))
    noise = np.cos((times[:,None]-times[None,:])*theta)
    influence_exponent = np.einsum("ni,nm,mi,i->",pulses,noise,pulses,residue)
    np.testing.assert_allclose(sum(occupancy),influence_exponent,atol=2e-13)
    dim = 34
    lowering = np.diag(np.sqrt(np.arange(1,dim)),1)
    vacuum = np.zeros(dim,dtype=complex)
    vacuum[0] = 1.
    free = np.exp(-1j*theta*np.arange(dim))
    outputs = []
    for j,r in enumerate(residue):
        state = vacuum.copy()
        for strength in pulses[:,j]:
            state = expm(1j*strength*np.sqrt(r)*(lowering+lowering.T))@(free*state)
        probabilities = abs(state)**2
        analytic = np.array([np.exp(-occupancy[j])*occupancy[j]**n/factorial(n) for n in range(dim)])
        np.testing.assert_allclose(probabilities,analytic,atol=2e-11)
        outputs.append(probabilities)
    survival = outputs[0][0]*outputs[1][0]
    total = np.sum(np.outer(*outputs))
    np.testing.assert_allclose(survival,np.exp(-sum(occupancy)),atol=2e-12)
    assert abs(total-1)<1e-12 and survival<.99
    return {"mean_high_quanta_per_polarization":occupancy.tolist(),
            "quadratic_noise_exponent":float(influence_exponent),
            "exclusive_vacuum_probability":float(survival),
            "inclusive_nonvacuum_probability":float(total-survival),
            "inclusive_total_probability":float(total)}


def boundary_gram(high):
    theta,residue = high
    fixtures = json.loads((DATA/"toe_20261130_length_frame_transfer_threshold_targets.json").
                          read_text(encoding="utf8"))["gravity"]["fixtures"]
    outputs = []
    for fixture in fixtures:
        length_gram = np.asarray(fixture["all_gram"])
        n = np.arange(12)
        histories = []
        for i in range(length_gram.shape[0]):
            # Supplied probes labeled by the existing boundary histories.
            scale = i/6
            pulses = np.column_stack((.36*scale*np.cos(theta*n),
                                      .21*scale**2*np.sin(theta*n+.1*i)))
            histories.append(coherent_history(theta,residue,pulses))
        overlap = np.array([[np.exp(-.5*(np.vdot(a,a)+np.vdot(b,b))+np.vdot(a,b)+1j*(q-p))
                             for b,q in histories] for a,p in histories])
        combined = length_gram*overlap
        eigs = np.linalg.eigvalsh(combined)
        assert min(eigs)>-1e-11 and np.max(abs(np.diag(combined)-1))<1e-11
        outputs.append({"spatial_length_perturbation":fixture["delta"],
                        "minimum_joint_gram_eigenvalue":float(min(eigs)),
                        "largest_high_mode_overlap_suppression":float(1-np.min(abs(overlap)))})
    return outputs


if __name__ == "__main__":
    simple = list(simplex_sources())
    low = pole_data((.27,.18,-.1),simple)
    high = pole_data((1.3,0.,0.),simple)
    assert high[0]>low[0]
    print(json.dumps({"status":"PASS","low_frequency":low[0],"high_frequency":high[0],
                      "low_pole_residues":low[1].tolist(),"high_pole_residues":high[1].tolist(),
                      "euclidean_projection":euclidean_projection(low,high),
                      "inverse_euclidean_memory":inverse_memory(low,high),
                      "driven_quantum_optical_balance":driven_unitarity(high),
                      "joint_length_and_oscillator_gram":boundary_gram(high)},indent=2))
