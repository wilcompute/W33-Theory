"""Local, edge-gauge-invariant spin 2 with the FCC scalar and photon dispersion."""
from functools import lru_cache
from itertools import combinations, product
import json

import numpy as np
from scipy.linalg import null_space
import sympy as sp

from toe_20261130_fcc_conserved_exchange import BASIS, PAIRS, matter_source, simplex_sources
from toe_20261130_fcc_lorentzian_regge import STEPS, STEP_INDEX, metric, metric_compatibility_row
from toe_20261130_fcc_maxwell_cone import hodge_symbol
from toe_20261130_fcc_scalar_cone import TIME_SQUARED, transfer_symbol


SINGLETONS = [next(i for i,a in enumerate(STEPS) if a == tuple(int(j == k) for j in range(4)))
              for k in range(4)]
METRIC_INDICES = SINGLETONS + [STEP_INDEX[tuple(int(k in pair) for k in range(4))]
                              for pair in PAIRS[4:]]
SHAPES = [i for i in range(15) if i not in METRIC_INDICES]
BODY = STEP_INDEX[0,1,1,1]
TENSORS = np.array([np.asarray(h,dtype=float) for h in BASIS])
STEP_ARRAY = np.array(STEPS)


@lru_cache(maxsize=1)
def edge_map_exact():
    z = sp.symbols("z0:4")
    b = [c-1 for c in z]
    e = sp.eye(15)
    h = [e[i,:] for i in SINGLETONS]
    h += [(e[METRIC_INDICES[k],:]-z[j]*h[i]-z[i]*h[j])/2
          for k,(i,j) in enumerate(PAIRS[4:],4)]
    pair_rows = {pair:h[k] for k,pair in enumerate(PAIRS[4:],4)}

    def symmetric(i,j):
        return h[i] if i == j else pair_rows[tuple(sorted((i,j)))]

    shape = []
    for at in SHAPES:
        if at == BODY:
            shape.append(metric_compatibility_row(z[1:]))
            continue
        included = [i for i,bit in enumerate(STEPS[at]) if bit]
        reconstructed = sum((h[i] for i in included),sp.zeros(1,15))
        reconstructed += 2*sum((symmetric(i,j) for i,j in combinations(included,2)),sp.zeros(1,15))
        for degree in range(2,len(included)+1):
            for subset in combinations(included,degree):
                for k in included:
                    if k in subset:
                        reconstructed += sp.prod(b[a] for a in subset if a != k)*h[k]
                    else:
                        i,j,*remaining = subset
                        reconstructed += sp.prod(b[a] for a in remaining)*(
                            b[i]*symmetric(j,k)+b[j]*symmetric(i,k)-b[k]*symmetric(i,j))
        shape.append((e[at,:]-reconstructed).applyfunc(sp.expand))
    mapping = sp.Matrix.vstack(*h,*shape)
    assert all(sp.Poly(value,z[0]).degree() <= 1 for value in mapping)
    gauge = sp.Matrix([[2*(sp.prod(c**v for c,v in zip(z,a))-1)*a[i] for i in range(4)] for a in STEPS])
    expected = sp.zeros(15,4)
    for row,(i,j) in enumerate(PAIRS):
        expected[row,j] += b[i]
        expected[row,i] += b[j]
    assert (mapping*gauge-expected).applyfunc(sp.expand) == sp.zeros(15,4)
    # Order the input columns to match the metric and shape rows.
    triangular = mapping[:,METRIC_INDICES+SHAPES]
    assert triangular.is_lower and sp.prod(triangular.diagonal()) == sp.Rational(1,64)
    return z,mapping


def numerics(hodge_at=hodge_symbol):
    z,transform = edge_map_exact()
    to_metric = sp.lambdify(z,transform,"numpy")
    eta0 = np.asarray(metric(sp.Rational(TIME_SQUARED)),dtype=float)

    def assemble(p,order):
        phase = np.exp(1j*p)
        map_edges = to_metric(*phase)
        hodge = hodge_at(p[1:],order)
        center = np.exp(-.5j*p[1:])
        spatial = (center[:,None]*hodge*center.conj()[None,:]).real
        inverse = np.zeros((4,4))
        inverse[0,0],inverse[1:,1:] = -1/float(TIME_SQUARED),spatial
        k = 2*np.sin(p/2)
        raised = inverse@k
        k_squared = k@raised
        traces = np.einsum("ij,aij->a",inverse,TENSORS)
        products = np.einsum("ij,ajk,kl,bli->ab",inverse,TENSORS,inverse,TENSORS)
        vectors = TENSORS@raised
        longitudinal = vectors@inverse@vectors.T
        double = vectors@raised
        quadratic = (-k_squared*(products-np.outer(traces,traces))
                     +2*longitudinal-np.outer(traces,double)-np.outer(double,traces))
        rephase = np.exp(-.5j*np.array([p[i]+p[j] for i,j in PAIRS]))
        metric_map = rephase[:,None]*map_edges[:10]
        shapes = map_edges[10:]
        full = metric_map.conj().T@quadratic@metric_map+shapes.conj().T@shapes
        gauge = 2*(np.exp(1j*STEP_ARRAY@p)-1)[:,None]*(STEP_ARRAY@eta0)
        return full,gauge

    return assemble


def canonical_rank_certificate():
    omega,q = sp.symbols("omega q", nonzero=True,real=True)
    hp, hx, vx, vy, tr, zz = sp.symbols("hp hx vx vy tr zz")
    h = sp.Matrix([[0,0,0,0],
                   [0,(tr+hp)/2,hx,vx],
                   [0,hx,(tr-hp)/2,vy],
                   [0,vx,vy,zz]])
    eta = sp.diag(-1,1,1,1)
    raised = sp.Matrix([-omega,0,0,q])
    k2 = q*q-omega*omega
    trace = sp.trace(eta*h)
    polarization = h*raised
    polynomial = (-k2*(sp.trace(eta*h*eta*h)-trace**2)+2*polarization.dot(eta*polarization)
                  -2*trace*raised.dot(polarization))
    matrix = sp.hessian(polynomial,(hp,hx,vx,vy,tr,zz))/2
    assert matrix[:4,:4] == sp.diag(-k2/2,-2*k2,2*omega**2,2*omega**2)
    assert matrix[:4,4:].is_zero_matrix
    assert sp.factor(matrix[4:,4:].det()) == -omega**4
    assert matrix.subs(omega,q).rank() == 4
    static_components = sp.symbols("s0:6")
    a,b,c,d,e,f = static_components
    static = sp.Matrix([[a,d,e],[d,b,f],[e,f,c]])
    eta3 = sp.diag(-1,1,1)
    static_action = -q*q*(sp.trace(eta3*static*eta3*static)-sp.trace(eta3*static)**2)
    static_matrix = sp.hessian(static_action,static_components)/2
    assert sp.factor(static_matrix.det()) == -16*q**12
    return {"tensor_entries":["-p^2/2","-2p^2"],
            "vector_block":["2omega^2","2omega^2"],"scalar_block_determinant":"-omega^4",
            "reduced_nonzero_null_frequency_rank":4,"static_spatial_gauge_determinant":"-16q^12"}


def temporal_support(assemble):
    rows = []
    phases = np.arange(9)*2*np.pi/9
    for spatial in [(.17,.8,-1.21),(0,np.pi,np.pi),(0,0,0)]:
        symbols = np.array([assemble(np.r_[theta,spatial],3)[0] for theta in phases])
        coefficients = np.fft.fft(symbols,axis=0)/len(phases)
        higher = np.max(np.abs(coefficients[2:-1]))
        assert higher < 3e-11
        rows.append({"spatial_character":spatial,"max_temporal_coefficient_outside_nearest_steps":float(higher)})
    return rows


def invert_tensor_checks(assemble):
    rows = []
    scale_u = float(TIME_SQUARED)
    for order in [1,3]:
        max_gauge,min_weight,max_match,max_periodic = 0.,np.inf,0.,0.
        spatial_controls = [(0,np.pi,np.pi),(np.pi,0,0),(.51,-.72,.31)]
        spatial_controls += [2*np.pi*np.array(n)/5 for n in list(product(range(5),repeat=3))[1:]]
        for spatial in spatial_controls:
            theta = 2*np.arcsin(np.sqrt(transfer_symbol(spatial,order))/2)
            p = np.r_[theta,spatial]
            h,gauge = assemble(p,order)
            assert np.linalg.matrix_rank(gauge,tol=1e-10) == 4
            max_gauge = max(max_gauge,np.max(np.abs(h@gauge)))
            quotient = null_space(gauge.conj().T)
            reduced = quotient.conj().T@h@quotient
            values,vectors = np.linalg.eigh(reduced)
            nearby = np.argsort(np.abs(values))
            assert abs(values[nearby[1]])<1e-10 and abs(values[nearby[2]])>1e-4
            modes = quotient@vectors[:,nearby[:2]]
            dt = np.array([2e-6,0,0,0])
            slopes = np.linalg.eigvalsh(modes.conj().T@(assemble(p+dt,order)[0]-assemble(p-dt,order)[0])
                                        @modes/(2*dt[0]))
            normalized = slopes*scale_u/(2*np.sin(theta))
            assert min(normalized)>0
            min_weight = min(min_weight,min(normalized))
            residue = 4*np.sin(theta/2)**2-transfer_symbol(spatial,order)
            max_match = max(max_match,abs(residue))
            for shift in 2*np.pi*np.eye(4):
                max_periodic = max(max_periodic,np.max(np.abs(assemble(p+shift,order)[0]-h)))
            off_shell = assemble(p+np.array([.09,0,0,0]),order)[0]
            assert np.linalg.matrix_rank(off_shell,tol=1e-8) == 11
        assert max_gauge<2e-10 and max_match<1e-12 and max_periodic<2e-10
        rows.append({"order":order,"tested_nonzero_spatial_controls":len(spatial_controls),
                     "max_edge_ward_residual":float(max_gauge),
                     "max_scalar_shell_residual":float(max_match),
                     "minimum_normalized_pole_slope":float(min_weight),
                     "max_primitive_periodicity_residual":float(max_periodic)})
    return rows


def source_residues(assemble):
    spatial_metric = np.asarray(metric(sp.Rational(TIME_SQUARED))[1:,1:],dtype=float)
    frame = np.zeros((4,4))
    frame[0,0] = np.sqrt(float(TIME_SQUARED))
    frame[1:,1:] = np.linalg.cholesky(spatial_metric).T
    inv = np.linalg.inv(frame)
    simplices = list(simplex_sources())
    results = []
    for spatial in [(0,.3,-.2),(.9,-.73,.6),(np.pi,0,np.pi)]:
        theta = 2*np.arcsin(np.sqrt(transfer_symbol(spatial,3))/2)
        p = np.r_[theta,spatial]
        cartesian = inv.T@p
        a,b = null_space(cartesian[None,1:]).T
        sources = []
        for s in [np.outer(a,a)-np.outer(b,b),np.outer(a,b)+np.outer(b,a)]:
            stress = np.zeros((4,4))
            stress[1:,1:] = s/np.sqrt(2)
            sources.append(matter_source(p,inv@stress@inv.T,simplices))
        j = np.column_stack(sources)
        kernel,gauge = assemble(p,3)
        ward = np.linalg.norm(gauge.conj().T@j)
        complement = null_space(gauge.conj().T)
        vals,vecs = np.linalg.eigh(complement.conj().T@kernel@complement)
        modes = complement@vecs[:,np.argsort(np.abs(vals))[:2]]
        dt = np.array([2e-6,0,0,0])
        slope = modes.conj().T@(assemble(p+dt,3)[0]-assemble(p-dt,3)[0])@modes/(2*dt[0])
        source_modes = modes.conj().T@j
        weight = source_modes.conj().T @ np.linalg.solve(slope,source_modes)
        spectrum = np.linalg.eigvalsh(weight)
        assert ward<2e-12 and spectrum[0]>1e-5
        results.append({"spatial_character":list(spatial),"source_ward_residual":float(ward),
                        "positive_source_pole_weights":spectrum.tolist()})
    return results


if __name__ == "__main__":
    _, transform = edge_map_exact()
    assemble = numerics()
    print(json.dumps({"status":"PASS","edge_coordinates":transform.rows,
                      "gauge_invariant_shape_coordinates":len(SHAPES),
                      "body_diagonal_compatibility_reused":True,
                      "constant_edge_map_determinant_in_ordered_basis":"1/64",
                      "physical_tensor_branches":2,"canonical_rank":canonical_rank_certificate(),
                      "nearest_time_controls":temporal_support(assemble),"controls":invert_tensor_checks(assemble),
                      "external_stress_poles":source_residues(assemble)},indent=2))
