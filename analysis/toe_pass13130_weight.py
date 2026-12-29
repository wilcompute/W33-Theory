"""Pass 13130d: PROOF of the weight of a massless field of which only changes can be observed (13129 had 2/3, 2 and 4/3 from a lattice).
Only the round wave (l=0) changes.  Phi(r)=int_0^r s^(d-1) pi ds obeys Phi'=r^(d-1) pi, dPhi/dt=r^(d-1) phi'.  v=Phi/r^((d-1)/2) has energy density v_t^2+v'^2+c v^2/r^2 with c=(d^2-1)/4: exactly the c of an l=1 wave.
So the round part of 'changes only' IS an l=1 wave, whose entropy operator is known and local (conformal map): 2 pi (R^2-r^2)/2R times energy density.  Put uniform motion pi=p and uniform slope phi=g z into it.
 angle: phi=f(cos th, sin th): the extra field term contains |phi|^2=f^2 only, so nothing is left: weight exactly 1.  lattice: check against numbers."""
import json, sympy as sp

d, r, R, p, g, f = sp.symbols("d r R p g f", positive=True); a = (d - 1) / 2


def proof():
    v = sp.Function("v")(r); c = a**2 + a; ident = sp.simplify(((sp.diff(r**a * v, r) / r**a)**2 - (sp.diff(v, r)**2 + c * v**2 / r**2) - sp.diff(a * v**2 / r, r)).doit()); l1 = sp.simplify(c - (a * (a - 1) + 1 * (1 + d - 2)))
    V = p * r**d / d / r**a; motion = sp.simplify((sp.diff(V, r)**2 + c * V**2 / r**2) / (p**2 * r**(d - 1))); W = lambda n: 1 / (2 * R) * (R**(n + 2) / n - R**(n + 2) / (n + 2))   # int (R^2-r^2)/2R r^(n-1) dr
    xi = (d - 1) / (4 * d); field = xi * d / R * g**2 / d * R**(d + 2) / (d + 2); grad = sp.simplify(1 + field / (g**2 / 2 * W(d))); A = sp.factor(sp.simplify((motion + grad) / 2)); return ident, l1, sp.factor(motion), sp.factor(grad), A, sp.factor((motion - grad) / 2)


def angle():
    x = sp.symbols("x"); th = sp.Function("th")(x); F = sp.Matrix([f * sp.cos(th), f * sp.sin(th)]); return sp.simplify((F.diff(x).T * F.diff(x))[0] - f**2 * sp.diff(th, x)**2), sp.simplify((F.T * F)[0])


def lattice(N=48, Rs=(8, 12, 16)):
    """round part, changes only, in 60-digit arithmetic (deep modes need it): first-order weight of uniform motion.  S(X,P)=sum over nu; dS = 1/2 tr(H_P dP) + spread of the total"""
    import mpmath as mp
    mp.mp.dps = 60; K = mp.zeros(N)
    for i in range(1, N + 1):
        K[i - 1, i - 1] = (mp.mpf(i + .5)**2 + (mp.mpf(i - .5)**2 if i > 1 else 0)) / i**2
        if i < N: K[i - 1, i] = K[i, i - 1] = -mp.mpf(i + .5)**2 / (i * (i + 1))
    k, U = mp.eigsy(K); D = lambda p: U * mp.diag([mp.sqrt(x)**p / 2 for x in k]) * U.T; X0, P0 = D(-1), D(1); out = []
    def S(X, P): L = mp.cholesky(X); z = [mp.sqrt(x) for x in mp.eigsy(L.T * P * L, eigvals_only=True)]; return sum((x + .5) * mp.log(x + .5) - (x - .5) * mp.log(x - .5) for x in z)
    for n in Rs:
        X = X0[:n, :n]; q = mp.matrix([mp.mpf(i + 1) for i in range(n)]); C = mp.zeros(n, n - 1)                 # columns orthogonal to q: observables that do not see a constant field
        for c in range(n - 1): C[c, c], C[c + 1, c] = q[c + 1], -q[c]
        B = C * (C.T * C)**-1                                                   # partner momenta, defined up to the total
        def red(P): h = P * q; t = (q.T * h)[0]; return S(C.T * X * C, B.T * (P - h * h.T / t) * B), mp.log(t) / 2
        e = mp.mpf(10)**-40; P = P0[:n, :n]; Q = mp.mpf(n) + .5; E = 2 * mp.pi * sum((Q * Q - i * i) / (2 * Q) * i * i for i in range(1, n + 1)) * e / 2; dP = e * q * q.T; a, b = red(P), red(P + dP); out.append(dict(R=n, motion_quantum_part=float((b[0] - a[0]) / E), motion_with_total=float((b[0] + b[1] - a[0] - a[1]) / E), motion_full_field=float((S(X, P + dP) - S(X, P)) / E)))
    return out


if __name__ == "__main__":
    ident, l1, mo, gr, A, B = proof(); L = lattice(); t = angle()
    out = dict(identity=str(ident), equals_l1=str(l1), motion=str(mo), gradient=str(gr), weight=str(A), scalar_part=str(B), by_dimension={n: [str(z.subs(d, n)) for z in (mo, gr, A)] for n in (1, 2, 3, 4)}, angle_energy_residual=str(t[0]), angle_field_square=str(t[1]), lattice=L); json.dump(out, open("data/toe_pass13130_weight.json", "w"), indent=1); print(json.dumps(out, indent=1))
