"""Schur reduction on repeated stellar subdivisions of the curved Regge star."""
from collections import Counter
from itertools import combinations, product
import json
from math import acos, pi, sqrt

import numpy as np
from scipy.optimize import brentq


PAIRS = list(combinations(range(5),2))
TRIPLES = list(combinations(range(5),3))
FACETS = list(combinations(range(5),4))


def squared(a,b):
    return tuple(sorted((a,b)))


def initial_star():
    c = -.4

    def stationarity(x):
        q = x-15
        r,o = 15/7+25/q,10/7+25/q
        da = 2*pi-3*acos(-o/r)
        db = 2*pi-4*acos(5/sqrt(q*r))
        return da*sqrt(x-1)/2+3*db*(1-c)/(4*sqrt(1-c*c))

    x = brentq(stationarity,22.5,30.,xtol=1e-13)
    equator = [3,4,5,6]
    cells = [tuple([0,apex]+[j for j in equator if j != omitted])
             for apex in [1,2] for omitted in equator]
    edges = {}
    for cell in cells:
        for a,b in combinations(cell,2):
            edges[a,b] = (x if b<3 else 1.) if a==0 else (x-1 if a<3 else 2-2*c)
    return cells,edges


def subdivide(cells, edges, selected):
    new_cells,new_edges = [],edges.copy()
    serial = max(b for a,b in edges)+1
    for index,cell in enumerate(cells):
        if index not in selected:
            new_cells.append(cell)
            continue
        gram = np.zeros((5,5))
        for i,j in product(range(1,5),repeat=2):
            a,b,c = cell[0],cell[i],cell[j]
            side = new_edges[squared(b,c)] if i!=j else 0.
            gram[i,j] = (new_edges[squared(a,b)]+new_edges[squared(a,c)]-side)/2
        position = np.ones(5)/5
        for i,a in enumerate(cell):
            direction = position-np.eye(5)[i]
            new_edges[squared(a,serial)] = direction@gram@direction
        new_cells.extend(tuple([v for v in cell if v!=omitted]+[serial]) for omitted in cell)
        serial += 1
    return new_cells,new_edges


def hessian(cells, edges):
    facets = Counter(tuple(sorted(cell[i] for i in f)) for cell in cells for f in FACETS)
    boundary = {e for f,count in facets.items() if count==1 for e in combinations(f,2)}
    boundary_triangles = {t for f,count in facets.items() if count==1 for t in combinations(f,3)}
    interior = [e for e in edges if e not in boundary]
    ordered = interior+[e for e in edges if e in boundary]
    edge_index = {e:i for i,e in enumerate(ordered)}
    all_values = np.array([edges[e] for e in ordered])
    triangles = sorted({tuple(sorted(cell[i] for i in t)) for cell in cells for t in TRIPLES})
    tri_index = {tri:i for i,tri in enumerate(triangles)}
    tri_edges = np.array([[edge_index[e] for e in combinations(t,2)] for t in triangles])
    cell_edges = np.array([[edge_index[squared(cell[i],cell[j])] for i,j in PAIRS] for cell in cells])
    cell_triangles = np.array([[tri_index[tuple(sorted(cell[i] for i in t))] for t in TRIPLES]
                               for cell in cells])
    opposites = np.array([[i for i in range(5) if i not in t] for t in TRIPLES]).T
    starts = np.array([pi if t in boundary_triangles else 2*pi for t in triangles])

    def gradient(values):
        dist = np.zeros((len(cells),5,5))
        for col,(i,j) in enumerate(PAIRS):
            dist[:,i,j] = dist[:,j,i] = values[cell_edges[:,col]]
        rad = dist[:,1:,0]
        g = (rad[:,:,None]+rad[:,None,:]-dist[:,1:,1:])/2
        inverse = np.linalg.inv(g)
        normal = np.zeros((len(cells),5,5))
        normal[:,1:,1:] = inverse
        normal[:,0,1:] = normal[:,1:,0] = -inverse.sum(axis=1)
        normal[:,0,0] = inverse.sum(axis=(1,2))
        a,b = opposites
        angle = np.arccos(-normal[:,a,b]/np.sqrt(normal[:,a,a]*normal[:,b,b]))
        deficits = starts.copy()
        np.add.at(deficits,cell_triangles.ravel(),-angle.ravel())
        triangles_values = values[tri_edges]
        sums = triangles_values.sum(axis=1)
        area = np.sqrt(sums**2-2*(triangles_values**2).sum(axis=1))/4
        weighted = deficits[:,None]*(sums[:,None]-2*triangles_values)/(16*area[:,None])
        result = np.zeros(len(interior))
        keep = tri_edges<len(interior)
        np.add.at(result,tri_edges[keep],weighted[keep])
        return result

    columns = []
    for i,s in enumerate(all_values[:len(interior)]):
        shift = np.zeros_like(all_values)
        shift[i] = 5e-7*max(s,.04)
        central = (gradient(all_values+shift)-gradient(all_values-shift))/(2*shift[i])
        half = (gradient(all_values+shift/2)-gradient(all_values-shift/2))/shift[i]
        columns.append((4*half-central)/3)
    matrix = np.column_stack(columns)
    return (matrix+matrix.T)/2,interior,float(np.max(abs(gradient(all_values))))


def replay():
    cells,edges = initial_star()
    reference,base_edges,defect = hessian(cells,edges)
    assert len(base_edges)==6 and defect<1e-10
    controls = []
    for level in [1,2]:
        # At level two, split one child of each of the eight original parents.
        chosen = set(range(8)) if level==1 else set(range(0,40,5))
        cells,edges = subdivide(cells,edges,chosen)
        fine,fine_edges,defect = hessian(cells,edges)
        assert fine_edges[:6]==base_edges
        vals,modes = np.linalg.eigh(fine[6:,6:])
        kept = vals>.1
        assert int(kept.sum())==8*level
        assert max(abs(vals[~kept]))<.03
        connection = -(modes[:,kept]/vals[kept])@(modes[:,kept].T@fine[6:,:6])
        schur = fine[:6,:6]+fine[:6,6:]@connection
        error = np.linalg.norm(schur-reference)/np.linalg.norm(reference)
        assert error<3e-5 and defect<1e-10
        # Example kinetic metric: Euclidean norm on raw squared lengths after
        # orthogonal removal of the displacement nulls.
        inertia = np.eye(6)+connection.T@connection
        difference = np.linalg.norm(inertia-np.eye(6))
        assert difference>1e-5
        detail = modes[:,kept]
        mixed = fine[:6,6:]@detail
        dynamic = np.block([[fine[:6,:6],mixed],[mixed.T,np.diag(vals[kept])]])
        poles,vectors = np.linalg.eigh(dynamic)
        lowest_positive = np.flatnonzero(poles>0)[:3]
        controls.append({"stage":level,"cells":len(cells),"stationarity_defect":defect,
                         "detail_nulls":int((~kept).sum()),"detail_shape_rank":int(kept.sum()),
                         "coarse_static_schur_relative_difference":float(error),
                         "example_inertia_difference":float(difference),
                         "example_positive_poles":poles[lowest_positive].tolist(),
                         "example_coarse_residue_traces":
                             np.sum(vectors[:6,lowest_positive]**2,axis=0).tolist()})
    return {"status":"PASS","coarse_stiffness_eigenvalues":np.linalg.eigvalsh(reference).tolist(),
            "controls":controls}


if __name__=="__main__":
    print(json.dumps(replay(),indent=2))
