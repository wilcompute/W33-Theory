"""Lorentzian flat double-tent boundary response and stellar Schur test."""
from collections import Counter
from itertools import combinations
import json

import numpy as np

from toe_20261203_regge_iterated_stellar import FACETS, PAIRS
from toe_20261130_fcc_lorentzian_regge import squared_edge_to_gram


ETA = np.diag([-1.,1.,1.,1.])
DERIVATIVES = np.array([np.asarray(a,dtype=float) for a in squared_edge_to_gram(4,PAIRS)])
TRIANGLE_DERIVATIVES = np.array([np.asarray(a,dtype=float) for a in
                                squared_edge_to_gram(2,list(combinations(range(3),2)))])
BARYCENTRIC = np.vstack((-np.ones(4),np.eye(4)))


def simplex_hessian(points):
    vectors = (points[1:]-points[0]).T
    gram = vectors.T@ETA@vectors
    inv = np.linalg.inv(gram)
    normal = BARYCENTRIC@inv@BARYCENTRIC.T
    derivative = -(BARYCENTRIC@inv)@DERIVATIVES@(inv@BARYCENTRIC.T)
    result = np.zeros((10,10))
    for a,b in PAIRS:
        i,j,k = [r for r in range(5) if r not in (a,b)]
        tangents = (points[[j,k]]-points[i]).T
        triangle = tangents.T@ETA@tangents
        assert abs(np.linalg.det(triangle))>1e-7
        gradient = np.zeros(10)
        gradient[[PAIRS.index(p) for p in [(i,j),(i,k),(j,k)]]] = np.einsum(
            "ij,aji->a",np.linalg.inv(triangle),TRIANGLE_DERIVATIVES)
        angle = derivative[:,a,b]-normal[a,b]*(derivative[:,a,a]/normal[a,a]+
                                               derivative[:,b,b]/normal[b,b])/2
        result -= np.outer(gradient,angle)
    return (result+result.T)*np.sqrt(-np.linalg.det(gram))/8


def response(cells, points, internal_vertices):
    faces = Counter(tuple(sorted(cell[i] for i in f)) for cell in cells for f in FACETS)
    boundary = {edge for face,count in faces.items() if count==1 for edge in combinations(face,2)}
    edges = sorted({tuple(sorted((cell[i],cell[j]))) for cell in cells for i,j in PAIRS})
    live = [e for e in edges if e not in boundary]
    order = sorted(boundary)+live
    index = {e:i for i,e in enumerate(order)}
    full = np.zeros((len(edges),len(edges)))
    for cell in cells:
        slots = [index[tuple(sorted((cell[i],cell[j])))] for i,j in PAIRS]
        full[np.ix_(slots,slots)] += simplex_hessian(points[list(cell)])
    gauge = np.zeros((len(live),4*len(internal_vertices)))
    for i,(a,b) in enumerate(live):
        for j,vertex in enumerate(internal_vertices):
            tangent = 2*ETA@(points[a]-points[b])
            gauge[i,4*j:4*j+4] = tangent*(int(a==vertex)-int(b==vertex))
    n = len(boundary)
    h = full[n:,n:]
    cross = full[n:,:n]
    scale = max(np.linalg.norm(h),1.)
    defect = np.linalg.norm(full[:,n:]@gauge)/(scale*np.linalg.norm(gauge))
    assert defect<2e-10
    values,modes = np.linalg.eigh(h)
    keep = np.abs(values)>1e-8
    assert int((~keep).sum())==gauge.shape[1]
    schur = full[:n,:n]-cross.T@(modes[:,keep]/values[keep])@(modes[:,keep].T@cross)
    return schur,{"simplices":len(cells),"lapse_shift_nulls":int((~keep).sum()),
                  "interior_shape_rank":int(keep.sum()),"full_gauge_residual":float(defect),
                  "interior_nonzero_hessian":values[keep].tolist()}


def replay():
    points = np.array([[0.,0.,0.,0.],[-.44,.03,.01,-.02],[.52,-.02,.04,.01],
                       [0.,1.,1.,1.],[0.,1.,-1.,-1.],[0.,-1.,1.,-1.],[0.,-1.,-1.,1.]])
    cells = [tuple([0,apex]+[j for j in range(3,7) if j!=omit])
             for apex in [1,2] for omit in range(3,7)]
    coarse,first = response(cells,points,[0])
    centers = [points[list(c)].mean(axis=0) for c in cells]
    refined = [tuple([v for v in c if v!=omit]+[7+i])
               for i,c in enumerate(cells) for omit in c]
    fine,second = response(refined,np.vstack((points,centers)),[0,*range(7,15)])
    error = np.linalg.norm(fine-coarse)/np.linalg.norm(coarse)
    assert error<1e-9
    return {"status":"PASS","coarse":first,"stellar":second,
            "boundary_schur_relative_difference":float(error)}


if __name__=="__main__":
    print(json.dumps(replay(),indent=2))
