"""Independent natural-unit and oscillator-strength checks for Singer Maxwell."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad


def cross_matrix(p):
    x,y,z = p
    return np.array([[0,-z,y],[z,0,-x],[-y,x,0]])


def root(matrix):
    values,modes = np.linalg.eigh(matrix)
    return (modes*np.sqrt(values))@modes.T


def modes(p,electric,magnetic):
    c = cross_matrix(p)
    u = root(electric)
    b = c@u
    poles,polarizations = np.linalg.eigh(b.T@magnetic@b)
    assert poles[1]>0 and abs(poles[0])<1e-12*poles[2]
    omega = np.sqrt(poles[1:])
    amps = b@polarizations[:,1:]/np.sqrt(2*omega)
    moment = (amps*(2*omega))@amps.T
    np.testing.assert_allclose(moment,c@electric@c.T,atol=2e-12)
    return omega,float(np.sum(amps*amps))


def continuum_constitutive():
    u = np.array([[1.4,.22,-.12],[.22,2.1,.31],[-.12,.31,3.7]])
    eta = .74
    perturbation = np.array([[.2,.11,0],[.11,-.3,.021],[0,.021,.4]])
    q = np.random.default_rng(912).normal(size=(140,3))
    matched,detuned = [],[]
    for p in q:
        target = np.sqrt(eta*np.linalg.det(u)*(p@np.linalg.solve(u,p)))
        frequencies,_ = modes(p,u,eta*u)
        np.testing.assert_allclose(frequencies,target,atol=1e-12)
        matched.append(float(abs(frequencies[0]-frequencies[1])/target))
        changed,_ = modes(p,u,eta*u+perturbation)
        detuned.append(float(abs(changed[0]-changed[1])/target))
    return {"directions":len(q),"matched_max_split_relative":max(matched),
            "detuned_min_split_relative":min(detuned),"detuned_max_split_relative":max(detuned),
            "electric_tensor":u.tolist(),"magnetic_proportionality":eta,
            "alpha_in_volume_preserving_optical_coordinates":float(1/(4*np.pi*np.sqrt(eta)))}


def singer():
    data = Path(__file__).resolve().parents[1]/"data/toe_20261206_autonomous_coulomb.json"
    fixtures = json.loads(data.read_text())["rows"]
    output = []
    for src in fixtures:
        n,a = src["N"],np.array(src["axes"])
        signed_k = ((np.arange(n)[:,None]*a+n//2)%n)-n//2
        p = 2*np.sin(np.pi*signed_k/n)
        geometric = np.sum(p*p,axis=1)
        gap_idx = 1+int(np.argmin(geometric[1:]))
        control_gap = float(np.sqrt(geometric[gap_idx]))
        np.testing.assert_allclose(control_gap,src["photonGap"],atol=1e-11)
        anisotropic = np.array([.65,1.2,2.7])
        anisotropic_denominator = np.sum(p*p/anisotropic,axis=1)
        inverse = np.zeros(n)
        inverse[1:] = 1/anisotropic_denominator[1:]
        green = np.fft.ifft(inverse).real
        neighbor = green[0]-green[a]
        foster = neighbor@ (1/anisotropic)
        assert abs(foster-(1-1/n)/2)<1e-12
        # Identify the shortest nontrivial image of the cubic covering lattice
        # by the exact integer relation x+a[1]*y+a[2]*z=0 mod n.
        radius = int(np.ceil(n**(1/3)))+2
        smallest = None
        for y in range(-radius,radius+1):
            for z in range(-radius,radius+1):
                x = int((-(a[1]*y+a[2]*z)+n//2)%n-n//2)
                if x or y or z:
                    row = (x*x+y*y+z*z,x,y,z)
                    if smallest is None or row<smallest:
                        smallest = row
        assert radius**2>smallest[0]
        variants = []
        for charge_stiffness in [.25,1.,4.]:
            amp = charge_stiffness
            e,m = amp*np.eye(3),np.eye(3)/amp
            omega,residue = modes(p[gap_idx],e,m)
            lap = geometric[gap_idx]
            from_spectral = residue*omega[0]/lap
            static_green = np.zeros(n)
            static_green[1:] = amp/geometric[1:]
            static_position = np.fft.ifft(static_green).real
            from_static = (static_position[0]-static_position[a[0]])/src["neighborEnergy"][0]
            np.testing.assert_allclose([from_spectral,from_static],amp,rtol=2e-10)
            np.testing.assert_allclose(omega, control_gap,atol=1e-12)
            variants.append({"electric_energy_scale":amp,"magnetic_energy_scale":1/amp,
                             "spectral_electric_scale":float(from_spectral),
                             "static_electric_scale":float(from_static),"photon_gap":float(omega[0]),
                             "dimensionless_alpha":float(amp/(4*np.pi))})
        output.append({"sites":n,"axes":a.tolist(),"cubic_cover_systole_squared":int(smallest[0]),
                       "shortest_relation":list(map(int,smallest[1:])),
                       "anisotropic_weighted_foster_residual":float(foster-(1-1/n)/2),
                       "fixed_speed_variants":variants})
    return output


def dipole_model():
    # Stable Lorentzian model: one transverse gauge potential A and one
    # neutral polarizable oscillator X, coupled by chi*X*dA/dt.
    c0,m,chi = 1.7,2.,1.3
    epsilon = 1+chi**2/m**2
    output = []
    for q in [1e-4,.001,.01,.03,.1,.3,1.]:
        k = (c0*q)**2
        trace = k+m*m+chi*chi
        high = (trace+np.sqrt(trace*trace-4*k*m*m))/2
        low = k*m*m/high
        x = np.array([low,high])
        w = np.sqrt(x)
        z = np.array([m*m-low,high-m*m])/(high-low)
        electric = .5*w*z
        displacement = .5*k*k*z/w**3
        assert np.all(z>0)
        np.testing.assert_allclose(np.sum(z/x),1/k,rtol=1e-12)
        np.testing.assert_allclose(np.sum(w*displacement),k/2,rtol=1e-12)
        np.testing.assert_allclose(np.sum(z),1,atol=1e-12)
        output.append({"momentum":q,"low_phase_speed":float(w[0]/q),
                       "heavy_frequency":float(w[1]),"heavy_bare_electric_weight":float(electric[1]),
                       "heavy_displacement_weight":float(displacement[1]),
                       "naive_charge_from_equal_time_bare_electric":float(q/(2*sum(electric)))})
    np.testing.assert_allclose(output[0]["low_phase_speed"],c0/np.sqrt(epsilon),rtol=1e-8)
    np.testing.assert_allclose(output[0]["heavy_bare_electric_weight"],chi**2/(2*np.hypot(m,chi)),rtol=1e-8)
    np.testing.assert_allclose(output[1]["heavy_displacement_weight"]/
                               output[0]["heavy_displacement_weight"],1e4,rtol=1e-6)
    return {"static_coulomb_screening":1/epsilon,"expected_low_speed":c0/np.sqrt(epsilon),
            "rows":output}


def gradient_cosmology():
    """Separate the background expansion from the optical curvature."""
    rows = []
    for fraction in [.05,.2]:
        root_curvature = np.sqrt(fraction)
        ratio = np.sqrt(fraction/(1-fraction))
        for z in [.5,1.,2.]:
            expansion = lambda x: np.sqrt(1-fraction+fraction*(1+x)**2)
            distance = (np.arcsinh(ratio*(1+z))-np.arcsinh(ratio))/root_curvature
            np.testing.assert_allclose(distance,quad(lambda x:1/expansion(x),0,z)[0],atol=1e-12)
            open_distance = np.sinh(root_curvature*distance)/root_curvature
            open_distance_derivative = np.cosh(root_curvature*distance)/expansion(z)
            inferred_curvature = ((expansion(z)*open_distance_derivative)**2-1)/open_distance**2
            np.testing.assert_allclose(inferred_curvature,fraction,atol=1e-12)
            rows.append({"gradient_fraction":fraction,"redshift":z,"expansion_over_hubble":expansion(z),
                         "flat_gradient_distance":distance,"open_vacuum_distance":open_distance,
                         "relative_distance_difference":open_distance/distance-1,
                         "open_inferred_curvature":inferred_curvature})
    return rows


def wilson_charge_response():
    """Static density kernel from the newly archived Wilson Ward fixtures."""
    folder = Path(__file__).resolve().parents[1]/"data"
    singer_rows = json.loads((folder/"toe_20261206_autonomous_coulomb.json").read_text())["rows"]
    axes = {row["N"]:np.array(row["axes"]) for row in singer_rows}
    ward = json.loads((folder/"toe_20261206_history_ward_spectral.json").read_text())["rows"]
    poles = {r["N"]:r for r in json.loads((folder/"toe_20261206_history_ward.json").read_text())["rows"]}
    rows = []
    for group in ward:
        n,mass = group["N"],group["mass"]
        momenta = 2*np.pi*(np.arange(n)[:,None]*axes[n]%n)/n
        h = np.c_[np.sin(momenta),mass+np.sum(1-np.cos(momenta),axis=1)]
        energy = np.linalg.norm(h,axis=1)
        unit = h/energy[:,None]
        data = []
        for case in group["tests"]:
            k,lap = case["k"],case["lambda"]
            u_prime,e_prime = np.roll(unit,-k,axis=0),np.roll(energy,-k)
            gap = energy+e_prime
            # The occupied-to-empty Clifford projector trace is 1-u.u'.
            oscillator = np.sum((unit-u_prime)**2,axis=1)/2
            np.testing.assert_allclose(np.mean(gap*oscillator),case["staticFsum"],atol=2e-12)
            density_kernel = 2*np.mean(oscillator/gap)
            velocity_data = poles[n]
            electric = velocity_data["coupling"]**2
            permittivity = 1+electric*density_kernel/lap
            row = {"momentum_index":k,"lambda":lap,"density_kernel":density_kernel,
                   "density_kernel_over_lambda":density_kernel/lap,
                   "normalized_static_screening":1/permittivity}
            if mass==1 and k in {velocity_data["k"],n-velocity_data["k"]}:
                velocities = np.array(velocity_data["poles"])/np.sqrt(lap)
                row["finite_mode_inverse_alpha_from_static_and_pole"] = (
                    4*np.pi*velocities*permittivity/electric).tolist()
            data.append(row)
        assert min(r["density_kernel"] for r in data)>0
        rows.append({"sites":n,"mass":mass,"response":data})
    return rows


if __name__ == "__main__":
    print(json.dumps({"continuum_constitutive":continuum_constitutive(),
                      "singer":singer(),"polarizable_vacuum":dipole_model(),
                      "gradient_cosmology":gradient_cosmology(),
                      "new_parallel_wilson_charge_response":wilson_charge_response()},indent=2))
