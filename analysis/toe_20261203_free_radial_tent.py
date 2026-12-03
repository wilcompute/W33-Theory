"""Free all interior length variables on the dynamical scalar stellar tent."""
from itertools import combinations
import json
from pathlib import Path

import numpy as np

from toe_20261203_curved_lorentzian_sourced_tent import assemble
from toe_20261203_dynamical_scalar_tent import RULE, gravity_gradient, scalar_gradient
from toe_20261203_lorentzian_double_tent import ETA, TRIANGLE_DERIVATIVES
from toe_20261203_regge_iterated_stellar import PAIRS, squared, subdivide


def replay():
    root = Path(__file__).resolve().parents[1]
    source = json.loads((root/"data/toe_20261203_dynamical_scalar_tent.json").read_text())
    start = source["stellar_stationarity_search"]
    coupling = start["coupling"]
    points = np.array([[0,0,0,0],[-.48,0,0,0],[.48,0,0,0],[0,1,1,1],
                       [0,1,-1,-1],[0,-1,1,-1],[0,-1,-1,1]])
    cells = [(0,apex,*[j for j in range(3,7) if j!=omit])
             for apex in [1,2] for omit in range(3,7)]
    flat = {squared(a,b):(points[a]-points[b])@ETA@(points[a]-points[b])
            for cell in cells for a,b in combinations(cell,2)}
    mesh,_ = subdivide(cells,flat,set(range(8)))
    coarse = {e:value+(start["squared_length_shifts"][int(e[1]>=3)] if e[0]==0 else 0)
              for e,value in flat.items()}
    position = start["insertion_barycentric_pair"]
    bary = np.r_[position,np.repeat((1-sum(position))/3,3)]

    def extend(edges,shape):
        out = edges.copy()
        for index,cell in enumerate(cells):
            for i,v in enumerate(cell):
                delta = bary-np.eye(5)[i]
                out[squared(v,7+index)] = shape-sum(
                    delta[a]*delta[b]*edges[squared(cell[a],cell[b])] for a,b in PAIRS)
        return out

    ref, seed = extend(flat,0), extend(coarse,start["stellar_shape_shift"])
    labels,_,live,*_ = assemble(mesh,seed)
    edges = np.array([seed[e] for e in labels])
    labels_live = [labels[i] for i in live]
    slots = {edge:i for i,edge in enumerate(labels)}
    reference = np.array([ref[e] for e in labels])

    def edge_map(x):
        return dict(zip(labels,x))

    def residual(x):
        target = edge_map(x)
        _,_,gravity,angle = gravity_gradient(mesh,ref,target)
        matter,_,scalar_error = scalar_gradient(mesh,target,labels)
        return (gravity+coupling*matter)[live],scalar_error,angle

    norm = lambda row: float(np.linalg.norm(row))
    initial,_,_ = residual(edges)
    np.testing.assert_allclose(norm(initial),start["best_norm"],atol=1e-9)
    history = []
    # Differentiate the exact scalar solve separately and use an analytic
    # gravity Hessian from the same local area/angle derivatives.

    def tangent(x):
        target = edge_map(x)
        _,triangles,_,area,angle = assemble(mesh,target)
        delta = x-reference
        deficits = sum(weight*(assemble(mesh,edge_map(x-(1-t)*delta))[-1]@delta)
                       for t,weight in RULE)
        hessian = area.T@angle
        for face,coefficient in zip(triangles,deficits):
            ids = [slots[e] for e in combinations(face,2)]
            gram = sum(x[i]*direction for i,direction in zip(ids,TRIANGLE_DERIVATIVES))
            jac = np.linalg.inv(gram)@TRIANGLE_DERIVATIVES
            trace = np.trace(jac,axis1=1,axis2=2)
            change = np.outer(trace,trace)/4-np.einsum("aij,bji->ab",jac,jac)/2
            hessian[np.ix_(ids,ids)] += coefficient*np.sqrt(abs(np.linalg.det(gram)))*change/2
        columns = []
        for index in live:
            offset = np.zeros_like(x)
            offset[index] = 1e-7
            plus = scalar_gradient(mesh,edge_map(x+offset),labels)[0]
            minus = scalar_gradient(mesh,edge_map(x-offset),labels)[0]
            columns.append(((plus-minus)/2e-7)[live])
        return hessian[np.ix_(live,live)]+coupling*np.column_stack(columns)

    first_jacobian = tangent(edges)
    direction = np.zeros_like(edges)
    direction[live] = np.cos(np.arange(len(live)))
    direct = (residual(edges+1e-7*direction)[0]-residual(edges-1e-7*direction)[0])/2e-7
    derivative_error = norm(direct-first_jacobian@direction[live])/norm(direct)
    assert derivative_error<1e-5
    for step in range(6):
        current,_,_ = residual(edges)
        jac = first_jacobian if step==0 else tangent(edges)
        u,s,vt = np.linalg.svd(jac,full_matrices=False)
        amplitudes = u.T@current
        candidates = []
        for cutoff in [1e-9,1e-6,1e-4,1e-3,.01]:
            keep = s > cutoff*s[0]
            update = -(vt[keep].T@(amplitudes[keep]/s[keep]))
            if norm(update)==0:
                continue
            delta = np.zeros_like(edges)
            delta[live] = update*min(1,.012/norm(update))
            for scale in [1.,.5,.25]:
                candidate = edges+scale*delta
                try:
                    size = norm(residual(candidate)[0])
                except (AssertionError,np.linalg.LinAlgError):
                    continue
                candidates.append((size,candidate,cutoff,scale))
                if size<norm(current):
                    break
        history.append({"before":norm(current),"strongest_singular_values":s[:6].tolist(),
                        "weakest_singular_values":s[-6:].tolist(),
                        "source_norm_below_1e-3_relative":norm(amplitudes[s<.001*s[0]])})
        if not candidates or min(x[0] for x in candidates)>=norm(current)-1e-12:
            break
        size,edges,cutoff,scale = min(candidates,key=lambda x:x[0])
        history[-1].update({"after":size,"relative_cutoff":cutoff,"step_fraction":scale})
    final,scalar_error,angle = residual(edges)
    assert norm(final)<=norm(initial)
    return {"interior_edges":len(labels_live),"radial_edges":sum(b>=7 for a,b in labels_live),
            "initial_residual":norm(initial),"final_residual":norm(final),
            "scalar_residual":scalar_error,"max_angle_change":angle,
            "tangent_relative_error":derivative_error,"iterations":history,
            "final_interior_squared_lengths":[[a,b,float(edges[slot])]
                                              for (a,b),slot in zip(labels_live,live)]}


if __name__=="__main__":
    print(json.dumps(replay(),indent=2))
