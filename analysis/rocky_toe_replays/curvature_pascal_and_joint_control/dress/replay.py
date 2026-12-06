import numpy as np

X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
T = np.roll(np.eye(3), 1, axis=0)
V = -np.kron(T + T.T, np.eye(2)) / 3

def ham(t, delta):
    H = np.zeros((6, 6), dtype=complex)
    for q in range(3):
        phi = q * (2 * np.pi / 3)
        H[2*q:2*q+2, 2*q:2*q+2] = (
            t * (np.cos(phi)*X + np.sin(phi)*Y) + (delta if q else 0) * np.eye(2)
        )
    return H

def exact(t, delta):
    s = np.array([-1, 1])
    d = delta - s*t
    return (-2/9 * (delta-s*t/2)/(delta*(delta-2*s*t)),
            2/9 * (d*d+t*t+d*s*t)/(delta*(delta-2*s*t))**2)

max_energy = max_curvature = 0.0
for delta in (2.2, 4.0, 10.0):
    for t in (0.15, 0.5, 1.0):
        e = 0.0003
        H = ham(t, delta)
        assert np.max(np.abs(H-H.conj().T)) == 0
        ep, up = np.linalg.eigh(H+e*V)
        em, um = np.linalg.eigh(H-e*V)
        c = (ep[:2]+em[:2]-2*np.array([-t,t]))/(2*e**2)
        p = (np.sum(abs(up[2:,:2])**2, axis=0)+np.sum(abs(um[2:,:2])**2, axis=0))/(2*e**2)
        c0, p0 = exact(t, delta)
        np.testing.assert_allclose(c, c0, atol=8e-7, rtol=1e-6)
        np.testing.assert_allclose(p, p0, atol=8e-7, rtol=1e-6)
        Hf = np.diag([0, delta, delta])
        Vf = -(T+T.T)/3
        cf = (np.linalg.eigvalsh(Hf+e*Vf)[0]+np.linalg.eigvalsh(Hf-e*Vf)[0])/(2*e**2)
        contrast = 4*t*t/(3*delta*(delta**2-4*t*t))
        assert contrast > 0
        np.testing.assert_allclose(2*cf-np.sum(c), contrast, atol=1.6e-6, rtol=2e-6)
        assert np.isclose(c0[1]-c0[0], -2*t/(3*(delta**2-4*t*t)))
        max_energy = max(max_energy, np.max(abs(c-c0)))
        max_curvature = max(max_curvature, np.max(abs(p-p0)))
        print(f"Delta={delta:g} t={t:g} c2={c0} p2={p0}")

for delta in (10., 100., 1000.):
    c, _ = exact(1., delta)
    print(f"Delta={delta:g} scaled splitting Taylor coefficient={(c[1]-c[0])*delta**2:.12f}")
    assert abs((c[1]-c[0])*delta**2 + 2/3) < 0.028

for eta, phase in ((0.85, 0), (7/8, None), (0.9, 1), (1, 1)):
    m = 3.5/eta - 4
    degree = None if m == 0 else sum(
        (-1)**r * [1,4,6,4,1][r] for r in range(5) if m + 2*r < 0
    )
    assert degree == phase

print(f"All assertions passed; max energy error={max_energy:.3g}, max curvature error={max_curvature:.3g}")

