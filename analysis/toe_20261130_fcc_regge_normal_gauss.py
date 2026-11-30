"""Normal-displacement obstruction and the Gauss correction for a flat FCC slab."""
from itertools import product
import json

import numpy as np
import sympy as sp

from toe_20261130_fcc_lorentzian_regge import SPATIAL_METRIC, STEPS, metric_compatibility_row
from toe_20261130_fcc_regge_nyquist import cell_closure


CORNERS = tuple(product((0,1),repeat=3))
FAN = ((0,1,2),(0,2,1),(2,0,1),(2,1,0),(1,2,0),(1,0,2))
FCC_FRAME = np.array([[0,1,1],[1,0,1],[1,1,0]],dtype=float)
ETA = np.diag([-1.0,1.0,1.0,1.0])


def chain(order):
    vertices = [(0,0,0)]
    for axis in order:
        vertex = list(vertices[-1])
        vertex[axis] += 1
        vertices.append(tuple(vertex))
    return vertices


def edge_length_reconstruction(form):
    """Recover the upper heights modulo affine terms from first-order lengths."""
    intrinsic_edges = [(v,w) for v in CORNERS for w in CORNERS
                       if v != w and all(x<=y for x,y in zip(v,w))]
    lengths = sp.zeros(len(intrinsic_edges),24)
    for edge,(v,w) in enumerate(intrinsic_edges):
        tangent = 2*sp.Matrix([[y-x for x,y in zip(v,w)]])*SPATIAL_METRIC
        i,j = 3*CORNERS.index(v),3*CORNERS.index(w)
        lengths[edge,i:i+3], lengths[edge,j:j+3] = -tangent,tangent
    _, independent = lengths.rref()
    square_columns = lengths[:,list(independent)]
    _, rows = square_columns.T.rref()
    reconstruction = sp.zeros(24,len(intrinsic_edges))
    inverse = square_columns[list(rows),:].inv()
    for i,coordinate in enumerate(independent):
        for j,edge in enumerate(rows):
            reconstruction[coordinate,edge] = inverse[i,j]
    assert lengths*reconstruction*lengths == lengths

    # Each bridge joins the lower cell's minimal corner to one upper corner.
    anchor = 2*sp.Matrix(CORNERS)*SPATIAL_METRIC
    bridges = sp.zeros(8,24)
    for i in range(8):
        bridges[i,3*i:3*i+3] = anchor[i,:]
    error_from_tangents = bridges*(reconstruction*lengths-sp.eye(24))
    assert (form*error_from_tangents).is_zero_matrix
    assert (form*anchor).is_zero_matrix and (form*sp.ones(8,1)).is_zero_matrix

    tau = sp.Integer(5)
    upper_shift = sp.Matrix([i*i%7-3 for i in range(24)])/11
    lower_anchor_shift = sp.Matrix([2,-5,3])/13
    height = sp.Matrix([2,-3,4,5,-2,6,-1,3])/7
    lower_height = -sp.Rational(2,9)
    observed_spatial = lengths*upper_shift
    observed_bridges = bridges*upper_shift-anchor*lower_anchor_shift-2*tau*(height-lower_height*sp.ones(8,1))
    recovered = (bridges*reconstruction*observed_spatial-observed_bridges)/(2*tau)
    assert recovered != height and (form*(recovered-height)).is_zero_matrix
    assert (recovered.T*form*recovered)[0] == (height.T*form*height)[0]
    return {"upper_spatial_edges":len(intrinsic_edges),"upper_spatial_rank":len(independent),
            "cross_layer_bridge_edges":len(CORNERS),"height_form_exact_from_first_order_lengths":True,
            "upper_tangential_and_lower_anchor_motion_cancel_modulo_affine_heights":True}


def normal_height_identity():
    q = sp.symbols("q1:4")
    heights = dict(zip(CORNERS,sp.symbols("f0:8")))
    stencil = metric_compatibility_row(q)
    defect = sp.S.Zero
    periodic_transfer = sp.S.Zero
    for edge,step in enumerate(STEPS):
        if step[0] or not stencil[edge]:
            continue
        phase = sp.prod(z**s for z,s in zip(q,step[1:]))
        periodic_transfer += stencil[edge].subs(dict.fromkeys(q,1))*(2-phase-1/phase)
        for start,weight in sp.Poly(stencil[edge],*q).terms():
            end = tuple(x+y for x,y in zip(start,step[1:]))
            defect += weight*(heights[end]-heights[start])**2
    defect = sp.expand(defect)
    real_gradient = []
    for order in FAN:
        vertices = chain(order)
        frame = sp.Matrix(vertices[1:]).T
        real_gradient.append(SPATIAL_METRIC.inv()*frame.T.inv() *
                             sp.Matrix([heights[v]-heights[vertices[0]] for v in vertices[1:]]))
    body = sp.ones(3,1)
    area = sp.expand(sum(sp.Matrix.hstack(body,a,b).det()
                         for a,b in zip(real_gradient,real_gradient[1:]+real_gradient[:1]))/2)
    assert area == 3*defect
    product_forward = sp.prod(1-z for z in q)
    product_reverse = sp.prod(1-1/z for z in q)
    assert sp.cancel(periodic_transfer-product_forward-product_reverse) == 0

    variables = list(heights.values())
    form = sp.hessian(defect,variables)/2
    x = sp.symbols("x")
    assert sp.factor(form.charpoly(x).as_expr()) == x**4*(x-2)*(x-1)**2*(x+2)
    affine = sp.Matrix([[1,*v] for v in CORNERS])
    assert (form*affine).is_zero_matrix and affine.rank() == 4
    U,V,W,T = sp.symbols("U V W T")
    substitution = {f:U*i*j+V*i*k+W*j*k+T*i*j*k for (i,j,k),f in heights.items()}
    mixed = sp.expand(defect.subs(substitution))
    assert sp.expand(mixed+T**2/2+T*(U+V+W)+U*V+U*W+V*W) == 0
    witness = sp.expand(defect.subs({f:int(v==(1,1,1)) for v,f in heights.items()}))
    assert witness == -sp.Rational(1,2)
    checkerboard = defect.subs({f:(-1)**sum(v) for v,f in heights.items()})
    assert checkerboard == 16
    coefficient = sp.sqrt(3)*witness
    return {"height_form_rank":form.rank(),"height_form_inertia_positive_negative_zero":[3,1,4],
            "affine_height_directions_in_kernel":4,"mixed_height_form":str(mixed),
            "one_corner_intrinsic_deficit_coefficient":str(coefficient),
            "adjacent_slice_intrinsic_deficit_difference_squared_coefficient":str(coefficient**2),
            "periodic_checkerboard_intrinsic_deficit_coefficient":str(sp.sqrt(3)*checkerboard),
            "normal_gradient_polygon_matches_all_height_coefficients":True,
            "unanchored_edge_length_reconstruction":edge_length_reconstruction(form)}


def embedded_star(points, diagonal_squared_shift=0.0):
    """Return intrinsic deficit and oriented area of the normal polygon in H²."""
    body = points[(1,1,1)]-points[(0,0,0)]
    axis = body/np.sqrt(body@ETA@body)
    barycentric = np.vstack([-np.ones(3),np.eye(3)])
    deficit = 2*np.pi
    normals = []
    for order in FAN:
        vertices = chain(order)
        edges = np.column_stack([points[v]-points[vertices[0]] for v in vertices[1:]])
        gram = edges.T@ETA@edges
        # An independent intrinsic probe. Keep the normals of the flat
        # reference fixed while varying only the squared (0,3) edge length.
        gram[:,2] += diagonal_squared_shift/2
        gram[2,:] += diagonal_squared_shift/2
        assert np.linalg.eigvalsh(gram)[0]>0
        Q = barycentric@np.linalg.inv(gram)@barycentric.T
        cosine = -Q[1,2]/np.sqrt(Q[1,1]*Q[2,2])
        deficit -= np.arccos(np.clip(cosine,-1,1))
        grad = np.linalg.solve(edges[1:,:].T,edges[0,:])
        normal = np.r_[1,grad]
        normal /= np.sqrt(-normal@ETA@normal)
        assert abs(normal@ETA@axis)<1e-12
        normals.append(normal)
    area = 0.0
    for one,two in zip(normals[1:-1],normals[2:]):
        zero = normals[0]
        orientation = np.linalg.det(np.column_stack([zero,axis,one,two]))
        denominator = 1-zero@ETA@one-zero@ETA@two-one@ETA@two
        area += 2*np.arctan2(orientation,denominator)
    return float(deficit),float(area)


def cubic_cross_control():
    records = []
    for step in (.02,.01,.005):
        def test(height,diagonal):
            points = {v:np.r_[height*int(v==(1,1,1)),FCC_FRAME@v] for v in CORNERS}
            deficit,area = embedded_star(points,diagonal)
            return np.array([deficit**2,(deficit-area)**2])

        # Center the derivative in the independent intrinsic perturbation
        # and remove the contribution already present at height zero.
        cross = (test(step,step)-test(0,step)-test(step,-step)+test(0,-step))/(2*step**3)
        records.append({"step":step,"intrinsic_only_cross_coefficient":float(cross[0]),
                        "gauss_subtracted_cross_coefficient":float(cross[1])})
    assert abs(records[-1]["intrinsic_only_cross_coefficient"]-3)<.005
    assert abs(records[-1]["gauss_subtracted_cross_coefficient"])<.005
    return records


def finite_controls():
    boost = np.array([[1.25,.75,0,0],[.75,1.25,0,0],[0,0,1,0],[0,0,0,1]])
    assert np.array_equal(boost.T@ETA@boost,ETA)
    samples = []
    rng = np.random.default_rng(303)
    for height_scale in (.025,.05,.2,.4):
        points = {v:np.r_[height_scale*int(v==(1,1,1)),FCC_FRAME@v] for v in CORNERS}
        deficit,area = embedded_star(points)
        assert abs(deficit-area)<1e-12 and deficit<0
        samples.append({"height":height_scale,"intrinsic_deficit":deficit,
                        "normal_polygon_area":area,"difference":deficit-area})
    assert abs(samples[0]["intrinsic_deficit"]/.025**2+np.sqrt(3)/2)<2e-4
    errors = []
    for _ in range(20):
        points = {v:np.r_[rng.normal(0,.09),FCC_FRAME@v+rng.normal(0,.03,size=3)] for v in CORNERS}
        deficit,area = embedded_star(points)
        boosted_deficit,boosted_area = embedded_star({v:boost@p for v,p in points.items()})
        errors.append(max(abs(deficit-area),abs(boosted_deficit-boosted_area),
                          abs(deficit-boosted_deficit),abs(area-boosted_area)))
    assert max(errors)<1e-12
    # With an undeformed reference layer at time zero, signed vertical edge
    # lengths reconstruct all heights exactly for a pure normal deformation.
    tau = 3
    heights = {v:rng.normal(0,.12) for v in CORNERS}
    time_edges = {v:-(tau+h)**2 for v,h in heights.items()}
    native = {v:np.r_[h,FCC_FRAME@v] for v,h in heights.items()}
    recovered = {v:np.r_[np.sqrt(-time_edges[v])-tau,FCC_FRAME@v] for v in CORNERS}
    native_deficit,_ = embedded_star(native)
    _,recovered_area = embedded_star(recovered)
    edge_reconstruction_error = abs(native_deficit-recovered_area)
    assert edge_reconstruction_error<1e-12
    return {"one_corner":samples,"generic_flat_embedded_fans":len(errors),
            "maximum_gauss_or_boost_error":max(errors),
            "anchored_time_edge_reconstruction_error":edge_reconstruction_error}


if __name__ == "__main__":
    closure = cell_closure()
    assert closure["body_diagonal_deficit_derivative_in_units_of_C"] == "-sqrt(3)"
    print(json.dumps({"status":"PASS","symbolic_normal_variation":normal_height_identity(),
                      "finite_gauss_controls":finite_controls(),"cubic_cross_control":cubic_cross_control()},indent=2))
