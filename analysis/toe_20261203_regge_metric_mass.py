"""Geometric metric mass on the iterated stationary Euclidean Regge star."""
import json
from itertools import combinations

import numpy as np
from scipy.linalg import eigh

from toe_20261203_regge_iterated_stellar import PAIRS, hessian, initial_star, squared, subdivide


def metric_mass(cells, edges, interior):
    index = {edge:i for i,edge in enumerate(interior)}
    derivatives = []
    for pair in PAIRS:
        dist = np.zeros((5,5))
        i,j = pair
        dist[i,j] = dist[j,i] = 1
        derivatives.append((dist[0,1:,None]+dist[None,1:,0]-dist[1:,1:])/2)
    mass = np.zeros((len(interior),len(interior)))
    for cell in cells:
        local_edges = [squared(cell[i],cell[j]) for i,j in PAIRS]
        gram = sum(edges[e]*d for e,d in zip(local_edges,derivatives))
        inverse = np.linalg.inv(gram)
        live = [i for i,e in enumerate(local_edges) if e in index]
        slots = [index[local_edges[i]] for i in live]
        tangent = inverse@np.asarray(derivatives)[live]
        mass[np.ix_(slots,slots)] += np.sqrt(np.linalg.det(gram))/24*np.einsum(
            "aij,bji->ab",tangent,tangent)
    return mass


def extend_prolongation(cells, edges, chosen, coefficients):
    weights = coefficients.copy()
    node = max(b for a,b in edges)+1
    for i,cell in enumerate(cells):
        if i not in chosen:
            continue
        for j,vertex in enumerate(cell):
            d = np.ones(5)/5-np.eye(5)[j]
            weights[squared(vertex,node)] = -sum(
                d[a]*d[b]*weights[squared(cell[a],cell[b])] for a,b in PAIRS)
        node += 1
    return weights


def replay():
    cells,edges = initial_star()
    coarse,base,_ = hessian(cells,edges)
    mass0 = metric_mass(cells,edges,base)
    source = {e:np.eye(len(base))[base.index(e)] if e in base else np.zeros(len(base))
              for e in edges}
    rows = []
    for level,chosen in [(1,set(range(8))),(2,set(range(0,40,5)))]:
        source = extend_prolongation(cells,edges,chosen,source)
        cells,edges = subdivide(cells,edges,chosen)
        fine,labels,_ = hessian(cells,edges)
        mass = metric_mass(cells,edges,labels)
        lift = np.array([source[e] for e in labels])
        eigen, modes = np.linalg.eigh(fine[6:,6:])
        keep = eigen>.1
        gauge = np.vstack((np.zeros((6,(~keep).sum())),modes[:,~keep]))
        shape = np.vstack((np.zeros((6,keep.sum())),modes[:,keep]))
        adapted = np.column_stack((lift,shape))
        metric_reduced = mass-mass@gauge@np.linalg.solve(gauge.T@mass@gauge,gauge.T@mass)
        pullback = lift.T@mass@lift
        relative_mass_error = np.linalg.norm(pullback-mass0)/np.linalg.norm(mass0)
        gauge_overlap = np.linalg.norm(gauge.T@mass@lift)/np.linalg.norm(mass0)
        assert relative_mass_error<1e-10 and gauge_overlap<1e-5
        values,vectors = eigh(adapted.T@fine@adapted,adapted.T@metric_reduced@adapted)
        positive = np.flatnonzero(values>0)[:3]
        rows.append({"stage":level,"metric_pullback_relative_error":float(relative_mass_error),
                     "normalized_gauge_overlap":float(gauge_overlap),
                     "normalized_shape_overlap":float(np.linalg.norm(lift.T@mass@shape)/np.linalg.norm(mass0)),
                     "lowest_positive_squared_poles":values[positive].tolist(),
                     "coarse_metric_residue_traces":np.einsum(
                         "ai,ab,bi->i",vectors[:6,positive],mass0,vectors[:6,positive]).tolist()})
    return {"status":"PASS","coarse_squared_poles":eigh(coarse,mass0,eigvals_only=True).tolist(),
            "refinements":rows}


if __name__=="__main__":
    print(json.dumps(replay(),indent=2))
