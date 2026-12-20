"""Pass 13014, part 3.  Same test with other symmetric lepton tensors Q in M_Delta = cS + mu_e + t Q built from the fitted quark arrow A (no new direction):
   vv    : A A^T                      (SO(3))
   d     : |eps_ijk| A_k              (symmetric triplet coupling of S4 / A4 / Delta(27); forbidden by SO(3))
   d+-   : same with relative signs of the components (arrow signs are conventions of the up basis)
   AAo   : off-diagonal part of A A^T (S4: the triplet in 3 x 3)
   dinv  : |eps_ijk| A_i A_j / A_k ... control with no group meaning;   rnd: random directions with the same spread (control)."""
from toe_pass13014_pmns import *
D3 = np.zeros((3, 3, 3)); D3[0, 1, 2] = D3[0, 2, 1] = D3[1, 0, 2] = D3[1, 2, 0] = D3[2, 0, 1] = D3[2, 1, 0] = 1
def dt(a): return np.einsum("ijk,k->ij", D3, a)
def branches(S, Q, tgt, rng, n):
    O = []; Sd = np.diag(S)
    for sg in itertools.product([1, -1], repeat=3):
        if sg[0] < 0: continue
        T = np.array(sg) * tgt; z = lambda w: np.arcsinh(w / (tgt * 1e-3))
        def F(p): w = np.linalg.eigvalsh(p[0] * Sd + p[1] * np.eye(3) + p[2] * Q); w = w[np.argsort(-abs(w))]; return z(w) - z(T)
        for _ in range(n):
            p0 = [rng.uniform(-3, 3) * tgt[0], rng.choice([-1, 1]) * tgt[1] * 10 ** rng.uniform(-2, 1), rng.choice([-1, 1]) * tgt[0] * 10 ** rng.uniform(-4, 1.)]
            try: b = least_squares(F, p0, x_scale=np.abs(p0) + 1e-9, max_nfev=60)
            except Exception: continue
            if b.cost < 1e-12 and not any(np.allclose(b.x, q, rtol=1e-4) for q in O): O.append(b.x)
    return O
def sc(q):
    nm, Q, xu, S, kL, seed = q; rng = np.random.default_rng(seed); yt = .5108; Cu = np.array([Y["u"], Y["c"], yt / math.sqrt(1 - (yt / xu)**2)]); B = []
    Q = Q / np.abs(np.linalg.eigvalsh(Q)).max()
    for eps in np.geomspace(.003, .9, 26):
        xL = Y["l"] / math.sqrt(1 - eps**2); tgt = np.array([kL / Y["e"], kL / Y["m"], kL * eps / (xL * math.sqrt(1 - eps**2))])
        for p in branches(S, Q, tgt, rng, 8):
            M = p[0] * np.diag(S) + p[1] * np.eye(3) + p[2] * Q; w, U = eigs(M); ob, m, V, _ = nuobs(U, Cu, eps); c, r = chi(ob, m); B.append((c, eps, np.asarray(p).tolist(), ob.tolist(), r, math.sqrt(2.513e-3 / (m[2]**2 - m[0]**2)), m.tolist()))
    B.sort(key=lambda z: z[0]); return nm, xu, B[:3]
def setup(rx=1.6, sg=(1, 1)):
    xD = rx * Y["l"]; bf = 1 / math.sqrt(1 - (Y["b"] / xD)**2); c2, S, x, _ = quarkfit(bf, sg); A = sh(x[1:4]); h = abs(np.linalg.eigvalsh(herm(S + sh(x[0]), A))).max(); return S, A, Y["d"] * h
def tensors(A):
    o = dict(vv=np.outer(A, A), AAo=np.outer(A, A) - np.diag(A**2)); [o.__setitem__("d" + "".join("+" if s > 0 else "-" for s in s3), dt(A * s3)) for s3 in ((1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1))]; return o
if __name__ == "__main__":
    S, A, kL = setup(); print("S", S, "A", A); J = [(n, Q, xu, S, kL, 0) for n, Q in tensors(A).items() for xu in (.56, .7, 1.)]; rng = np.random.default_rng(9)
    for i in range(24): J.append((f"rnd{i}", dt(np.array([1, .1, .01])[rng.permutation(3)] * 10 ** rng.normal(0, .5, 3) * rng.choice([1, -1], 3)), .7, S, kL, 0))
    with Pool(8) as P: R = P.map(sc, J, chunksize=1)
    for n, xu, b in R:
        if b: z = b[0]; print(f"{n} x_u {xu}: nu chi2 {z[0]:.1f} eps {z[1]:.3f} c,mu,t {np.round(z[2], 5)} s12,s13,s23 {np.round(z[3], 3)} ratio {z[4]:.3f} v' {.4 * 174.**2 * 1e9 / (z[5] * 1.25):.1e}/eta")
    json.dump(R, open(os.path.join(ROOT, "data", "toe_pass13014_s4.json"), "w"), indent=1, default=float)
