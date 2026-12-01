"""Full-band FCC tensor trace and exact high-threshold memory asymptotics."""
import json
from math import e, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.special import expit, gamma, roots_genlaguerre
import sympy as sp

from toe_20261201_fcc_smooth_exact_cone import B, U, bond_energy
from toe_20261201_fcc_positive_memory_transfer import pole_data, simplex_sources


EDGE = .84
WIDTH = .12
SLOPE = sqrt(U/2)
THRESHOLD = EDGE*SLOPE
BETA = WIDTH*SLOPE
LOCAL_ENERGY = .0055
MULTIPLICITY = 12
GEOMETRIC = MULTIPLICITY*pi*sqrt(2)/(2*pi)**3


def low_cutoff_loss(x):
    t = (np.asarray(x)-EDGE)/WIDTH
    interior = (t>0)&(t<1)
    clipped = np.clip(t,1e-15,1-1e-15)
    removed = expit(1/(1-clipped)-1/clipped)
    return np.where(t<=0,0.,np.where(interior,removed,1.))


def threshold_geometry():
    g = sp.eye(3)+sp.ones(3)
    primitive = [sp.Matrix(v) for v in B]
    face_positions = []
    for b in primitive:
        m = g*b/2
        assert b.dot(g*b)==2 and m.dot(g.inv()*m)==sp.Rational(1,2)
        assert all(v==b or abs(v.dot(m))<=sp.Rational(1,2) for v in primitive)
        screen = sp.Matrix.hstack(*b.T.nullspace())
        # The screen uses an unnormalized basis; divide out its Euclidean area.
        restriction = (screen.T*g.inv()*screen).det()/(screen.T*screen).det()
        assert b.dot(b)*restriction==sp.Rational(1,2)
        face_positions.append([str(v) for v in m])
    high = THRESHOLD+LOCAL_ENERGY
    # On a near-threshold face, after isolating its normal coordinate, all
    # other bond distances stay within the unit-weight cutoff.
    assert high/SLOPE < EDGE+WIDTH
    assert high/(2*SLOPE)+sqrt(2*(high*high/U-EDGE*EDGE/2))<EDGE
    return face_positions


def simplex_source_edge():
    simplices = list(simplex_sources())
    metric = np.eye(3)+np.ones((3, 3))
    directions = np.concatenate((B, -B))@metric/2
    rows = []
    for direction in directions:
        phase, residues = pole_data(EDGE*direction, simplices)
        np.testing.assert_allclose(phase, THRESHOLD, atol=1e-13, rtol=0.)
        rows.append({"spatial_momentum":(EDGE*direction).tolist(),
                     "positive_residue_eigenvalues":residues.tolist()})
    total = sum(sum(row["positive_residue_eigenvalues"]) for row in rows)
    return {"face_residues":rows, "prefactor_over_canonical_trace":
            total/(MULTIPLICITY*U/np.sin(THRESHOLD))}


def full_band_measure(side):
    axis = 2*pi*np.arange(side)/side
    multipliers, masses = [], []
    for slab in np.array_split(axis, (side+7)//8):
        p = np.stack(np.meshgrid(slab, axis, axis, indexing="ij"), axis=-1)
        x = (p@B.T+pi)%(2*pi)-pi
        q = np.sum(bond_energy(x)[0], axis=-1)/4
        theta = np.sqrt(U*q)
        removed = low_cutoff_loss(abs(x))
        with np.errstate(divide="ignore"):
            weight = -np.expm1(2*np.sum(np.log1p(-removed), axis=-1))
        keep = weight>0
        supported = theta[keep]
        assert supported.min()>=THRESHOLD-1e-11
        multipliers.append(np.exp(THRESHOLD-supported))
        # Two canonically normalized positive-residue polarizations.
        masses.append(U*weight[keep]/(side**3*np.sin(supported)))
    return np.concatenate(multipliers), np.concatenate(masses)


def moments(nodes, masses, times):
    return np.array([np.sum(masses*nodes**time) for time in times])


def positive_chain(nodes, masses, times, orders):
    """Compress the positive transfer measure, also fixing the upper endpoint."""
    total = masses.sum()
    current = np.sqrt(masses/total)
    previous = np.zeros_like(current)
    diagonal, off_diagonal = [], []
    for _ in range(max(orders)):
        applied = nodes*current
        alpha = np.dot(current, applied)
        beta = off_diagonal[-1] if off_diagonal else 0.
        residual = applied-alpha*current-beta*previous
        length = np.linalg.norm(residual)
        assert length>0
        diagonal.append(alpha)
        off_diagonal.append(length)
        previous, current = current, residual/length

    exact = moments(nodes, masses, times)
    rows = []
    for order in orders:
        off = off_diagonal[:order-1]
        matrix = np.diag(diagonal[:order])+np.diag(off, 1)+np.diag(off, -1)
        radau = matrix.copy()
        boundary = np.eye(order-1)[-1]
        correction = boundary@np.linalg.solve(np.eye(order-1)-matrix[:-1, :-1], boundary)
        radau[-1, -1] = 1-off[-1]**2*correction
        gauss_nodes, gauss_modes = np.linalg.eigh(matrix)
        radau_nodes, radau_modes = np.linalg.eigh(radau)
        assert 0<gauss_nodes[0]<gauss_nodes[-1]<1
        assert 0<radau_nodes[0] and abs(radau_nodes[-1]-1)<1e-12
        lower = moments(gauss_nodes, total*gauss_modes[0]**2, times)
        upper = moments(radau_nodes, total*radau_modes[0]**2, times)
        assert np.all(lower<=exact*(1+1e-9)) and np.all(upper>=exact*(1-1e-9))
        replay_times = range(2*order)
        np.testing.assert_allclose(moments(gauss_nodes, total*gauss_modes[0]**2, replay_times),
                                   moments(nodes, masses, replay_times), rtol=1e-12, atol=0.)
        np.testing.assert_allclose(moments(radau_nodes, total*radau_modes[0]**2, range(2*order-1)),
                                   moments(nodes, masses, range(2*order-1)), rtol=1e-12, atol=0.)
        rows.append({"order":order, "gauss_gap_over_threshold":-float(np.log(gauss_nodes[-1])),
                     "gauss_over_grid":(lower/exact).tolist(), "radau_over_grid":(upper/exact).tolist(),
                     "radau_threshold_mass":float(total*radau_modes[0, -1]**2)})
    return rows


def scaled_density(delta, sharp=False, tangent_zero=False):
    theta = THRESHOLD+delta
    h = delta/SLOPE
    def scaled(t):
        x = THRESHOLD+t*delta
        angular_weight = (theta-x)*(theta+x)/U if tangent_zero else 1.
        if sharp:
            return angular_weight
        if t==0:
            return 0.
        growth = (WIDTH/h)*(1-1/t)+1/(1-h*t/WIDTH)
        odds = np.exp(-WIDTH/(h*t)+1/(1-h*t/WIDTH))
        return angular_weight*np.exp(growth)*(2+odds)/(1+odds)**2

    integral = h*quad(scaled,0,1,epsabs=1e-20)[0]
    return GEOMETRIC*2*theta/np.sin(theta)*integral


def asymptotic_certificate():
    # scaled_density excludes exp(-BETA/delta) in the smooth case.
    smooth_density_coefficient = GEOMETRIC*2*THRESHOLD/np.sin(THRESHOLD)*2*e/(WIDTH*SLOPE**2)
    sharp_density_coefficient = GEOMETRIC*2*THRESHOLD/np.sin(THRESHOLD)/SLOPE
    rows = []
    tangent_coefficient = smooth_density_coefficient*2*THRESHOLD/(U*BETA)
    for delta in [.004,.002,.001,.0005,.00025,.000125,.0000625,.00003125]:
        smooth = scaled_density(delta)/(smooth_density_coefficient*delta**2)
        sharp = scaled_density(delta,sharp=True)/(sharp_density_coefficient*delta)
        tangent = scaled_density(delta,tangent_zero=True)/(tangent_coefficient*delta**4)
        rows.append({"threshold_detuning":delta,"smooth_density_over_leading":smooth,
                     "sharp_density_over_leading":sharp,"tangent_zero_density_over_leading":tangent})
    assert abs(rows[-1]["smooth_density_over_leading"]-1)<.015
    assert abs(rows[-1]["tangent_zero_density_over_leading"]-1)<.025
    coefficient = smooth_density_coefficient*sqrt(pi)*BETA**1.25
    time_rows = []
    for time in [8000,24000,72000,216000]:
        saddle = sqrt(BETA/time)

        def scaled(t):
            if t==0:
                return 0.
            delta = saddle*t
            return scaled_density(delta)*np.exp(-sqrt(BETA*time)*(t+1/t-2))

        integrated = saddle*quad(scaled,0,LOCAL_ENERGY/saddle,epsabs=1e-17,epsrel=2e-9)[0]
        time_rows.append({"time":time,"smooth_memory_over_leading":integrated*time**1.75/coefficient})
    assert abs(time_rows[-1]["smooth_memory_over_leading"]-1)<.08
    derivatives = []
    for order in [12,24,48,96]:
        # Divide the inverse moments by D beta^(2-n) Gamma(n-2),
        # then integrate in x=beta/delta against a unit gamma density.
        x, weights = roots_genlaguerre(64, order-3)
        ratio = sum(w/gamma(order-2)*scaled_density(BETA/y)/
                    (smooth_density_coefficient*(BETA/y)**2)
                    for y,w in zip(x, weights) if BETA/y<=LOCAL_ENERGY)
        derivatives.append({"order":order, "local_inverse_moment_over_leading":ratio})
    assert abs(derivatives[-1]["local_inverse_moment_over_leading"]-1)<.02
    return {"edge_density_controls":rows,"smooth_laplace_controls":time_rows,
            "threshold_resolvent_controls":derivatives,
            "smooth_memory_prefactor":coefficient,"sharp_memory_prefactor":sharp_density_coefficient}


if __name__ == "__main__":
    times = [12,48,96]
    geometry = threshold_geometry()
    grids = []
    for side in [64,96,128]:
        nodes, masses = full_band_measure(side)
        grids.append({"grid_side":side, "resolved_high_samples":len(nodes),
                      "rescaled_euclidean_values":moments(nodes, masses, times).tolist()})
    for a,b in zip(grids[-1]["rescaled_euclidean_values"],grids[-2]["rescaled_euclidean_values"]):
        assert abs(a-b)/a<.02
    chain_times = [12,48,96,192,384]
    print(json.dumps({"status":"PASS","canonical_tensor_trace_polarizations":2,
                      "high_threshold_phase":THRESHOLD,"smooth_boundary_beta":BETA,
                      "positive_face_positions_in_units_of_edge":geometry,
                      "grid_times":times,"full_brillouin_grid_controls":grids,
                      "chain_times":chain_times,"positive_chain_controls":positive_chain(
                          nodes, masses, chain_times, [2,4,8,16]),
                      "simplex_source_threshold":simplex_source_edge(),
                      "threshold_asymptotic":asymptotic_certificate()},indent=2))
