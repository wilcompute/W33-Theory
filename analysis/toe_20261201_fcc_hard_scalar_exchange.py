"""Tree four-scalar exchange and external-leg soft graviton emission on the FCC cone."""
from functools import lru_cache
import json

import numpy as np
from scipy.linalg import null_space, qr
from scipy.optimize import brentq

from toe_20261130_fcc_lorentzian_regge import metric
from toe_20261130_fcc_shared_graviton_cone import numerics
from toe_20261130_fcc_soft_charge_obstruction import FIRST, SECOND, momentum_checks
from toe_20261201_fcc_smooth_exact_cone import B, EDGE_ARRAY, G, LOW, U, hodge_at, scalar_and_multiplier, ward_vertex


ETA = np.asarray(metric(U),dtype=float)
ETA_INV = np.linalg.inv(ETA)
GRAVITY = numerics(hodge_at)


def energy(spatial):
    assert np.max(np.abs(B@spatial)) < LOW
    return np.sqrt(U*(spatial@ETA_INV[1:,1:]@spatial))


def massless(spatial):
    return np.r_[energy(spatial),spatial]


def collision(scale,deformation,soft=None):
    a,b = scale*np.array(FIRST),scale*np.array(SECOND)
    center = np.roll(a,1)+scale*deformation*np.array([.8,-.6,-.2])
    injected = np.zeros(4) if soft is None else soft
    total = a+b+injected[1:]
    frequency = energy(a)+energy(b)+injected[0]
    pivot = np.eye(3)[0]
    correction = brentq(lambda h: energy(center+h*pivot)+energy(total-center-h*pivot)-frequency,
                        -.16*scale,.16*scale,xtol=1e-15)
    c = center+correction*pivot
    result = [massless(a),massless(b),-massless(c),-massless(total-c)]
    assert np.linalg.norm(sum(result)+injected)<3e-14
    return result


@lru_cache(maxsize=256)
def cached_vertex(first_momentum,second_momentum):
    a,b = np.array(first_momentum),np.array(second_momentum)
    total = a+b

    def evaluate(first,second):
        if abs(np.expm1(1j*total[0]))>1e-8:
            return ward_vertex(first,second)[0]
        # The smooth lift is a finite Laurent polynomial in total time phase.
        # Reconstruct the removable time-zero value from generic phases.
        count = 15
        angles = .137+np.arange(count)*2*np.pi/count
        values = []
        for angle in angles:
            moved = second.copy()
            moved[0] = angle-first[0]
            values.append(ward_vertex(first,moved)[0])
        spectrum = np.fft.fft(values,axis=0)/count
        powers = np.fft.fftfreq(count,d=1/count)
        assert np.max(np.abs(spectrum[np.abs(powers)>4]))<1e-10
        return np.exp(1j*(total[0]-.137)*powers)@spectrum

    left = evaluate(a,b)
    right = evaluate(b,a)
    return -np.exp(1j*EDGE_ARRAY@(a+b))*(left+right)/8


def vertex(a,b):
    return cached_vertex(tuple(a),tuple(b))


def fixed_pivots(momentum):
    return {j:qr(GRAVITY(momentum[0]+momentum[j],3)[1].T,pivoting=True)[2][:4] for j in (1,2,3)}


def hard_exchange(momentum, gauge_name="orthogonal", require_conserved=True, pivots=None, source=vertex):
    total = 0j
    ward_max = 0.
    for j in (1,2,3):
        i,k = [r for r in (1,2,3) if r != j]
        p = momentum[0]+momentum[j]
        h,g = GRAVITY(p,3)
        incoming,outgoing = source(momentum[0],momentum[j]),source(momentum[i],momentum[k])
        residual = max(np.linalg.norm(g.conj().T@incoming),np.linalg.norm(g.T@outgoing))
        ward_max = max(ward_max,float(residual))
        if gauge_name == "orthogonal":
            basis = null_space(g.conj().T)
        else:
            dropped = pivots[j] if pivots is not None else qr(g.T,pivoting=True)[2][:4]
            survivors = [edge for edge in range(15) if edge not in dropped]
            basis = np.eye(15)[:,survivors]
        reduced = basis.conj().T@h@basis
        assert np.min(np.linalg.svd(reduced,compute_uv=False))>1e-6
        total += (outgoing@basis)@np.linalg.solve(reduced,basis.conj().T@incoming)
    if require_conserved:
        assert ward_max < 1e-9
    return total,ward_max


def continuum_exchange(momentum):
    s,t,u = [-((momentum[0]+momentum[j])@ETA_INV@(momentum[0]+momentum[j])) for j in (1,2,3)]
    assert s>0 and max(t,u)<0 and abs(s+t+u)<1e-12
    return s*u/t+s*t/u+t*u/s


def hard_controls():
    rows = []
    for scale in [.18,.09,.045,.0225]:
        momenta = collision(scale,.016)
        first,ward = hard_exchange(momenta)
        second,_ = hard_exchange(momenta,"edge_pivot")
        reflected,_ = hard_exchange([-p for p in momenta])
        assert abs(first-second)<1e-9 and abs(first.conjugate()-reflected)<1e-9
        rows.append({"scale":scale,"actual_exchange_real_imag":[float(first.real),float(first.imag)],
                     "ratio_to_continuum":float(first.real/continuum_exchange(momenta)),
                     "gauge_slice_residual":float(abs(first-second)),"edge_source_ward_residual":ward,
                     "reality_residual":float(abs(first.conjugate()-reflected))})
    assert abs(rows[-1]["ratio_to_continuum"]+.25)<.002
    return rows


def exact_cyclic_hard_control():
    scale = 2*np.arctan(.1)
    a,b = scale*np.array(FIRST),scale*np.array(SECOND)
    m = [massless(a),massless(b),-massless(np.roll(a,1)),-massless(np.roll(b,1))]
    result,ward = hard_exchange(m)
    sliced,_ = hard_exchange(m,"edge_pivot")
    assert abs(result-sliced)<2e-8 and abs(result)>.01
    near,_ = hard_exchange(collision(scale,.002))
    assert abs(near-result)<.005
    return {"four_point_exchange_real_imag":[float(result.real),float(result.imag)],
            "gauge_slice_residual":float(abs(result-sliced)),"source_ward_residual":ward,
            "nearby_elastic_exchange_difference":float(abs(near-result))}


def leading_external_soft():
    hard_scale = .16
    deformation = .023
    baseline = collision(hard_scale,deformation)
    hard,_ = hard_exchange(baseline)
    pivots = fixed_pivots(baseline)
    rows = []
    for scale in [.004,.002,.001,.0005,.00025]:
        soft = massless(scale*np.array([.29,-.37,.46]))
        momenta = collision(hard_scale,deformation,soft)
        soft_kernel,soft_gauge = GRAVITY(soft,3)
        complement = null_space(soft_gauge.conj().T)
        values,modes = np.linalg.eigh(complement.conj().T@soft_kernel@complement)
        screen = complement@modes[:,np.argsort(np.abs(values))[:2]]
        partial_amplitudes = [np.zeros(15,dtype=complex) for _ in range(2)]
        maximum_cubic_error = 0.
        for i,p in enumerate(momenta):
            shifted = p+soft
            k,_,_,a,_ = scalar_and_multiplier(shifted)
            _,grad,_,ap,_ = scalar_and_multiplier(p)
            assert abs(k)>1e-6
            emitter = vertex(p,-shifted)/k
            expected = -1j*(a+ap)*(ETA@grad)/4
            cubic_error = np.linalg.norm(soft_gauge.T@emitter-expected)
            maximum_cubic_error = max(maximum_cubic_error,float(cubic_error))
            shifted_momenta = momenta.copy()
            shifted_momenta[i] = shifted
            for j,name in enumerate(("orthogonal","edge_pivot")):
                shifted_hard,_ = hard_exchange(shifted_momenta,name,require_conserved=False,pivots=pivots)
                partial_amplitudes[j] += emitter*shifted_hard
        # The sources are coefficients of h(+soft); contract bilinearly.
        residue = np.linalg.norm(screen.T@partial_amplitudes[0])*scale/abs(hard)
        contractions = [np.linalg.norm(soft_gauge.T@v)/abs(hard) for v in partial_amplitudes]
        assert maximum_cubic_error<3e-8
        rows.append({"soft_scale":scale,"ward_norm_over_hard_for_orthogonal_gauge":float(contractions[0]),
                     "ward_norm_over_hard_for_pivot_gauge":float(contractions[1]),
                     "scaled_physical_external_pole_norm_over_hard":float(residue),
                     "maximum_exact_vertex_leg_contraction_error":maximum_cubic_error})
    for key in ["ward_norm_over_hard_for_orthogonal_gauge","ward_norm_over_hard_for_pivot_gauge"]:
        assert all(1.4 < a[key]/b[key] < 2.7 for a,b in zip(rows,rows[1:]))
    assert abs(rows[-1]["scaled_physical_external_pole_norm_over_hard"]/
               rows[-2]["scaled_physical_external_pole_norm_over_hard"]-1)<.05
    return rows


def regular_completion_probe():
    """The antisymmetric spatial first soft derivative equals a hard rotation derivative."""
    momenta = collision(.16,.023)
    frame = np.linalg.cholesky(G).T
    inverse = np.linalg.inv(frame)

    def turn(p,axis,angle):
        indices = [(1,2),(2,0),(0,1)][axis]
        rotation = np.eye(3)
        i,j = indices
        rotation[i,i] = rotation[j,j] = np.cos(angle)
        rotation[i,j],rotation[j,i] = -np.sin(angle),np.sin(angle)
        return np.r_[p[0],frame.T@rotation@inverse.T@p[1:]]

    data = []
    for axis in range(3):
        derivatives = []
        for h in [2e-3,1e-3]:
            left,_ = hard_exchange([turn(p,axis,-h) for p in momenta])
            right,_ = hard_exchange([turn(p,axis,h) for p in momenta])
            derivatives.append((right-left)/(2*h))
        assert abs(derivatives[0]-derivatives[1])<1e-4
        data.append({"cartesian_rotation_axis":axis,
                     "derivative_real_imag":[float(derivatives[-1].real),float(derivatives[-1].imag)]})
    assert max(np.linalg.norm(a["derivative_real_imag"]) for a in data)>1e-4

    def contracted(cartesian):
        soft = np.r_[0.,frame.T@cartesian]
        hard = collision(.16,.023,soft)
        total = np.zeros(3,dtype=complex)
        for i,p in enumerate(hard):
            shifted = p+soft
            _,_,_,a,_ = scalar_and_multiplier(shifted)
            _,_,_,ap,_ = scalar_and_multiplier(p)
            varied = hard.copy()
            varied[i] = shifted
            amplitude,_ = hard_exchange(varied,require_conserved=False)
            total += (a+ap)/(2*ap)*(inverse.T@p[1:])*amplitude
        return total

    h = 4e-4
    d2 = (contracted(h*np.eye(3)[2])-contracted(-h*np.eye(3)[2]))/(2*h)
    d0 = (contracted(h*np.eye(3)[0])-contracted(-h*np.eye(3)[0]))/(2*h)
    antisymmetric = d0[2]-d2[0]
    predicted = complex(*data[1]["derivative_real_imag"])
    assert abs(antisymmetric-predicted)<2e-4
    return {"rotations":data,"antisymmetric_spatial_20":[float(antisymmetric.real),float(antisymmetric.imag)],
            "difference_from_rotation_derivative":float(abs(antisymmetric-predicted))}


def collinear_cubic_screen():
    rows = []
    for scale in [1.,.5,.25]:
        p,q = [massless(scale*x*np.array([1.,.37,-.29])) for x in (.21,.33)]
        s = p+q
        assert abs(scalar_and_multiplier(s)[0])<1e-12
        h,g = GRAVITY(s,3)
        basis = null_space(g.conj().T)
        values,modes = np.linalg.eigh(basis.conj().T@h@basis)
        screen = basis@modes[:,np.argsort(abs(values))[:2]]
        j = vertex(p,q)
        coupling = np.linalg.norm(screen.conj().T@j)
        ward = np.linalg.norm(g.conj().T@j)
        assert ward<1e-11 and coupling>1e-7
        rows.append({"scale":scale,"collinear_tensor_source_norm":float(coupling),"ward_residual":float(ward)})
    assert all(15 < a["collinear_tensor_source_norm"]/b["collinear_tensor_source_norm"] < 17
               for a,b in zip(rows,rows[1:]))
    return rows


if __name__ == "__main__":
    print(json.dumps({"status":"PASS","cyclic_continuum_control":momentum_checks(),
                      "cyclic_lattice_exchange":exact_cyclic_hard_control(),
                      "four_scalar_hard_controls":hard_controls(),"external_soft_controls":leading_external_soft(),
                      "hard_rotation_derivative_controls":regular_completion_probe(),
                      "collinear_tensor_source_controls":collinear_cubic_screen()},
                     indent=2))
