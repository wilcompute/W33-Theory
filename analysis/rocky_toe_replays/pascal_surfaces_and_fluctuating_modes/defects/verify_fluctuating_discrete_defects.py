#!/usr/bin/env python3
"""Matter-dressed transverse Maxwell control; needs NumPy."""
import json
import numpy as np


def lattice(L, g):
    grid = np.indices((L,L,L)).reshape(3,-1).T
    k = (2*np.sin(np.pi*grid/L))[1:]
    w = np.linalg.norm(k, axis=1)
    # Use face-centered Fourier conventions. Three variances agree.
    var = (w[:,None]**2-k**2).T @ (1/w)/(2*L**3)
    np.testing.assert_allclose(var, w.sum()/(3*L**3), atol=1e-13)
    b = w.min()
    assert abs(b-2*np.sin(np.pi/L)) < 1e-13
    # Isometry on the transverse subspace, independently at a diagonal k.
    m = 2*np.sin(np.pi*np.array([1,1,0])/L)
    _, _, vh = np.linalg.svd(m[None,:],full_matrices=True)
    K = np.cross(m, vh[1:]).T
    M = K.T @ np.diag(np.exp(-2*g*g*var)) @ K / (2*np.linalg.norm(m))
    np.testing.assert_allclose(M, np.eye(2)*np.exp(-2*g*g*var[0])*np.linalg.norm(m)/2,
                               atol=1e-13)
    damp = np.exp(-2*g*g*var[0])
    return dict(L=L, omega_min=b, B_variance=var[0],
                physical_defect_density=(1-damp)/2,
                detuning_slope_over_omega=2*g*g*damp,
                ratio_X_to_B_one_photon_residue=(2*g*damp)**2,
                delta_total_defect_occupation_at_omega_min=g*g*damp*b)


def toy(g, levels=32, w=0.8, gap=4.0):
    """Independent dense one oscillator/one plaquette check in the bare frame."""
    a = np.diag(np.sqrt(np.arange(1,levels)),1)
    B = (a+a.T)/np.sqrt(2*w)
    X = np.array([[0,1],[1,0]])
    Y = np.array([[0,-1j],[1j,0]])
    Z = np.diag([1.,-1.])
    i2 = np.eye(2)
    NN = np.diag([0.,1.])
    EE, UU = np.linalg.eigh(np.kron(B, Y))
    U = (UU * np.exp(1j*g*EE)) @ UU.conj().T
    H0 = np.kron(np.diag(w*np.arange(levels)),i2) + gap*np.kron(np.eye(levels),NN)
    dressed = U @ H0 @ U.conj().T
    Zbare = np.kron(np.eye(levels),Z)
    Xbare = np.kron(np.eye(levels),X)
    Nbare = np.kron(np.eye(levels),NN)
    u0,u1 = U[:,0], U[:,2]
    damp = np.exp(-g*g/w)
    occ0 = np.vdot(u0,Nbare @ u0).real
    amp = abs(np.vdot(u0,Xbare @ u1))
    np.testing.assert_allclose([occ0,amp],[(1-damp)/2,2*g*damp/np.sqrt(2*w)],atol=1e-13)
    def photon_gap(h):
        e = np.linalg.eigvalsh(dressed-h*Zbare)
        return e[1]-e[0]
    e = 1e-4
    diff = (photon_gap(e)-photon_gap(-e))/(2*e)
    exact = 2*g*g*damp/w
    np.testing.assert_allclose(diff,exact,rtol=1e-7,atol=1e-10)
    # Exact finite-volume resonance and nonzero response to undressing.
    np.testing.assert_allclose(photon_gap(0),w,atol=1e-13)
    assert abs(photon_gap(.05)-w)>.0001
    checks = []
    for h in (.05, .3, 1.0):
        evals, ev = np.linalg.eigh(H0-h*(U.conj().T @ Zbare @ U))
        q = np.kron(B,i2)
        weights = abs(ev.conj().T @ q @ ev[:,0])**2
        freq = evals-evals[0]
        fsum = np.dot(weights,freq)
        m3 = np.dot(weights,freq**3)
        upper = (w*w+4*abs(h)*g*g)/2
        np.testing.assert_allclose(fsum,.5,atol=2e-11)
        assert m3 <= upper+1e-12
        cutoff = 2*np.sqrt(2*upper)
        low = np.dot(weights[freq<=cutoff],freq[freq<=cutoff])/fsum
        assert low >= .75-1e-12
        checks.append(dict(h=h,m1=fsum,m3=m3,m3_upper=upper,
                           fraction_below_twice_bound=low))
    return dict(fixed_h_moment_checks=checks,levels=levels, bare_occupation=occ0, one_photon_defect_X_amplitude=amp,
                numerical_slope=diff, analytic_slope=exact, gap_h_0=photon_gap(0),
                gap_h_005=photon_gap(.05))


if __name__ == "__main__":
    g=.37
    print(json.dumps(dict(g=g,lattices=[lattice(L,g) for L in [3,4,6,8,12,16,24,32,48,64]],
                          independent_oscillator_spin_ED=toy(g)),indent=2))
