"""Fixed-boundary sourced curved Lorentzian tent and stellar reduction."""
from collections import Counter
from itertools import combinations
import json

import numpy as np
from numpy.polynomial.legendre import leggauss

from toe_20261203_lorentzian_double_tent import BARYCENTRIC, DERIVATIVES, ETA, TRIANGLE_DERIVATIVES
from toe_20261203_regge_iterated_stellar import FACETS, PAIRS, squared, subdivide


def assemble(cells, edges):
    labels = sorted(edges)
    slot = {edge:i for i,edge in enumerate(labels)}
    triangles = sorted({tuple(sorted(face)) for cell in cells for face in combinations(cell,3)})
    triangle_slot = {face:i for i,face in enumerate(triangles)}
    deficit_derivative = np.zeros((len(triangles),len(edges)))
    area_derivative = np.zeros_like(deficit_derivative)
    for cell in cells:
        local_edges = [squared(cell[i],cell[j]) for i,j in PAIRS]
        local_slots = [slot[e] for e in local_edges]
        gram = sum(edges[e]*d for e,d in zip(local_edges,DERIVATIVES))
        assert sum(np.linalg.eigvalsh(gram)<0)==1
        inverse = np.linalg.inv(gram)
        normal = BARYCENTRIC@inverse@BARYCENTRIC.T
        dnormal = -(BARYCENTRIC@inverse)@DERIVATIVES@(inverse@BARYCENTRIC.T)
        assert min(abs(np.diag(normal)))>1e-7
        for a,b in PAIRS:
            i,j,k = [r for r in range(5) if r not in (a,b)]
            face = tuple(sorted([cell[i],cell[j],cell[k]]))
            at = triangle_slot[face]
            tangents = (np.vstack((np.zeros(4),np.eye(4)))[[j,k]]-
                        np.vstack((np.zeros(4),np.eye(4)))[i]).T
            triangle = tangents.T@gram@tangents
            norm = np.sqrt(abs(np.linalg.det(triangle)))
            assert norm>1e-6
            area_derivative[at,[slot[squared(cell[x],cell[y])] for x,y in [(i,j),(i,k),(j,k)]]] = (
                norm/4*np.einsum("ij,aji->a",np.linalg.inv(triangle),TRIANGLE_DERIVATIVES))
            angle = (dnormal[:,a,b]-normal[a,b]*(dnormal[:,a,a]/normal[a,a]+
                                                   dnormal[:,b,b]/normal[b,b])/2)
            deficit_derivative[at,local_slots] -= np.sqrt(-np.linalg.det(gram))/norm*angle
    facets = Counter(tuple(sorted(cell[i] for i in f)) for cell in cells for f in FACETS)
    outer = {edge for f,count in facets.items() if count==1 for edge in combinations(f,2)}
    live = [i for i,e in enumerate(labels) if e not in outer]
    return labels,triangles,live,area_derivative,deficit_derivative


def experiment(cells, flat, target, fixed_tensions=None):
    labels,triangles,live,a,d = assemble(cells,target)
    displacements = np.array([target[e]-flat[e] for e in labels])
    x,w = leggauss(8)
    deficits = np.zeros(len(triangles))
    for node,weight in zip(x,w):
        edges = {e:flat[e]+.5*(1+node)*v for e,v in zip(labels,displacements)}
        derivative = assemble(cells,edges)[-1]
        deficits += .5*weight*(derivative@displacements)
    internal_hinges = np.any(a[:,live]!=0,axis=1)
    # Use every inherited interior hinge as a prescribed tension source.
    inferred = {f:float(deficits[i]) for i,f in enumerate(triangles) if internal_hinges[i]}
    tensions = inferred if fixed_tensions is None else fixed_tensions
    t = np.array([tensions.get(f,0.) for f in triangles])
    stationary = (deficits-t)@a[:,live]
    bare = deficits@a[:,live]
    full = a.T@d
    # At fixed physical boundary, the reference exterior-angle term is
    # a common boundary functional for both meshes. Include its changes
    # along the curved path, as well as the interior source subtraction.
    slots = {e:i for i,e in enumerate(labels)}
    for face,coefficient in zip(triangles,deficits-t):
        face_edges = list(combinations(face,2))
        gram = sum(target[e]*direction for e,direction in zip(face_edges,TRIANGLE_DERIVATIVES))
        inv = np.linalg.inv(gram)
        jacobian = inv@TRIANGLE_DERIVATIVES
        trace = np.trace(jacobian,axis1=1,axis2=2)
        area_second = np.sqrt(abs(np.linalg.det(gram)))/2*(
            np.outer(trace,trace)/4-np.einsum("aij,bji->ab",jacobian,jacobian)/2)
        where = [slots[e] for e in face_edges]
        full[np.ix_(where,where)] += coefficient*area_second
    np.testing.assert_allclose(full,full.T,atol=5e-8)
    full = (full+full.T)/2
    outer = [i for i in range(len(labels)) if i not in live]
    block = full[np.ix_(live,live)]
    cross = full[np.ix_(live,outer)]
    values,modes = np.linalg.eigh(block)
    keep = abs(values)>1e-8
    effective = full[np.ix_(outer,outer)]-cross.T@(modes[:,keep]/values[keep])@(modes[:,keep].T@cross)
    return effective,inferred,{"cells":len(cells),"bare_gradient_norm":float(np.linalg.norm(bare)),
                              "sourced_gradient_norm":float(np.linalg.norm(stationary)),
                              "interior_shape_rank":int(keep.sum()),"nulls":int((~keep).sum()),
                              "smallest_absolute_nonzero_mode":float(min(abs(values[keep])))}


def replay():
    points = np.array([[0.,0.,0.,0.],[-.44,.03,.01,-.02],[.52,-.02,.04,.01],
                       [0.,1.,1.,1.],[0.,1.,-1.,-1.],[0.,-1.,1.,-1.],[0.,-1.,-1.,1.]])
    cells = [tuple([0,apex]+[j for j in range(3,7) if j!=omit])
             for apex in [1,2] for omit in range(3,7)]
    flat = {squared(a,b):float((points[a]-points[b])@ETA@(points[a]-points[b]))
            for cell in cells for a,b in combinations(cell,2)}
    curved = flat.copy()
    for b,delta in enumerate([.014,-.008,.031,-.01,.022,-.016],1):
        curved[0,b] += delta
    coarse,tensions,a = experiment(cells,flat,curved)
    assert a["sourced_gradient_norm"]<1e-12 and a["bare_gradient_norm"]>1e-4
    refined,flat_refined = subdivide(cells,flat,set(range(8)))
    cells_check,curved_refined = subdivide(cells,curved,set(range(8)))
    assert cells_check==refined
    fine,check,b = experiment(refined,flat_refined,curved_refined,tensions)
    assert max(abs(check[f]-v) for f,v in tensions.items())<1e-9
    assert b["sourced_gradient_norm"]<1e-9
    error = np.linalg.norm(fine-coarse)/np.linalg.norm(coarse)
    assert error<1e-7
    return {"status":"PASS","coarse":a,"stellar":b,"max_source_tension":max(map(abs,tensions.values())),
            "boundary_schur_relative_difference":float(error)}


if __name__=="__main__":
    print(json.dumps(replay(),indent=2))
