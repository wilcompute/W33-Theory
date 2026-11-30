"""Full magnetic normal transfer and a lowest-Landau projection audit."""
import json

import numpy as np
from scipy.integrate import quad
import sympy as sp

from toe_20261130_fcc_normal_quantum_gluing import coherent, distance, heat, projection


def continuum_density(time):
    # Integer charge reduces the Plancherel weight to p*tanh(pi*p).
    # Subtract the exponentially localized difference from its flat UV limit.
    correction = quad(lambda p: 2*p*np.exp(-time*p*p-2*np.pi*p)/(1+np.exp(-2*np.pi*p)),
                      0,16,epsabs=1e-12)[0]
    return (1/(2*time)-correction)/(2*np.pi)


def magnetic_diagonal(time,m,continuum):
    tail = np.exp(-time*(m*m+.25))*continuum
    labels = np.arange(m)
    masses = (2*labels+1)*m-labels*(labels+1)
    density = (m-labels-.5)/(2*np.pi)
    discrete = np.sum(density*np.exp(-time*masses))
    return discrete+tail


def magnetic_radial(time,dist,charge):
    # The Chebyshev factor is cosh(2*b*acosh(cosh(s/2)/cosh(r/2))).
    m = abs(charge)
    nodes,weights = np.polynomial.legendre.leggauss(96)
    end = 2*m*time+14*np.sqrt(time)
    v = end*(nodes+1)/2
    r = np.asarray(dist)[...,None]
    s = np.hypot(r,v)
    denominator = np.sqrt(2*np.sinh((s+r)/2)*np.sinh(v*v/(2*(s+r))))
    chebyshev_arg = np.maximum(1,np.cosh(s/2)/np.cosh(r/2))
    field = np.cosh(2*m*np.arccosh(chebyshev_arg))
    integrand = v*np.exp(-s*s/(4*time)-time*(m*m+.25))*field/denominator
    return np.sqrt(2)/(4*np.pi*time)**1.5 * (integrand@weights)*end/2


def magnetic_kernel(time,z,w,charge):
    overlap = coherent(z,w,charge)
    return magnetic_radial(time,distance(z,w),charge)*overlap/abs(overlap)


def validate_off_diagonal():
    diagonal_errors = []
    for time in (.12,.32,.7):
        cont = continuum_density(time)
        for m in range(5):
            expected = magnetic_diagonal(time,m,cont)
            diagonal_errors.append(abs(float(magnetic_radial(time,0,m))-expected))
        assert abs(magnetic_diagonal(time,0,cont)-heat(time,0))<1e-10
    assert max(diagonal_errors)<1e-10
    nodes,weights = np.polynomial.legendre.leggauss(52)
    radial = (nodes+1)/2
    angle = 2*np.pi*np.arange(72)/72
    points = np.sqrt(radial[:,None])*np.exp(1j*angle[None,:])
    measure = (2*np.pi/72)*weights[:,None]/(1-radial[:,None])**2
    p,q = .23+.19j,-.32+.11j
    errors = []
    for m in (0,1,-2,3):
        first = magnetic_kernel(.18,p,points,m)
        second = magnetic_kernel(.27,points,q,m)
        expected = magnetic_kernel(.45,p,q,m)
        errors.append(float(abs(np.sum(measure*first*second)-expected)))
    assert max(errors)<1e-8
    # Magnetic excited modes change the radial amplitude, while the finite
    # polygon phase still agrees with the coherent overlap on each link.
    vertices = .35*np.exp(2j*np.pi*np.arange(6)/6)
    following = np.roll(vertices,-1)
    full = np.prod(magnetic_kernel(.28,vertices,following,2))
    low = np.prod(coherent(vertices,following,2))
    assert abs(np.angle(full/low))<1e-12
    return {"maximum_spectral_diagonal_error":max(diagonal_errors),
            "maximum_off_diagonal_gluing_error":max(errors),
            "six_link_full_transfer_phase":float(np.angle(full)),
            "six_link_ground_phase":float(np.angle(low))}


def projection_audit():
    controls = []
    for m in range(1,5):
        delta = .25 if m==1 else 2*m-2
        rows = []
        for time in (.125,1,4,12):
            diag = magnetic_diagonal(time,m,continuum_density(time))
            ground = (2*m-1)/(4*np.pi)*np.exp(-time*m)
            rows.append({"time":time,"local_ground_fraction":float(ground/diag),
                         "relative_operator_norm_error":float(np.exp(-time*delta))})
        controls.append({"charge":m,"spectral_separation":delta,"time_for_one_percent_operator_error":
                         float(np.log(100)/delta),"controls":rows})
    return {"per_charge":controls,
            "global_error_exponent_with_exact_neutral_and_unit_rotor":1.5}


def heat_trace_scaling():
    entries = []
    expected = 5/np.sqrt(2*np.pi)
    for time in (.01,.0025,.000625,.00015625,.0000390625):
        cont = continuum_density(time)
        scalar = magnetic_diagonal(time,0,cont)
        full,projected = scalar,scalar
        for m in range(1,int(np.ceil(np.sqrt(80/time)))+1):
            rotor = 2*np.exp(-time*m*m/2)
            full += rotor*magnetic_diagonal(time,m,cont)
            projected += rotor*(2*m-1)/(4*np.pi)*np.exp(-time*m)
        ratio = full*4*np.pi*time**1.5/np.sqrt(2*np.pi)
        entries.append({"time":time,"full_density":float(full),"projected_density":float(projected),
                        "full_density_ratio_to_UV_limit":float(ratio),
                        "full_first_heat_coefficient_estimate":float((ratio-1)/time),
                        "projected_density_ratio_to_UV_limit":float(projected*4*np.pi*time/5),
                        "retained_fraction_divided_by_sqrt_time":float(projected/full/np.sqrt(time))})
    assert abs(entries[-1]["retained_fraction_divided_by_sqrt_time"]/expected-1)<.012
    assert abs(entries[-1]["full_first_heat_coefficient_estimate"]+.5)<1e-4
    return {"entries":entries,"asymptotic_retained_fraction_coefficient":float(expected)}


def bundle_scalar_curvature():
    x,y,chi = sp.symbols("x y chi")
    inertia = sp.symbols("I",positive=True)
    coordinates = (x,y,chi)
    # Upper-half-plane metric with curvature-one connection dx/y.
    g = sp.diag(y**-2,y**-2,0)
    connection = sp.Matrix([1/y,0,1])
    g += 2*inertia*connection*connection.T
    inverse = g.inv()
    christoffel = [[[sp.simplify(sum(inverse[k,d]*(
        sp.diff(g[d,j],coordinates[i])+sp.diff(g[d,i],coordinates[j])-sp.diff(g[i,j],coordinates[d]))
        for d in range(3))/2) for j in range(3)] for i in range(3)] for k in range(3)]
    ricci = sp.zeros(3)
    for i in range(3):
        for j in range(3):
            ricci[i,j] = sp.simplify(sum(
                sp.diff(christoffel[k][i][j],coordinates[k])-sp.diff(christoffel[k][i][k],coordinates[j])
                +sum(christoffel[k][k][l]*christoffel[l][i][j]-christoffel[k][j][l]*christoffel[l][i][k]
                     for l in range(3)) for k in range(3)))
    scalar = sp.simplify(sp.trace(inverse*ricci))
    assert scalar == -2-inertia
    assert sp.simplify(g.det()) == 2*inertia/y**4
    return {"scalar_curvature":str(scalar),
            "first_heat_coefficient_at_unit_inertia":str(scalar.subs(inertia,1)/6)}


if __name__ == "__main__":
    print(json.dumps({"status":"PASS","full_kernel":validate_off_diagonal(),
                      "projection":projection_audit(),"heat_trace":heat_trace_scaling(),
                      "bundle_geometry":bundle_scalar_curvature()},indent=2))
