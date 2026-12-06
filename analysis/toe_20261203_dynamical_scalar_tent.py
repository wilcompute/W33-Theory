"""Stationary curved Lorentzian tent with a varied bulk scalar and fixed boundary."""
from itertools import combinations
import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import least_squares, root

from toe_20261203_curved_lorentzian_sourced_tent import assemble
from toe_20261203_lorentzian_double_tent import BARYCENTRIC, DERIVATIVES, ETA
from toe_20261203_regge_iterated_stellar import PAIRS, squared, subdivide


RULE = [(float((x+1)/2),float(w/2)) for x,w in zip(*leggauss(6))]


def gravity_gradient(cells, flat, target):
    labels,triangles,live,areas,_ = assemble(cells,target)
    variation = np.array([target[e]-flat[e] for e in labels])
    deficits = np.zeros(len(triangles))
    for t,w in RULE:
        edges = {e:flat[e]+t*v for e,v in zip(labels,variation)}
        deficits += w*(assemble(cells,edges)[-1]@variation)
    return labels,live,deficits@areas,float(max(abs(deficits)))


def scalar_gradient(cells, edges, labels, boundary_values=(1,1,0,0,0,0)):
    count = max(max(c) for c in cells)+1
    all_cells = []
    stiffness = np.zeros((count,count))
    indices = {a:i for i,a in enumerate(labels)}
    for cell in cells:
        pairs = [squared(cell[i],cell[j]) for i,j in PAIRS]
        gram = sum(edges[e]*g for e,g in zip(pairs,DERIVATIVES))
        inverse = np.linalg.inv(gram)
        volume = np.sqrt(-np.linalg.det(gram))/24
        stiffness[np.ix_(cell,cell)] += volume*BARYCENTRIC@inverse@BARYCENTRIC.T
        all_cells.append((cell,pairs,inverse,volume))
    boundary = [1,2,3,4,5,6]
    internal = sorted(set(range(count))-set(boundary))
    scalar = np.zeros(count)
    scalar[boundary] = boundary_values
    scalar[internal] = -np.linalg.solve(stiffness[np.ix_(internal,internal)],
                                       stiffness[np.ix_(internal,boundary)]@scalar[boundary])
    gradient = np.zeros(len(labels))
    for cell,pairs,inverse,volume in all_cells:
        q = BARYCENTRIC.T@scalar[list(cell)]
        flow = inverse@q
        local = volume*(.25*(q@flow)*np.einsum("ij,aji->a",inverse,DERIVATIVES)-
                        .5*np.einsum("i,aij,j->a",flow,DERIVATIVES,flow))
        gradient[[indices[e] for e in pairs]] += local
    return gradient,scalar,float(np.linalg.norm((stiffness@scalar)[internal]))


def replay():
    points = np.array([[0.,0.,0.,0.],[-.48,0.,0.,0.],[.48,0.,0.,0.],
                       [0.,1.,1.,1.],[0.,1.,-1.,-1.],[0.,-1.,1.,-1.],[0.,-1.,-1.,1.]])
    cells = [tuple([0,apex]+[j for j in range(3,7) if j!=omit])
             for apex in [1,2] for omit in range(3,7)]
    flat = {squared(a,b):float((points[a]-points[b])@ETA@(points[a]-points[b]))
            for cell in cells for a,b in combinations(cell,2)}
    refined,flat_fine = subdivide(cells,flat,set(range(8)))

    def geometry(delta):
        return {edge:s+(delta[int(edge[1]>=3)] if edge[0]==0 else 0.) for edge,s in flat.items()}

    def evaluate(mesh,background,edges,g):
        labels,live,gravity,deficit = gravity_gradient(mesh,background,edges)
        matter,scalar,scalar_residual = scalar_gradient(mesh,edges,labels)
        total = gravity+g*matter
        return total[live],scalar,scalar_residual,deficit,labels,live

    data = []
    shift = np.zeros(2)
    for coupling in [.005,.02,.05]:
        def coarse_equations(delta):
            residual,*_ = evaluate(cells,flat,geometry(delta),coupling)
            return [residual[:2].mean(),residual[2:].mean()]
        solved = root(coarse_equations,shift,tol=1e-10)
        shift = solved.x
        coarse = geometry(shift)
        residual,scalar,scalar_error,deficit,*_ = evaluate(cells,flat,coarse,coupling)
        assert np.linalg.norm(residual)<1e-10 and scalar_error<1e-10 and deficit>1e-5
        _,lifted = subdivide(cells,coarse,set(range(8)))
        fine_residual,fine_scalar,fine_scalar_error,*_ = evaluate(refined,flat_fine,lifted,coupling)
        assert fine_scalar_error<1e-10
        assert np.linalg.norm(fine_residual)>1e-6
        np.testing.assert_allclose(fine_scalar[:7],scalar,atol=1e-11)
        data.append({"coupling":coupling,"squared_length_shifts":shift.tolist(),
                     "coarse_gravity_residual":float(np.linalg.norm(residual)),
                     "coarse_scalar_residual":scalar_error,"interior_scalar_value":float(scalar[0]),
                     "max_angle_change":deficit,
                     "stellar_lift_joint_gravity_residual":float(np.linalg.norm(fine_residual))})

    def star_lengths(coarse,position,shape):
        radial = coarse.copy()
        barycentric = np.r_[position,np.repeat((1-sum(position))/3,3)]
        for index,cell in enumerate(cells):
            for vertex in range(5):
                displacement = barycentric-np.eye(5)[vertex]
                radial[squared(cell[vertex],7+index)] = shape-sum(
                    displacement[a]*displacement[b]*coarse[squared(cell[a],cell[b])]
                    for a,b in PAIRS)
        return radial

    g = data[0]["coupling"]
    initial = np.r_[data[0]["squared_length_shifts"],.2,.2,0.]

    def fine_equations(parameters):
        close,position,shape = parameters[:2],parameters[2:4],parameters[4]
        background = star_lengths(flat,position,0.)
        candidate = star_lengths(geometry(close),position,shape)
        try:
            residual,_,_,_,labels,live = evaluate(refined,background,candidate,g)
        except (AssertionError,np.linalg.LinAlgError,ValueError):
            return np.full(5,10.)
        groups = [[] for _ in range(5)]
        for value,slot in zip(residual,live):
            a,b = labels[slot]
            group = (0 if b<3 else 1) if b<7 else (2 if a==0 else 3 if a<3 else 4)
            groups[group].append(value)
        return np.array([np.mean(group)*np.sqrt(len(group)) for group in groups])

    solution = least_squares(fine_equations,initial,
                             bounds=([-.02,-.02,.10,.10,-.002],[.03,.03,.32,.32,.002]),
                             max_nfev=32,ftol=1e-10,xtol=1e-10,gtol=1e-11)
    first_norm = np.linalg.norm(fine_equations(initial))
    narrow_norm = np.linalg.norm(solution.fun)
    if narrow_norm>1e-8:
        wider = least_squares(fine_equations,solution.x,
                              bounds=([-.02,-.02,.08,.08,-.002],[.03,.03,.42,.55,.002]),
                              max_nfev=20,ftol=1e-10,xtol=1e-10,gtol=1e-11)
        if np.linalg.norm(wider.fun)<narrow_norm:
            solution = wider
    last_norm = np.linalg.norm(solution.fun)
    assert last_norm<first_norm
    return {"status":"PASS","coarse_cells":8,"stellar_cells":40,"controls":data,
            "stellar_stationarity_search":{"coupling":g,"initial_norm":float(first_norm),
                "narrow_search_norm":float(narrow_norm),"best_norm":float(last_norm),
                "squared_length_shifts":solution.x[:2].tolist(),
                "insertion_barycentric_pair":solution.x[2:4].tolist(),
                "stellar_shape_shift":float(solution.x[4]),"converged_to_stationarity":bool(last_norm<1e-8)}}


if __name__=="__main__":
    print(json.dumps(replay(),indent=2))
