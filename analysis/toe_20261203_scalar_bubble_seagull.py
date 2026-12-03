"""Finite Euclidean scalar determinant including the full bubble and seagull."""
from itertools import permutations, product
import json

import numpy as np
from scipy.linalg import null_space

from toe_20261130_fcc_lorentzian_regge import positions


def scalar_loop(size):
    volume = size**4
    metric = np.eye(4)
    metric[1:,1:] += 1
    inverse = np.linalg.inv(metric)
    cells = [np.array(positions(order)) for order in permutations(range(4))]
    shifts = np.array(list(product(range(size),repeat=4)))
    phases = 2*np.pi*shifts[:,0]/size
    displacement = np.column_stack((.24*np.cos(phases), .18*np.sin(phases),
                                    .11*np.cos(phases),np.zeros(volume)))
    forward = np.zeros((3,volume,volume))
    step = .001
    finite = np.zeros((2,volume,volume))
    lumped = np.zeros((3,volume))
    for nodes in cells:
        pts = (shifts[:,None,:]+nodes)%size
        indices = np.ravel_multi_index(pts.transpose(2,0,1),[size]*4)
        simplex = np.linalg.inv(nodes[1:])
        grad = np.column_stack((-simplex.sum(axis=1),simplex))
        delta = displacement[indices[:,1:]]-displacement[indices[:,:1]]
        velocity_gradient = (simplex@delta).transpose(0,2,1)
        trace = np.trace(velocity_gradient,axis1=1,axis2=2)[:,None,None]
        volume_second = trace[:,0,0]**2-np.trace(velocity_gradient@velocity_gradient,axis1=1,axis2=2)
        transposed = velocity_gradient.transpose(0,2,1)
        lin = velocity_gradient@inverse+inverse@transposed
        tensors = [
            np.broadcast_to(inverse,velocity_gradient.shape),trace*inverse-lin,
            ((trace**2-np.trace(velocity_gradient@velocity_gradient,axis1=1,axis2=2)
              [:,None,None])*inverse-2*trace*lin+
             2*(velocity_gradient@velocity_gradient@inverse+inverse@transposed@transposed+
                velocity_gradient@inverse@transposed)),
        ]
        for slot,tensor in enumerate(tensors):
            np.add.at(forward[slot],(indices[:,:,None],indices[:,None,:]),grad.T@tensor@grad/24)
        volume_jets = np.column_stack((np.ones(len(indices)),trace[:,0,0],volume_second))
        for i in range(3):
            np.add.at(lumped[i],indices,np.broadcast_to(volume_jets[:,i,None]/120,indices.shape))
        for slot,t in enumerate((-step,step)):
            jac = np.eye(4)+t*velocity_gradient
            invjac = np.linalg.inv(jac)
            tensor = np.linalg.det(jac)[:,None,None]*(invjac@inverse@invjac.transpose(0,2,1))
            np.add.at(finite[slot],(indices[:,:,None],indices[:,None,:]),grad.T@tensor@grad/24)
    quotient = null_space(np.ones((1,volume)))
    k,v,w = [quotient.T@a@quotient for a in forward]
    h = np.linalg.solve(k,v)
    seagull = np.trace(np.linalg.solve(k,w))/2
    bubble = -np.trace(h@h)/2
    exact = seagull+bubble
    logdet = lambda a: np.linalg.slogdet(a)[1]/2
    numerical = (sum(logdet(quotient.T@a@quotient) for a in finite)-2*logdet(k))/step**2
    assert min(np.linalg.eigvalsh(k))>0
    assert abs(numerical-exact)<2e-5
    assert abs(exact)>1e-3
    assert np.max(abs(lumped.sum(axis=1)[1:]))<1e-10
    measure = -.5*np.sum(lumped[2]/lumped[0]-(lumped[1]/lumped[0])**2)
    return {"periodic_side":size,"scalar_modes":volume-1,"bubble":float(bubble),
            "seagull_along_vertex_displacement":float(seagull),
            "effective_action_second_derivative":float(exact),
            "lumped_volume_measure_contribution":float(measure),
            "lumped_volume_measure_total":float(exact+measure),
            "finite_difference_discrepancy":float(abs(exact-numerical))}


def stellar_gaussian():
    # A constant-metric simplex, with its boundary scalar values held fixed.
    parent = np.vstack((np.zeros(4),np.eye(4)))
    rng = np.random.default_rng(358)
    rows = []
    for _ in range(6):
        center = rng.dirichlet(np.ones(5)*2)
        coords = np.vstack((parent,center@parent))
        stiffness = np.zeros((6,6))
        for omit in range(5):
            chosen = [j for j in range(6) if j!=omit]
            points = coords[chosen]
            vectors = points[1:]-points[0]
            gradient = np.linalg.inv(vectors)
            grad = np.column_stack((-gradient.sum(axis=1),gradient))
            stiffness[np.ix_(chosen,chosen)] += (grad.T@grad)*abs(np.linalg.det(vectors))/24
        cross = stiffness[:5,5]
        schur = stiffness[:5,:5]-np.outer(cross,cross)/stiffness[5,5]
        grad = np.column_stack((-np.ones(4),np.eye(4)))
        error = np.linalg.norm(schur-grad.T@grad/24)
        assert error<1e-12
        np.testing.assert_allclose(-cross/stiffness[5,5],center,atol=1e-13)
        rows.append({"center_coefficient":float(stiffness[5,5]),"coarse_schur_error":float(error),
                     "log_local_measure_needed":float(np.log(stiffness[5,5]/(2*np.pi))/2)})
    return rows


if __name__=="__main__":
    print(json.dumps({"status":"PASS","loops":[scalar_loop(size) for size in [3,4,5]],
                      "stellar_gaussian_gluing":stellar_gaussian()},indent=2))
