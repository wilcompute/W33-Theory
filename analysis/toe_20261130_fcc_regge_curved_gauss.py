"""Length-derived transport and the curved discrete Gauss split on an FCC slab."""
from itertools import combinations
import json

import numpy as np
from scipy.linalg import null_space
import sympy as sp

from toe_20261130_fcc_regge_normal_gauss import CORNERS, ETA, FAN, FCC_FRAME, chain


SPATIAL_ORIGIN = (0,0,0,0)
SPATIAL_FAR = (0,1,1,1)
APEX = {"past":(-1,0,0,0),"future":(1,1,1,1)}
BARYCENTRIC = np.vstack([-np.ones(3),np.eye(3)])
UNIT_TIME = np.array([1.,0.,0.,0.])


def signed_square(vector):
    return float(vector@ETA@vector)


def pair(a,b):
    return tuple(sorted((a,b)))


def spatial_tets():
    return [tuple((0,*v) for v in chain(order)) for order in FAN]


def background_points():
    return {v:np.r_[5*v[0],FCC_FRAME@v[1:]]
            for v in (*((0,*v) for v in CORNERS),*APEX.values())}


def edge_lengths(points):
    edges = {}
    for tet in spatial_tets():
        for apex in APEX.values():
            for a,b in combinations((*tet,apex),2):
                edges[pair(a,b)] = signed_square(points[b]-points[a])
    return edges


def frame(tet, apex, lengths):
    """Reconstruct a four-simplex in its spatial tetrahedron's rest frame."""
    origin = tet[0]
    g = np.array([[(lengths[pair(origin,i)]+lengths[pair(origin,j)]
                    -(lengths[pair(i,j)] if i != j else 0))/2
                   for j in tet[1:]] for i in tet[1:]])
    orient = np.column_stack([FCC_FRAME@v[1:] for v in tet[1:]])
    orient = orient@np.linalg.inv(np.linalg.cholesky(orient.T@orient).T)
    spatial = orient@np.linalg.cholesky(g).T
    y = np.linalg.solve(spatial.T,np.array([(lengths[pair(origin,i)]+lengths[pair(origin,apex)]
                                             -lengths[pair(i,apex)])/2 for i in tet[1:]]))
    dt = np.sign(apex[0])*np.sqrt(y@y-lengths[pair(origin,apex)])
    vertices = {origin:np.zeros(4),apex:np.r_[dt,y]}
    vertices.update({v:np.r_[0.,p] for v,p in zip(tet[1:],spatial.T)})
    for a,b in combinations((*tet,apex),2):
        assert abs(signed_square(vertices[b]-vertices[a])-lengths[pair(a,b)])<1e-10
    return vertices


def differences(vertices, shared):
    return np.column_stack([vertices[v]-vertices[shared[0]] for v in shared[1:]])


def face_frame(vertices, shared):
    tangent = differences(vertices,shared)
    normal = null_space(tangent.T@ETA)[:,0]
    normal /= np.sqrt(signed_square(normal))
    basis = np.column_stack([tangent,normal])
    basis[:,3] *= np.sign(np.linalg.det(basis))
    return basis


def comparison(old,new,triangle,apex):
    shared = (*triangle,apex)
    transform = face_frame(new,shared)@np.linalg.inv(face_frame(old,shared))
    assert np.max(abs(transform.T@ETA@transform-ETA))<1e-10
    assert np.linalg.det(transform)>0 and transform[0,0]>0
    return transform


def intrinsic_comparison(old,new,triangle):
    def tri_frame(vertices):
        tangent = differences(vertices,triangle)[1:,:]
        normal = np.cross(tangent[:,0],tangent[:,1])
        return np.column_stack([tangent,normal/np.linalg.norm(normal)])
    result = np.eye(4)
    result[1:,1:] = tri_frame(new)@np.linalg.inv(tri_frame(old))
    return result


def canonical_boost(target_normal):
    """Minimal boost from unit time to the supplied future unit normal."""
    normal = np.asarray(target_normal)
    assert abs(signed_square(normal)+1)<1e-10
    w = normal[1:]
    result = np.empty((4,4))
    result[0,:] = normal
    result[1:,0] = w
    result[1:,1:] = np.eye(3)+np.outer(w,w)/(1+normal[0])
    return result


def rotation_angle(transform, axis):
    rotation = transform[1:,1:]
    axial = np.array([rotation[2,1]-rotation[1,2],rotation[0,2]-rotation[2,0],
                      rotation[1,0]-rotation[0,1]])/2
    return float(np.arctan2(axis@axial,(np.trace(rotation)-1)/2))


def intrinsic_deficit(frames,tets):
    deficit = 2*np.pi
    for tet,vertices in zip(tets,frames):
        spatial = differences(vertices,tet)
        Q = BARYCENTRIC@np.linalg.inv(spatial.T@ETA@spatial)@BARYCENTRIC.T
        deficit -= np.arccos(np.clip(-Q[1,2]/np.sqrt(Q[1,1]*Q[2,2]),-1,1))
    return float(deficit)


def analyse(lengths):
    tets = spatial_tets()
    frames = {side:[frame(tet,apex,lengths) for tet in tets] for side,apex in APEX.items()}
    triangles = [tuple(sorted(set(tet)&set(tets[(i+1)%6]))) for i,tet in enumerate(tets)]
    R = np.eye(4)
    loops = {side:np.eye(4) for side in APEX}
    boost_loops = {side:np.eye(4) for side in APEX}
    pure_boosts = {side:[] for side in APEX}
    strip = np.eye(4)
    face_rapidities = []
    max_intrinsic_difference = 0.0
    min_path_gap = float("inf")
    for i,triangle in enumerate(triangles):
        j = (i+1)%6
        intrinsic = intrinsic_comparison(frames["future"][i],frames["future"][j],triangle)
        R = intrinsic@R
        step = {}
        for side,apex in APEX.items():
            step[side] = ambient = comparison(frames[side][i],frames[side][j],triangle,apex)
            boost = canonical_boost(ambient@UNIT_TIME)
            pure_boosts[side].append(boost)
            recovered = np.linalg.solve(boost,ambient)
            error = float(np.max(abs(recovered-intrinsic)))
            max_intrinsic_difference = max(max_intrinsic_difference,error)
            loops[side] = ambient@loops[side]
            boost_loops[side] = boost@intrinsic@boost_loops[side]@np.linalg.inv(intrinsic)
            tangent = differences(frames[side][j],triangle)
            assert np.max(abs(boost@tangent-tangent))<1e-10
        relative = step["future"]@np.linalg.inv(step["past"])
        assert np.max(abs(relative-canonical_boost(relative@UNIT_TIME)))<1e-10
        triangle_tangents = differences(frames["future"][j],triangle)[1:,:]
        face_normal = np.cross(triangle_tangents[:,0],triangle_tangents[:,1])
        face_normal /= np.linalg.norm(face_normal)
        face_rapidities.append(float(np.arcsinh(face_normal@relative[1:,0])))
        strip = relative@step["past"]@strip@np.linalg.inv(step["past"])
        min_path_gap = min(min_path_gap,float(np.max(abs(step["past"]-step["future"]))))
    assert max_intrinsic_difference<1e-10
    e = frames["future"][0][SPATIAL_FAR][1:]
    axis = e/np.linalg.norm(e)
    theta_R = rotation_angle(R,axis)
    deficit = intrinsic_deficit(frames["future"],tets)
    assert abs(theta_R+deficit)<1e-10
    assert np.max(abs(strip-loops["future"]@np.linalg.inv(loops["past"])))<1e-10

    recorded = {}
    for side,H in loops.items():
        X = H@np.linalg.inv(R)
        assert np.max(abs(X-boost_loops[side]))<1e-10
        polar = canonical_boost(H@UNIT_TIME)
        rotation = np.linalg.solve(polar,H)
        extrinsic = np.linalg.solve(polar,X)
        assert np.max(abs(rotation-extrinsic@R))<1e-10
        theta_H,theta_X = rotation_angle(rotation,axis),rotation_angle(extrinsic,axis)
        assert abs(theta_H-theta_X-theta_R)<1e-10
        recorded[side] = {"ambient_polar_rotation":theta_H,"extrinsic_polar_rotation":theta_X,
                          "ambient_boost_size":float(np.linalg.norm(H[1:,0])),
                          "maximum_step_boost_size":max(float(np.linalg.norm(B[1:,0])) for B in pure_boosts[side])}
    return {"intrinsic_deficit":deficit,"intrinsic_rotation":theta_R,
            "maximum_intrinsic_transport_difference":max_intrinsic_difference,
            "minimum_future_past_transport_difference":min_path_gap,
            "triangle_deficit_boost_rapidities":face_rapidities,
            "ordered_triangle_boost_strip_equals_loop_difference":True,"choices":recorded}


def future_variation():
    return {SPATIAL_FAR:sp.Rational(9,20),SPATIAL_ORIGIN:-sp.Rational(8,25),
            (0,1,0,0):sp.Rational(7,25),(0,0,1,1):-sp.Rational(11,50)}


def deformed_lengths(diagonal, future_scale):
    lengths = edge_lengths(background_points())
    lengths[pair(SPATIAL_ORIGIN,SPATIAL_FAR)] += diagonal
    for vertex,change in future_variation().items():
        lengths[pair(vertex,APEX["future"])] += future_scale*float(change)
    return lengths


def future_only_path_coefficient():
    """Coefficient of the ordered boost commutator at the flat spatial metric."""
    frame_matrix = sp.Matrix([[0,1,1],[1,0,1],[1,1,0]])
    tangent = future_variation()
    apex_changes = []
    for tet in spatial_tets():
        basis = sp.Matrix.hstack(*(frame_matrix*sp.Matrix(v[1:]) for v in tet[1:]))
        source = sp.Matrix([(tangent.get(tet[0],0)-tangent.get(v,0))/2 for v in tet[1:]])
        apex_changes.append(basis.T.inv()*source)
    speeds = [(second-first)/5 for first,second in zip(apex_changes,apex_changes[1:]+apex_changes[:1])]
    assert sum(speeds,sp.zeros(3,1)).is_zero_matrix
    body = frame_matrix*sp.ones(3,1)
    unit_body = body/sp.sqrt(body.dot(body))
    assert all(unit_body.dot(speed)==0 for speed in speeds)
    commutator_rotation = sp.simplify(sum(unit_body.dot(a.cross(b)) for a,b in combinations(speeds,2))/2)
    assert commutator_rotation == 7907*sp.sqrt(3)/2000000
    cubic_square_difference = sp.simplify(2*sp.sqrt(3)*commutator_rotation)
    assert cubic_square_difference == sp.Rational(23721,1000000)
    responses = []
    for scale in (.2,.1,.05):
        result = analyse(deformed_lengths(0,scale))
        assert abs(result["intrinsic_deficit"])<1e-10
        past = result["choices"]["past"]
        assert abs(past["ambient_polar_rotation"])<1e-10 and past["ambient_boost_size"]<1e-10
        rotation = result["choices"]["future"]["ambient_polar_rotation"]
        responses.append({"scale":scale,"future_rotation_over_scale_squared":rotation/scale**2})
    assert abs(responses[-1]["future_rotation_over_scale_squared"]-float(commutator_rotation))<1e-5
    def square_difference(diagonal,scale):
        sides = analyse(deformed_lengths(diagonal,scale))["choices"]
        return sides["future"]["ambient_polar_rotation"]**2-sides["past"]["ambient_polar_rotation"]**2

    cubic_controls = []
    for h in (.02,.01,.005):
        def symmetric_coefficient(diagonal):
            return (square_difference(diagonal,h)+square_difference(diagonal,-h)
                    -2*square_difference(diagonal,0))/(2*h**2)
        measured = (symmetric_coefficient(h)-symmetric_coefficient(-h))/(2*h)
        cubic_controls.append({"step":h,"measured_squared_rotation_mixed_coefficient":measured})
    assert abs(cubic_controls[-1]["measured_squared_rotation_mixed_coefficient"]
               -float(cubic_square_difference))<1e-5
    return {"exact_second_order_future_minus_past_rotation":str(commutator_rotation),
            "first_order_boosts_sum_to_zero":True,"finite_controls":responses,
            "exact_cubic_squared_rotation_mixed_coefficient":str(cubic_square_difference),
            "cubic_controls":cubic_controls}


def build():
    points = background_points()
    # A common curved spatial slice embedded in flat spacetime remains flat
    # in the ambient sense, regardless of which of the two apices is used.
    points[SPATIAL_FAR] = points[SPATIAL_FAR]+np.array([.2,0,0,0])
    flat = analyse(edge_lengths(points))
    assert abs(flat["intrinsic_deficit"])>.01
    assert max(abs(a["ambient_polar_rotation"]) for a in flat["choices"].values())<1e-10
    assert max(a["ambient_boost_size"] for a in flat["choices"].values())<1e-10

    curved = analyse(deformed_lengths(.15,1))
    assert abs(curved["intrinsic_deficit"])>.01
    difference = curved["choices"]["future"]["ambient_polar_rotation"]-curved["choices"]["past"]["ambient_polar_rotation"]
    assert abs(difference)>1e-6
    return {"status":"PASS","spatial_tetrahedra":6,"incident_four_simplices":12,
            "flat_bent_control":flat,"curved_length_control":curved,
            "curved_future_minus_past_rotation":difference,
            "future_only_perturbation":future_only_path_coefficient()}


if __name__ == "__main__":
    print(json.dumps(build(),indent=2))
