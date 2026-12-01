"""Pull back the Einstein cubic and audit the projected diffeomorphism algebra."""
from fractions import Fraction
from itertools import permutations
import json

import numpy as np
from scipy.linalg import null_space

from toe_20261130_fcc_conserved_exchange import BASIS, PAIRS
from toe_20261201_fcc_continuum_vertex_pullback import (
    EDGE_MAP, ETA, ETA_INV, GRAVITY, covariants, factor, filter_momentum, map_for_momentum,
)


def gamma_linear(p,h):
    first = np.einsum("i,jl->lij",p,h)+np.einsum("j,il->lij",p,h)-np.einsum("l,ij->lij",p,h)
    return .5j*np.einsum("rl,lij->rij",ETA_INV,first)


def gamma_product(metric,left,right):
    return (np.einsum("mn,rms,snr->",metric,left,right) -
            np.einsum("mn,rmn,srs->",metric,left,right))


def fierz_bilinear(p,h,j):
    k = ETA_INV@p
    ws = p@k
    trh,trj = np.trace(ETA_INV@h),np.trace(ETA_INV@j)
    return (-ws*(np.trace(ETA_INV@h@ETA_INV@j)-trh*trj)+2*((h@k)@ETA_INV@(j@k))
            -trh*(k@j@k)-trj*(k@h@k))


def cubic(momenta,tensors):
    first = [gamma_linear(p,h) for p,h in zip(momenta,tensors)]
    variation = [.5*np.trace(ETA_INV@h)*ETA_INV-ETA_INV@h@ETA_INV for h in tensors]
    value = 0j
    for a,b,c in permutations(range(3)):
        second = -np.einsum("rl,lij->rij",ETA_INV@tensors[a],first[b])
        value += gamma_product(variation[a],first[b],first[c])
        value += gamma_product(ETA_INV,second,first[c])+gamma_product(ETA_INV,first[c],second)
    return 2*value


def quartic(momenta,tensors):
    first = [gamma_linear(p,h) for p,h in zip(momenta,tensors)]
    lowered = [ETA_INV@h for h in tensors]
    traces = [np.trace(h) for h in lowered]
    variation = [(.5*tr*np.eye(4)-h)@ETA_INV for tr,h in zip(traces,lowered)]

    def act(a,gamma):
        return np.einsum("rl,lij->rij",lowered[a],gamma)

    value = 0j
    for a,b,c,d in permutations(range(4)):
        second_metric = ((traces[a]*traces[b]/8-np.trace(lowered[a]@lowered[b])/4)*np.eye(4)
                         -traces[a]*lowered[b]/2+lowered[a]@lowered[b])@ETA_INV
        bc = -act(b,first[c])
        abc = act(a,act(b,first[c]))
        value += gamma_product(second_metric,first[c],first[d])
        value += gamma_product(variation[a],bc,first[d])+gamma_product(variation[a],first[d],bc)
        value += gamma_product(ETA_INV,abc,first[d])+gamma_product(ETA_INV,first[d],abc)
        value += gamma_product(ETA_INV,-act(a,first[b]),-act(c,first[d]))
    return 2*value


def linear_gauge(p,xi):
    v = ETA@xi
    return 1j*(np.outer(p,v)+np.outer(v,p))


def lie_metric(soft,xi,p,h):
    v = h@xi
    return 1j*((xi@p)*h+np.outer(soft,v)+np.outer(v,soft))


def continuum_controls():
    rng = np.random.default_rng(1234)
    frame = np.linalg.cholesky(abs(ETA)).T
    errors,quadratic,nonzero = [],[],[]
    for _ in range(6):
        p,q = rng.normal(size=(2,4))@frame/5
        k = -p-q
        h,j = [frame.T@(u+u.T)@frame for u in rng.normal(size=(2,4,4))]
        xi = np.linalg.solve(frame,rng.normal(size=4))
        gamma_p,gamma_q = gamma_linear(p,h),gamma_linear(-p,j)
        direct = 2*(gamma_product(ETA_INV,gamma_p,gamma_q)+gamma_product(ETA_INV,gamma_q,gamma_p))
        quadratic.append(abs(direct-fierz_bilinear(p,h,j)))
        first = cubic((k,p,q),(linear_gauge(k,xi),h,j))
        next_order = (fierz_bilinear(q,lie_metric(k,xi,p,h),j)
                      +fierz_bilinear(p,h,lie_metric(k,xi,q,j)))
        errors.append(abs(first+next_order))
        nonzero.append(abs(first))
    assert max(quadratic)<2e-11 and max(errors)<2e-11 and min(nonzero)>1e-4
    return {"quadratic_residual":float(max(quadratic)),"cubic_ward_residual":float(max(errors)),
            "minimum_nonzero_cubic_test":float(min(nonzero))}


def edge_to_continuum(p,edge):
    return np.einsum("a,aij->ij",edge,covariants(p))


def continuum_to_edge(p,h):
    transform = map_for_momentum(tuple(p))
    center = transform@h@transform.T/factor(p)**1.5
    components = [np.exp(.5j*(p[i]+p[j]))*center[i,j] for i,j in PAIRS]
    return np.linalg.solve(EDGE_MAP(*np.exp(1j*p)),np.r_[components,np.zeros(5)])


def parameter_on_chart(p,xi):
    transform = map_for_momentum(tuple(p))
    covector = np.exp(-.5j*p)*(ETA@xi)
    return factor(p)**1.5*(ETA_INV@np.linalg.solve(transform,covector))


def triple_filter(k,p,q):
    return filter_momentum(k)*filter_momentum(p)*filter_momentum(q)


def edge_cubic(momenta,fields):
    blend = triple_filter(*momenta)
    if not blend:
        return 0j
    h = [edge_to_continuum(p,f) for p,f in zip(momenta,fields)]
    return blend*cubic(momenta,h)


def edge_lie(k,xi,p,field):
    blend = triple_filter(k,p,-k-p)
    if not blend:
        return np.zeros(15,dtype=complex)
    h = edge_to_continuum(p,field)
    variation = lie_metric(k,parameter_on_chart(k,xi),p,h)
    return blend*continuum_to_edge(k+p,variation)


def lattice_controls():
    rng = np.random.default_rng(452)
    rows = []
    pairs = [(np.array([.05,.25,-.11,.16]),np.array([-.12,.35,.06,.12])),
             (np.array([.05,.47,.1,.12]),np.array([-.11,.43,.16,.2])),
             (np.array([-.07,1.18,-.31,.1]),np.array([.12,.27,.11,-.14]))]
    for p,q in pairs:
        k = -p-q
        a,b = rng.normal(size=(2,15))
        xi = rng.normal(size=4)
        _,gauge = GRAVITY(k,3)
        h_p,_ = GRAVITY(p,3)
        h_q,_ = GRAVITY(q,3)
        first = edge_cubic((k,p,q),(gauge@xi,a,b))
        more = b.T@h_q.conj()@edge_lie(k,xi,p,a)+a.T@h_p.conj()@edge_lie(k,xi,q,b)
        residual = abs(first+more)
        blend = triple_filter(k,p,q)
        assert residual<1e-9
        if blend:
            assert abs(first)>1e-4
        rows.append({"cutoff_weight":float(blend),"absolute_noether_residual":float(residual),
                     "absolute_linear_cubic_variation":float(abs(first))})
    assert rows[0]["cutoff_weight"]==1 and 0<rows[1]["cutoff_weight"]<1 and rows[2]["cutoff_weight"]==0
    return rows


def cutoff_jacobi():
    p,q,r = map(Fraction,[".7",".6","-.65"])

    def p4(x):
        return np.array([0.,float(x),0.,0.])

    def base(a,b):
        return b-a

    def cut(a,b):
        weight = triple_filter(p4(a),p4(b),p4(-a-b))
        assert weight in (0,1)
        return int(weight)*base(a,b)

    cycles = [(p,q,r),(q,r,p),(r,p,q)]
    usual = [base(a,b)*base(a+b,c) for a,b,c in cycles]
    filtered = [cut(a,b)*cut(a+b,c) for a,b,c in cycles]
    assert sum(usual)==0 and abs(sum(filtered))==Fraction(39,200)
    return {"three_input_phases":list(map(str,(p,q,r))),
            "ordinary_jacobi_terms":list(map(str,usual)),
            "filtered_jacobi_terms":list(map(str,filtered)),
            "filtered_jacobi_coefficient_without_common_i_squared":str(sum(filtered))}


def cutoff_quartic():
    rng = np.random.default_rng(671)
    momentum = [np.array([0,float(x),0,0]) for x in [.7,.6,-.65,-.65]]
    k,*hard = momentum
    shapes = [h+h.T for h in rng.normal(size=(3,4,4))*.2]
    xi = rng.normal(size=4)
    polynomial = quartic(momentum,[linear_gauge(k,xi)]+shapes)
    variations = []
    weights = []
    for i in range(3):
        a,b = [j for j in range(3) if j!=i]
        moved = k+hard[i]
        fields = (lie_metric(k,xi,hard[i],shapes[i]),shapes[a],shapes[b])
        variations.append(cubic((moved,hard[a],hard[b]),fields))
        weights.append(triple_filter(k,hard[i],-moved)*triple_filter(moved,hard[a],hard[b]))
    assert weights==[0,1,1] and all(filter_momentum(p)==1 for p in momentum)
    uncut = polynomial+sum(variations)
    cut = polynomial+sum(w*v for w,v in zip(weights,variations))
    assert abs(uncut)<2e-9 and abs(cut)>1e-4
    return {"quartet_input_weight":1,"pair_channel_weights":list(map(float,weights)),
            "uncut_continuum_noether_residual":float(abs(uncut)),
            "naive_filtered_quartic_noether_residual":float(abs(cut))}


def high_channel_completion():
    """Eliminate one discarded, off-shell continuum graviton channel at tree level."""
    rng = np.random.default_rng(671)
    momentum = [np.array([0,float(x),0,0]) for x in [.7,.6,-.65,-.65]]
    k,p,q,r = momentum
    a,b,c = [h+h.T for h in rng.normal(size=(3,4,4))*.2]
    xi = rng.normal(size=4)
    t = k+p
    basis = np.array([np.asarray(h,dtype=float) for h in BASIS])

    def coordinates(h):
        return np.array([h[i,j] for i,j in PAIRS])

    def tensor(values):
        return np.einsum("a,aij->ij",values,basis)

    hessian = np.array([[fierz_bilinear(t,x,y) for y in basis] for x in basis])
    gauge = np.column_stack([coordinates(linear_gauge(t,x)) for x in np.eye(4)])
    transverse = null_space(gauge.conj().T)
    assert transverse.shape==(10,6)
    source = np.array([cubic((t,q,r),(x,b,c)) for x in basis])
    high = -tensor(transverse@np.linalg.solve(transverse.conj().T@hessian@transverse,
                                               transverse.conj().T@source))
    # Here t is purely spatial and the real metric basis gives the same
    # orthogonal complement at ±t.
    assert np.linalg.norm(transverse.conj().T@(hessian@coordinates(high)+source))<1e-10
    eliminated_contact_variation = cubic((k,p,-t),(linear_gauge(k,xi),a,high))

    high_variation = coordinates(lie_metric(k,xi,p,a))
    gauge_part = high_variation-transverse@(transverse.conj().T@high_variation)
    compensating_parameter = np.linalg.lstsq(gauge,gauge_part,rcond=None)[0]
    assert np.linalg.norm(gauge@compensating_parameter-gauge_part)<1e-12
    induced_low_transformation = (
        fierz_bilinear(p,a,lie_metric(k,xi,-t,high)) -
        fierz_bilinear(q,b,lie_metric(t,compensating_parameter,r,c)) -
        fierz_bilinear(r,c,lie_metric(t,compensating_parameter,q,b)))

    naive = (quartic(momentum,[linear_gauge(k,xi),a,b,c])
             +cubic((k+q,p,r),(lie_metric(k,xi,q,b),a,c))
             +cubic((k+r,p,q),(lie_metric(k,xi,r,c),a,b)))
    completed = naive+eliminated_contact_variation+induced_low_transformation
    assert abs(naive)>.1 and abs(completed)<1e-9
    return {"discarded_channel_fourier_covector":t.tolist(),
            "discarded_channel_reduced_rank":6,
            "naive_ward_norm":float(abs(naive)),
            "after_induced_exchange_contact_only":float(abs(naive+eliminated_contact_variation)),
            "after_contact_and_induced_transformation":float(abs(completed))}


if __name__ == "__main__":
    print(json.dumps({"status":"PASS","continuum_noether_controls":continuum_controls(),
                      "fcc_edge_noether_controls":lattice_controls(),"cutoff_jacobi":cutoff_jacobi(),
                      "cutoff_quartic":cutoff_quartic(),"high_channel_completion":high_channel_completion()},indent=2))
