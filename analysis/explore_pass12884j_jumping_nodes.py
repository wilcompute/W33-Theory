r"""Pass 12884j (own idea C) -- the singularities at the vector-like jumping locus (12884e): nodes, Z3 weights, transition.

On the component p = (x0 + zeta x1)(c0 y0 + c1 y1) + c4 x2 y3 + c5 x3 y2 the points (x*, y*_k), x* the g-fixed point of Sx with
x0 + zeta x1 = 0, y*_k the three g-fixed points of Sy, are singular points of X.  Classification: X = {f3 = 0} inside the smooth
4-fold W = Sx x Sy (affine chart x0 = y0 = 1); at a critical point of f3|W the Hessian of f3 - l1 f1 - l2 f2 restricted to
T W decides the type (rank 4 = ordinary double point / conifold).  The Z3 weights on T W at the fixed point give the local
quotient model.  Interpretation (Strominger 1995; heterotic analogues): the extra massless 27 + 27bar pair at the jumping
locus is the analogue of the conifold's light states; the free quotient is lost exactly there."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
w = np.exp(2j * np.pi / 3)
rng = np.random.default_rng(128847)
out = []
for zk in range(3):
    zeta = w ** zk
    c = rng.normal(size=6) + 1j * rng.normal(size=6)
    c[2] = zeta * c[0]; c[3] = zeta * c[1]
    MONS = [(0, 0), (0, 1), (1, 0), (1, 1), (2, 3), (3, 2)]
    def F3(x, y): return sum(cm * x[i] * y[j] for cm, (i, j) in zip(c, MONS))
    xs = np.array([1, -1 / zeta, 0, 0], complex)                            # x0 + zeta x1 = 0, on the Fermat surface
    assert abs(sum(xs ** 3)) < 1e-12
    for k in range(3):
        ys = np.array([1, -w ** k, 0, 0], complex)
        # affine coordinates u = (x1,x2,x3,y1,y2,y3)
        def funcs(u):
            x = np.array([1, *u[:3]]); y = np.array([1, *u[3:]])
            return np.array([sum(x ** 3), sum(y ** 3), F3(x, y)])
        u0 = np.array([*xs[1:], *ys[1:]])
        hstep = 1e-5
        def jac(u):
            J = np.zeros((3, 6), complex)
            for t in range(6):
                e = np.zeros(6, complex); e[t] = hstep
                J[:, t] = (funcs(u + e) - funcs(u - e)) / (2 * hstep)
            return J
        J = jac(u0); rkJ = np.linalg.matrix_rank(J, tol=1e-6)
        # Lagrange multipliers: dF3 = l1 dF1 + l2 dF2
        lam = np.linalg.lstsq(J[:2].T, J[2], rcond=None)[0]
        def G(u): f = funcs(u); return f[2] - lam[0] * f[0] - lam[1] * f[1]
        Hs = np.zeros((6, 6), complex); hh = 1e-4
        for a in range(6):
            for b in range(6):
                ea = np.zeros(6, complex); eb = np.zeros(6, complex); ea[a] = hh; eb[b] = hh
                Hs[a, b] = (G(u0 + ea + eb) - G(u0 + ea - eb) - G(u0 - ea + eb) + G(u0 - ea - eb)) / (4 * hh * hh)
        TW = np.linalg.svd(J[:2])[2][2:].conj().T                            # basis of T W (6 x 4)
        Hr = TW.T @ Hs @ TW
        sv = np.linalg.svd(Hr, compute_uv=False)
        # Z3 weights on T W at the fixed point: g = diag(1,1,w,w^2) on x and y in the chart x0=y0=1: (x1,x2,x3) -> (x1, w x2, w^2 x3)
        gmat = np.diag([1, w, w ** 2, 1, w, w ** 2])
        Tg = np.linalg.lstsq(TW, gmat @ TW, rcond=None)[0]
        ev = np.linalg.eigvals(Tg)
        weights = sorted(int(round(np.angle(e) / (2 * np.pi / 3))) % 3 for e in ev)
        out.append(dict(zeta_power=zk, y_fixed=k, jacobian_rank=int(rkJ), hessian_singular_values=[round(float(v), 6) for v in sv],
                        node=bool(sv[-1] > 1e-6 * sv[0] and rkJ == 2), z3_weights_on_TW=weights))
res = dict(points=out, all_nodes=all(o['node'] for o in out),
           local_model='ODP {q(z1..z4) = 0} at a fixed point of Z3 with the listed weights; the quotient is the Z3-quotient of a conifold point')
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12884j_jumping_nodes.json'), 'w'), indent=1)
