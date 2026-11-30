"""A positive, Lorentz-covariant transfer on the FCC normal and rotation data."""
import json

import numpy as np
from scipy.integrate import quad
from scipy.linalg import null_space
import sympy as sp

from toe_20261130_fcc_regge_normal_gauss import CORNERS, ETA, FAN, FCC_FRAME, chain, embedded_star


def coherent(first,second,charge):
    power = 2*abs(charge)
    normalized_numerator = np.sqrt((1-abs(first)**2)*(1-abs(second)**2))
    value = (normalized_numerator/(1-np.conj(first)*second))**power
    return np.conj(value) if charge<0 else value


def projection(first,second,charge):
    assert charge
    return (2*abs(charge)-1)*coherent(first,second,charge)/(4*np.pi)


def distance(first,second):
    return 2*np.arctanh(abs(first-second)/abs(1-np.conj(first)*second))


def heat(time,dist):
    def integrand(v):
        x = np.hypot(dist,v)
        # x-dist=v²/(x+dist) also gives the correct finite limit at v=0.
        denominator = np.sqrt(2*np.sinh((x+dist)/2)*np.sinh(v*v/(2*(x+dist))))
        return v*np.exp(-x*x/(4*time))/denominator

    return (np.sqrt(2)*np.exp(-time/4)/(4*np.pi*time)**1.5 *
            quad(integrand,0,20,epsabs=2e-13,epsrel=2e-12)[0])


def assembled(time,normals,angles,max_charge):
    rows = normals[:,None]
    columns = normals[None,:]
    matrix = np.vectorize(lambda r:heat(time,r))(distance(rows,columns)).astype(complex)
    for charge in range(1,max_charge+1):
        rotation = np.exp(1j*charge*(angles[None,:]-angles[:,None]))
        term = np.exp(-time*(charge**2/2+charge))*rotation*projection(rows,columns,charge)
        matrix += term+term.conj()
    return matrix


def covariance_and_gluing():
    normals = np.array([0,.21+.15j,-.35+.12j,.4j,.23-.43j,-.08-.22j])
    angles = np.array([.2,-.3,.4,1.2,-.8,.1])
    time = .41
    first = assembled(time,normals,angles,8)
    rapidity,rotation = .8,.63
    a = np.cosh(rapidity/2)*np.exp(1j*rotation/2)
    b = np.sinh(rapidity/2)*np.exp(-1j*.12)
    factor = np.conj(b)*normals+np.conj(a)
    transformed = (a*normals+b)/factor
    transformed_angles = angles-2*np.angle(factor)
    other = assembled(time,transformed,transformed_angles,8)
    invariance_error = float(np.max(abs(first-other)))
    assert invariance_error<1e-11 and np.linalg.eigvalsh(first)[0]>0

    nodes,weights = np.polynomial.legendre.leggauss(72)
    radius_squared = (nodes+1)/2
    azimuths = 2*np.pi*np.arange(96)/96
    integration_points = np.sqrt(radius_squared[:,None])*np.exp(1j*azimuths[None,:])
    area_weights = (2*np.pi/96)*weights[:,None]/(1-radius_squared[:,None])**2
    p,q = normals[1:3]
    projection_errors = []
    for charge in (-3,-1,1,2,4):
        interior = projection(p,integration_points,charge)*projection(integration_points,q,charge)
        projection_errors.append(float(abs(np.sum(area_weights*interior)-projection(p,q,charge))))
    assert max(projection_errors)<1e-11

    # Radial scalar sector. The exponential tails at r>14 are negligible
    # for these two diffusion times, as is the inner heat integral tail.
    t1,t2 = .24,.41
    heat_mass = quad(lambda r:2*np.pi*np.sinh(r)*heat(t2,r),0,14,epsabs=1e-10)[0]
    heat_product = quad(lambda r:2*np.pi*np.sinh(r)*heat(t1,r)*heat(t2,r),0,14,epsabs=1e-10)[0]
    heat_gluing_error = abs(heat_product-heat(t1+t2,0))
    assert abs(heat_mass-1)<1e-10 and heat_gluing_error<1e-10
    return {"Lorentz_covariance_error":invariance_error,
            "finite_sample_minimum_kernel_eigenvalue":float(np.linalg.eigvalsh(first)[0]),
            "maximum_charged_projection_gluing_error":max(projection_errors),
            "scalar_heat_mass":heat_mass,"scalar_heat_gluing_error":heat_gluing_error}


def disk_polygon(points):
    body = points[(1,1,1)]-points[(0,0,0)]
    body /= np.sqrt(body@ETA@body)
    normals = []
    for order in FAN:
        vertices = chain(order)
        edges = np.column_stack([points[v]-points[vertices[0]] for v in vertices[1:]])
        gradient = np.linalg.solve(edges[1:].T,edges[0])
        normal = np.r_[1.,gradient]
        normals.append(normal/np.sqrt(-normal@ETA@normal))
    base = normals[0]
    frame = null_space(np.vstack([base@ETA,body@ETA]))
    basis = frame@np.linalg.inv(np.linalg.cholesky(frame.T@ETA@frame).T)
    if np.linalg.det(np.column_stack([base,body,basis]))<0:
        basis[:,1] *= -1
    disk_coordinates = []
    for normal in normals:
        a,b = normal@ETA@basis
        disk_coordinates.append((a+1j*b)/(1-normal@ETA@base))
    return np.array(disk_coordinates)


def geometry_and_attenuation():
    rng = np.random.default_rng(3471)
    area_errors = []
    triangle_witness = []
    for _ in range(20):
        points = {v:np.r_[rng.normal(0,.12),FCC_FRAME@v+rng.normal(0,.03,size=3)] for v in CORNERS}
        deficit,_ = embedded_star(points)
        disk = disk_polygon(points)
        for charge in (1,-2,3):
            target = np.roll(disk,-1)
            overlaps = coherent(disk,target,charge)
            loop = np.prod(overlaps)
            error = abs(np.angle(loop*np.exp(-1j*charge*deficit)))
            attenuation_error = abs(np.log(abs(loop))+
                                    2*abs(charge)*np.log(np.cosh(distance(disk,target)/2)).sum())
            area_errors.append(float(max(error,attenuation_error)))
        samples = disk[[0,2,4]]
        block = coherent(samples[:,None],samples[None,:],1)
        pure_phase = block/abs(block)
        triangle_witness.append(float(np.linalg.eigvalsh(pure_phase)[0]))
    assert max(area_errors)<1e-10
    assert min(triangle_witness)<-1e-4

    regular = []
    for n in (3,6):
        r = .002
        disk = r*np.exp(2j*np.pi*np.arange(n)/n)
        loop = np.prod(coherent(disk,np.roll(disk,-1),1))
        ratio = -np.log(abs(loop))/abs(np.angle(loop))
        assert abs(ratio-np.tan(np.pi/n))<1e-5
        regular.append({"vertices":n,"attenuation_per_deficit":float(ratio),
                        "small_loop_limit":float(np.tan(np.pi/n))})
    return {"embedded_FCC_controls":20,"maximum_phase_or_modulus_error":max(area_errors),
            "minimum_phase_only_Gauss_Gram_eigenvalue":min(triangle_witness),
            "regular_small_loop_controls":regular}


def geodesic_refinement_and_rotor():
    disk = .3*np.exp(2j*np.pi*np.arange(6)/6)
    initial = np.prod(coherent(disk,np.roll(disk,-1),1))
    records = []
    for n in (1,2,4,8,16):
        refined = []
        for first,second in zip(disk,np.roll(disk,-1)):
            move = (second-first)/(1-np.conj(first)*second)
            fraction = np.tanh(np.arange(n)*np.arctanh(abs(move))/n)/abs(move)
            refined.extend((first+move*fraction)/(1+np.conj(first)*move*fraction))
        refined = np.array(refined)
        next_vertex = np.roll(refined,-1)
        overlaps = np.prod(coherent(refined,next_vertex,1))
        assert abs(np.angle(overlaps/initial))<1e-12
        damping = float(-np.log(abs(overlaps)))
        prediction = float(2*np.log(np.cosh(distance(refined,next_vertex)/2)).sum())
        assert abs(damping-prediction)<1e-12
        records.append({"subdivisions_per_edge":n,"fixed_path_damping":damping})
    assert records[-1]["fixed_path_damping"]<records[0]["fixed_path_damping"]/15

    # The normalized path factor of charge m is a rotation, with modulus
    # exp(-|m|*damping). Combined with the rotor it gives heat times Poisson
    # Fourier multipliers, which compose additively in both parameters.
    charges = np.arange(-20,21)
    theta = np.array([.01,.4,.9,1.7,3.1,4.8])
    gamma = records[0]["fixed_path_damping"]
    eigenvalues = np.exp(-.25*charges**2/2-gamma*abs(charges))
    split = np.exp(-.10*charges**2/2-.3*gamma*abs(charges))*np.exp(-.15*charges**2/2-.7*gamma*abs(charges))
    assert np.max(abs(split-eigenvalues))<1e-14
    basis = np.exp(1j*theta[:,None]*charges[None,:])
    gram = (basis*eigenvalues)@basis.conj().T
    assert np.linalg.eigvalsh(gram)[0]>0

    # On a rough geometric walk, d² has nonvanishing quadratic variation.
    # The squared radii of isotropic Gaussian tangent increments are chi-square.
    rng = np.random.default_rng(211)
    diffusivity = .7
    rough = []
    for n in (8,32,128,512):
        radii = np.sqrt(2*diffusivity*rng.chisquare(2,size=(3000,n))/n)
        values = 2*np.log(np.cosh(radii/2)).sum(axis=1)
        rough.append({"steps":n,"mean_damping":float(values.mean()),"standard_deviation":float(values.std())})
    assert abs(rough[-1]["mean_damping"]-diffusivity)<.01
    return {"smooth_subdivision":records,"compact_heat_poisson_minimum_Gram_eigenvalue":float(np.linalg.eigvalsh(gram)[0]),
            "rough_path_unit_time_expected_limit":diffusivity,"rough_path_controls":rough}


def lowest_landau_level():
    z,w = sp.symbols("z w")
    charge = sp.symbols("m",integer=True,positive=True)
    power = sp.symbols("n",integer=True,nonnegative=True)
    denominator = 1-z*w
    section = sp.Function("section")(z,w)

    def Dz(function):
        return sp.diff(function,z)-charge*w*function/denominator

    def Dw(function):
        return sp.diff(function,w)+charge*z*function/denominator

    commutator = sp.expand(Dw(Dz(section))-Dz(Dw(section)))
    assert sp.cancel(commutator+2*charge*section/denominator**2) == 0
    mode = denominator**charge*z**power
    assert sp.simplify(Dw(mode)) == 0
    # The conformal factor is (1-zw)^2/4. With Dw(mode)=0 the
    # covariant Laplacian is given entirely by the commutator.
    eigenvalue = sp.cancel(-denominator**2*(commutator/section)/2)
    assert eigenvalue == charge
    return {"holomorphic_basis":"(1-|z|^2)^m z^n","lowest_magnetic_eigenvalue":"|m|",
            "charged_block_energy_with_unit_rotor":"|m|+m^2/2"}


if __name__ == "__main__":
    print(json.dumps({"status":"PASS","transport":covariance_and_gluing(),
                      "FCC_geometry":geometry_and_attenuation(),
                      "refinement_and_rotor":geodesic_refinement_and_rotor(),
                      "magnetic_normal_hamiltonian":lowest_landau_level()},indent=2))
