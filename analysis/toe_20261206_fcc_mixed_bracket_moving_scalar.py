"""Mixed metric momentum obstruction and an exact-geometry free-scalar comparator."""
import json

import numpy as np
from scipy.special import sici

from toe_20261206_fcc_lapse_shift_closure import soft_lapse


def mixed_bracket():
    fixture = soft_lapse()["fixtures"][-2]
    discrepancy = fixture["canonical_shift_charge"]-fixture["soft_lapse_bracket_charge"]
    records = []
    for size in [.08, .04, .02, .01, .005]:
        momentum = np.array([size, 0., 0.])
        curvature = np.outer(momentum, momentum)-size**2*np.eye(3)
        target = size*discrepancy
        least_vertex = curvature*target/np.sum(curvature**2)
        screened = least_vertex*size**2/(size**2+.04**2)
        np.testing.assert_allclose(np.sum(curvature*least_vertex), target, atol=1e-15)
        np.testing.assert_allclose(np.linalg.norm(least_vertex),
                                   abs(discrepancy)/(np.sqrt(2)*size))
        records.append({"soft_magnitude":size,
                        "missing_shift_coefficient":float(target),
                        "minimum_momentum_vertex_norm":float(np.linalg.norm(least_vertex)),
                        "fraction_supplied_with_screening":float(np.sum(curvature*screened)/target)})
    return {"hard_fixture":fixture, "linearized_curvature_symbol_test":records}


def mode_frame(t, x, cutoff):
    """Field, time, and space rows for periodic real continuum modes."""
    modes = np.arange(1, cutoff+1)
    phases = x[:, None]*modes
    amplitude = 1/np.sqrt(np.pi)
    trig = np.c_[np.cos(phases), np.sin(phases)]*amplitude
    grad = np.c_[-np.sin(phases)*modes, np.cos(phases)*modes]*amplitude
    frequencies = np.tile(modes, 2)
    clock = t[:, None]*frequencies
    cos_t = np.cos(clock)
    sin_t = np.sin(clock)
    zero = np.full((len(t), 1), 1/np.sqrt(2*np.pi))
    empty = np.zeros_like(zero)
    field = np.c_[zero, trig*cos_t, zero*t[:, None], trig*sin_t/frequencies]
    velocity = np.c_[empty, -trig*sin_t*frequencies, zero, trig*cos_t]
    space = np.c_[empty, grad*cos_t, empty, grad*sin_t/frequencies]
    return field, velocity, space


def embedding(u, warp, clock):
    x = u+warp*np.sin(u)
    x_prime = 1+warp*np.cos(u)
    t = clock*(np.sin(x)+.17*np.sin(2*x))
    t_x = clock*(np.cos(x)+.34*np.cos(2*x))
    return t, x, t_x*x_prime, x_prime


def sampling(cutoff, samples, warp, clock):
    u = 2*np.pi*np.arange(samples)/samples
    t, x, t_prime, x_prime = embedding(u, warp, clock)
    assert np.all(x_prime**2-t_prime**2>0)
    field, time, tangent = mode_frame(t, x, cutoff)
    # This is the canonical momentum density per coordinate u of a slice.
    momentum = x_prime[:, None]*time+t_prime[:, None]*tangent
    return field, momentum


def weighted_symplectic(q, p):
    return 2*np.pi/len(q)*(q.T@p-p.T@q)


def moving_slices():
    rows = []
    for cutoff in [4, 8, 16, 32]:
        dof = 2*cutoff+1
        samples = 8*dof
        eye = np.eye(dof)
        zero = np.zeros_like(eye)
        canonical = np.block([[zero, eye], [-eye, zero]])
        frames = []
        for warp,clock in [(0., 0.),(.12,.21),(-.18,-.16)]:
            q,p = sampling(cutoff,samples,warp,clock)
            np.testing.assert_allclose(weighted_symplectic(q,p), canonical, atol=1e-11)
            # Scale p relative to q when checking conditioning.
            frames.append(np.vstack([q,p/cutoff]))
        seed = np.random.default_rng(481+cutoff).normal(size=2*dof)
        def transport(a,b,state):
            return b@np.linalg.lstsq(a,state,rcond=None)[0]
        one_step = transport(frames[0],frames[2],frames[0]@seed)
        two_steps = transport(frames[1],frames[2],transport(frames[0],frames[1],frames[0]@seed))
        np.testing.assert_allclose(one_step,two_steps,atol=1e-11)
        rows.append({"retained_canonical_pairs":dof,
                     "sampling_sites_per_slice":samples,
                     "largest_sampling_condition_number":float(max(map(np.linalg.cond,frames))),
                     "max_symplectic_defect":float(max(
                         np.max(abs(weighted_symplectic(*sampling(cutoff,samples,a,b))-canonical))
                         for a,b in [(0.,0.),(.12,.21),(-.18,-.16)])),
                     "path_composition_defect":float(np.linalg.norm(one_step-two_steps))})
    return rows


def normal_geometry():
    # The commutator of normal vector fields on spacelike embeddings is
    # evaluated by differentiating their tangents. Orientation is (t,x).
    u = np.linspace(0,2*np.pi,151,endpoint=False)
    _,_,dt,dx = embedding(u,.17,.23)
    e = np.stack([dt,dx],axis=1)
    ep = (np.stack(embedding(u+1e-5,.17,.23)[2:],axis=1)-
          np.stack(embedding(u-1e-5,.17,.23)[2:],axis=1))/2e-5
    def normal(tangent):
        norm = np.sqrt(tangent[:,1]**2-tangent[:,0]**2)
        return tangent[:,::-1]/norm[:,None]
    normal_at = normal(e)
    h = np.sqrt(dx*dx-dt*dt)
    h_prime = (dx*ep[:,1]-dt*ep[:,0])/h
    normal_prime = ep[:,::-1]/h[:,None]-normal_at*(h_prime/h)[:,None]
    first,second = 1+.4*np.sin(u),.3+.2*np.cos(2*u)
    a,b = .4*np.cos(u),-.4*np.sin(2*u)
    def variation(weight, gradient):
        direction = normal_at*gradient[:,None]+normal_prime*weight[:,None]
        return (normal(e+1e-5*direction)-normal(e-1e-5*direction))/2e-5
    result = second[:,None]*variation(first,a)-first[:,None]*variation(second,b)
    expected = e*((second*a-first*b)/h**2)[:,None]
    err = np.max(abs(result-expected))
    assert err < 2e-9
    return {"embedded_normal_commutator_max_error":float(err)}


def spacelike_field_bracket():
    records = []
    # t difference 0.23, spatial separation 1.4; this pair lies on a
    # spacelike graph and neither light cone wraps the circle.
    dt,dx = .23,1.4
    for cutoff in [4,8,16,32,64,128,256]:
        modes = np.arange(1,cutoff+1)
        direct = dt/(2*np.pi)+np.sum(np.sin(modes*dt)*np.cos(modes*dx)/modes)/np.pi
        field,_,_ = mode_frame(np.array([dt,0.]),np.array([dx,0.]),cutoff)
        dof = 2*cutoff+1
        poisson = field[0,dof:]@field[1,:dof]-field[0,:dof]@field[1,dof:]
        np.testing.assert_allclose(poisson,direct,atol=1e-14)
        tail_bound = sum(1/abs(np.sin(a/2)) for a in (dt+dx,dt-dx))/(2*np.pi*(cutoff+1))
        assert abs(direct)<=tail_bound
        records.append({"nonzero_mode_cutoff":cutoff,"spacelike_bracket":float(direct),
                        "analytic_fixed_separation_bound":float(tail_bound)})
    assert abs(records[0]["spacelike_bracket"])>1e-4
    edge = []
    for distance in [.5,1.,2.,5.]:
        # A separation distance/cutoff outside the light front does not
        # converge to zero uniformly as the cutoff is removed.
        limit = .25-sici(distance)[0]/(2*np.pi)
        values = []
        for cutoff in [32,128,512,2048]:
            n = np.arange(1,cutoff+1)
            x = dt+distance/cutoff
            value = dt/(2*np.pi)+np.sum(np.sin(n*dt)*np.cos(n*x)/n)/np.pi
            values.append({"cutoff":cutoff,"bracket":float(value)})
        assert abs(values[-1]["bracket"]-limit)<1e-3
        edge.append({"scaled_distance_outside_front":distance,
                     "analytic_limit":float(limit),"samples":values})
    return {"fixed_spacelike_separation":records,"near_light_front":edge}


if __name__ == "__main__":
    print(json.dumps({"fcc_mixed_metric_momentum_response":mixed_bracket(),
                      "parametrized_moving_slice_replay":moving_slices(),
                      "embedding_bracket":normal_geometry(),
                      "spacelike_field_brackets_at_finite_cutoff":spacelike_field_bracket()},indent=2))
