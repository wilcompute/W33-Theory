"""Compare a Lorentz group midpoint with two-sided curvature squares."""
import json

import numpy as np
from scipy.linalg import sqrtm
from scipy.special import ive
import sympy as sp

from toe_20261130_fcc_regge_curved_gauss import (
    APEX, ETA, SPATIAL_FAR, UNIT_TIME, canonical_boost, comparison,
    deformed_lengths, frame, rotation_angle, spatial_tets,
)


def transports(lengths):
    tets = spatial_tets()
    loops = {}
    for side,apex in APEX.items():
        frames = [frame(tet,apex,lengths) for tet in tets]
        total = np.eye(4)
        for i,tet in enumerate(tets):
            j = (i+1)%len(tets)
            triangle = tuple(sorted(set(tet)&set(tets[j])))
            total = comparison(frames[i],frames[j],triangle,apex)@total
        loops[side] = total
    axis = frames[0][SPATIAL_FAR][1:]
    return loops["past"],loops["future"],axis/np.linalg.norm(axis)


def angle(transport,axis):
    pure_rotation = np.linalg.solve(canonical_boost(transport@UNIT_TIME),transport)
    return rotation_angle(pure_rotation,axis)


def midpoint(first,second):
    relative = np.linalg.solve(first,second)
    square_root = sqrtm(relative)
    assert np.max(abs(np.imag(square_root)))<1e-10
    return first@np.real(square_root)


def compare(diagonal,scale):
    first,second,axis = transports(deformed_lengths(diagonal,scale))
    middle = midpoint(first,second)
    assert np.max(abs(middle-midpoint(second,first)))<1e-10
    assert np.max(abs(middle.T@ETA@middle-ETA))<1e-10
    assert abs(np.linalg.det(middle)-1)<1e-10
    assert np.max(abs(middle@np.r_[0,axis]-np.r_[0,axis]))<1e-10

    chi,psi = angle(first,axis),angle(second,axis)
    actual = angle(middle,axis)
    norm_chi,norm_psi = [np.sqrt((u[0,0]+1)/2) for u in (first,second)]
    relative_weight = (norm_psi-norm_chi)/(norm_psi+norm_chi)
    angular_mean = (chi+psi)/2
    predicted = angular_mean+2*np.arctan(relative_weight*np.tan((psi-chi)/4))
    assert abs(predicted-actual)<1e-10
    squares_mean = (chi**2+psi**2)/2
    return {"past_angle":chi,"future_angle":psi,"group_midpoint_angle":actual,
            "arithmetic_angle_mean":angular_mean,"spin_lift_formula_error":float(predicted-actual),
            "mean_squares_minus_midpoint_square":float(squares_mean-actual**2),
            "midpoint_minus_angle_mean":float(actual-angular_mean)}


def boundary_reflection_control():
    # The angles vary with the future apex while the spatial interface stays fixed.
    angles = np.array([compare(.15,s)["future_angle"] for s in (0.,.5,1.,1.5)])
    average = (angles[:,None]+angles[None,:])/2
    difference = (angles[:,None]-angles[None,:])/2
    unpenalized = np.exp(-average**2)
    products = np.exp(-average**2-difference**2)
    positive = np.exp(-average**2-1.5*difference**2)
    diagonal = np.exp(-angles**2/2)
    assert np.allclose(products,np.outer(diagonal,diagonal),rtol=0,atol=1e-14)
    assert np.linalg.eigvalsh(unpenalized)[0] < -1e-6
    assert np.linalg.eigvalsh(positive)[0] > -1e-12

    # Compact periodic variant, with Fourier coefficients I_n(kappa)>=0.
    compact = np.exp(np.cos(2*difference))
    assert np.linalg.eigvalsh(compact)[0] > -1e-12
    x,y,r,s = sp.symbols("x y r s",real=True)
    # Ratio of the off-diagonal square to the product of the diagonal entries.
    log_ratio = sp.expand(-r*(x+y)**2/2-s*(x-y)**2/2+r*(x**2+y**2))
    assert sp.factor(log_ratio) == (r-s)*(x-y)**2/2
    return {"angles_at_fixed_spatial_interface":angles.tolist(),
            "mean_only_kernel_minimum_eigenvalue":float(np.linalg.eigvalsh(unpenalized)[0]),
            "mean_square_threshold_kernel_rank":1,
            "penalized_kernel_minimum_eigenvalue":float(np.linalg.eigvalsh(positive)[0]),
            "compact_difference_kernel_minimum_eigenvalue":float(np.linalg.eigvalsh(compact)[0]),
            "positive_for_all_real_angles_iff_difference_weight_at_least_mean_weight":True}


def lorentz_central_control():
    # In an edge-normal Lorentzian 2+1 space, two adjoint null directions
    # receive opposite real weights from a boost.
    Kx = sp.Matrix([[0,1,0],[1,0,0],[0,0,0]])
    Ky = sp.Matrix([[0,0,1],[0,0,0],[1,0,0]])
    J = sp.Matrix([[0,0,0],[0,0,-1],[0,1,0]])
    light = [J+Ky,J-Ky]
    assert Kx*light[0]-light[0]*Kx == -light[0]
    assert Kx*light[1]-light[1]*Kx == light[1]
    assert J*Ky-Ky*J == -Kx

    # A bounded class function of the vector trace can pass all two-point
    # modulus tests and still fail a three-point reflection Gram test.
    h = sp.symbols("h",real=True)
    f = sp.exp(-(2*sp.cos(h)-2)**2)
    three = sp.series(6-8*f+2*f.subs(h,2*h),h,0,6)
    assert three.removeO() == -24*h**4
    phases = np.array([-.1,0,.1])
    gram = np.exp(-(2*np.cos(phases[:,None]-phases[None,:])-2)**2)
    coefficients = np.array([1,-2,1])
    witness = float(coefficients@gram@coefficients)
    assert witness < 0

    # Compact, normal-relative alternative. Choose moment of inertia one
    # and time step 1/kappa for the heat-kernel limit.
    rotor = []
    for kappa in (4,16,64,256):
        gaps = -kappa*np.log(ive(np.arange(1,4),kappa)/ive(0,kappa))
        rotor.append({"kappa":kappa,"normalized_transfer_energy_gaps":gaps.tolist()})
    assert max(abs(gaps-np.array([.5,2.,4.5])))<.01
    return {"Lorentz_adjoint_boost_weights":[-1,1],"trace_squared_three_point_leading_term":"-24*h**4",
            "trace_squared_three_point_value":witness,"compact_SO2_rotor_controls":rotor}


def build():
    finite = compare(.15,1)
    generic = []
    flat_spatial = []
    coefficient = (7907*sp.sqrt(3)/2000000)**2/4
    for epsilon in (.5,.25,.125):
        fixture = compare(.15*epsilon,epsilon)
        generic.append({"amplitude":epsilon,
                        "midpoint_minus_angle_mean_over_amplitude_fourth":
                            fixture["midpoint_minus_angle_mean"]/epsilon**4,
                        "mean_squares_minus_midpoint_square_over_amplitude_fourth":
                            fixture["mean_squares_minus_midpoint_square"]/epsilon**4})
        pure = compare(0,epsilon)
        flat_spatial.append({"amplitude":epsilon,
                             "mean_squares_minus_midpoint_square_over_amplitude_fourth":
                                 pure["mean_squares_minus_midpoint_square"]/epsilon**4})
    assert abs(flat_spatial[-1]["mean_squares_minus_midpoint_square_over_amplitude_fourth"]
               /float(coefficient)-1)<.01
    assert max(abs(row["midpoint_minus_angle_mean_over_amplitude_fourth"]) for row in generic)<1e-3
    assert abs(finite["midpoint_minus_angle_mean"])>1e-8
    return {"status":"PASS","curved_control":finite,"mixed_scaling_controls":generic,
            "pure_future_curvature_controls":flat_spatial,
            "exact_quartic_square_difference_coefficient":str(coefficient),
            "scalar_boundary_reflection_test":boundary_reflection_control(),
            "Lorentz_central_reflection_control":lorentz_central_control()}


if __name__ == "__main__":
    print(json.dumps(build(),indent=2))
