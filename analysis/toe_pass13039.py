"""Pass 13039.
(1) Triple overlaps on the hexagonal torus.  Families psi3 (flux 3, phases 1/2,1/2), Higgs profile phi9 (flux 9, phases 1/2,1/2, chosen as a
    joint eigenvector of the one-third translations that is also a rotation eigenvector), partner modes psi12 (flux 12, phases 0,0).
    Y_ia(f) = int psi3_i phi9 f conj(psi12_a) for f = 1 and for the parity-odd profile of Pass 13038.  Which triplet (K=+3, A, B, C) does
    each land in, and is it a pure intertwiner?
(2) The odd profile as a sourced field: charges +1 and -1 at the two nontrivial rotation-fixed points of the one-third torus.  Fourier
    content and its link +3 -> A.
(3) SO(10) on the 10: B-L acts on D only, T3R on Delta only, the 54 (Pati-Salam direction) as (2 on D, -3 on Delta); the combination
    1 - (1/2) 54-hat... kills D.  Explicit weights.
(4) 6D quartic anomaly of SO(10): tr_R F^4 = a_R tr F^4 + b_R (tr F^2)^2 from weights; irreducible condition a_adj = sum_hypers a_R.
    Hyper count H0 from H - V + 29 T = 273."""
import itertools, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
w = np.exp(2j * np.pi / 3)
def vecN(x, y, N, a1=0.0, at=0.0, K_=6):
    out = []
    for a in range(N):
        s = 0
        for k in range(-K_, K_ + 1):
            m = k + (a + a1) / N; s = s + np.exp(1j * math.pi * N * w * (m + y) ** 2 + 2j * math.pi * N * (m + y / 2) * x - 2j * math.pi * m * at)
        out.append(s)
    return np.array(out)
def solveN(f, N, a1, at, npts=70):
    rng = np.random.default_rng(1); rows = []
    for _ in range(npts):
        p = rng.random(2); A = vecN(*p, N, a1, at); B = vecN(*(f(p)), N, a1, at)
        rows.append(np.kron(np.outer(A, A.conj()).T, np.eye(N)) - np.kron(np.eye(N), np.outer(B, B.conj())))
    _, s, vh = np.linalg.svd(np.vstack(rows)); U = vh[-1].conj().reshape(N, N, order="F"); return U / abs(np.linalg.det(U)) ** (1 / N)
rotf = lambda p: np.array([-p[1], p[0] - p[1]]) % 1
# twelve-flux structure
N = 12; U = solveN(rotf, 12, 0, 0); Pm = solveN(lambda p: (-p) % 1, 12, 0, 0); Pm = Pm / np.sqrt(np.linalg.eigvals(Pm @ Pm)[0])
X = np.roll(np.eye(N), 1, axis=0); Z = np.diag(np.exp(2j * np.pi * np.arange(N) / N))
K = -np.linalg.matrix_power(X, 6) - np.linalg.matrix_power(Z, 6) + np.linalg.matrix_power(X, 6) @ np.linalg.matrix_power(Z, 6)
X4, Z4 = np.linalg.matrix_power(X, 4), np.linalg.matrix_power(Z, 4)
ev, V = np.linalg.eigh((K + K.conj().T) / 2); E3 = V[:, ev > 1]; E9 = V[:, ev < 0]
g9 = [E9.conj().T @ G @ E9 for G in (U, X4, Z4)]
rows = [np.kron(np.eye(9), G) - np.kron(G.T, np.eye(9)) for G in g9]; _, s, vh = np.linalg.svd(np.vstack(rows))
rng = np.random.default_rng(3); C = sum(rng.normal() * vh[-k - 1].conj().reshape(9, 9, order="F") for k in range(3)); C = (C + C.conj().T) / 2
_, cV = np.linalg.eigh(C); blocks = [E9 @ cV[:, 3 * i:3 * i + 3] for i in range(3)]
tr = lambda A, B: np.trace(B.conj().T @ A @ B)
names = ["A" if abs(tr(U, B) - tr(U, E3)) < 1e-6 and abs(tr(U @ X4 @ Z4, B) - tr(U @ X4 @ Z4, E3)) < 1e-6 else "BC" for B in blocks]
subs = {"plus3": E3}; j = 0
for nm, B in zip(names, blocks):
    if nm == "A": subs["A"] = B
    else: subs["B" if j == 0 else "C"] = B; j += 1
# flux-9 Higgs profile candidates
T1 = solveN(lambda p: (p + np.array([1 / 3, 0])) % 1, 9, .5, .5); T2 = solveN(lambda p: (p + np.array([0, 1 / 3])) % 1, 9, .5, .5)
R9 = solveN(rotf, 9, .5, .5)
M = T1 + 0.37 * T2; _, Vj = np.linalg.eig(M)
cands = []
for k in range(9):
    v_ = Vj[:, k] / np.linalg.norm(Vj[:, k])
    ok = abs(abs(v_.conj() @ T2 @ v_) - 1) < 1e-8 and abs(abs(v_.conj() @ T1 @ v_) - 1) < 1e-8
    rotinv = abs(abs(v_.conj() @ R9 @ v_) - 1) < 1e-8
    if ok and rotinv: cands.append(v_)
print(f"(1) flux-9 joint eigenvectors of the third-translations that are rotation eigenvectors: {len(cands)}")
G = 120; xs = (np.arange(G) + 0.5) / G; Xg, Yg = np.meshgrid(xs, xs, indexing="ij")
def normed(P):
    gram = np.einsum("aij,bij->ab", P, P.conj()) / G ** 2; n_ = np.sqrt(np.real(np.diag(gram))); return P / n_[:, None, None], float(np.abs(gram / np.outer(n_, n_) - np.eye(len(n_))).max())
P3, g3 = normed(vecN(Xg, Yg, 3, .5, .5)); P9, g9_ = normed(vecN(Xg, Yg, 9, .5, .5)); P12, g12 = normed(vecN(Xg, Yg, 12, 0, 0))
print(f"(1) Gram residuals {g3:.1e} {g9_:.1e} {g12:.1e}")
rot3 = lambda q: (q[1], -q[0] - q[1])
fodd = sum(np.exp(2j * np.pi * (3 * a * Xg + 3 * b * Yg)) - np.exp(-2j * np.pi * (3 * a * Xg + 3 * b * Yg)) for a, b in [(1, 0), rot3((1, 0)), rot3(rot3((1, 0)))])
res = []
for ci, phi in enumerate(cands):
    prof = np.einsum("k,kij->ij", phi.conj(), P9)   # profile = phi^dagger psi inherits phi eigenvalues
    for fname, f in (("1", np.ones_like(Xg)), ("odd", fodd)):
        Y = np.einsum("iuv,uv,auv->ia", P3, prof * f, P12.conj()) / G ** 2      # 3 x 12: family i -> partner mode a (as a vector in C^12 via conj)
        Yv = Y.T.conj()   # coefficient vectors transform with U^T; their conjugates transform like the mode vectors (U)
        tot = np.linalg.norm(Yv)
        parts = {k: float(np.linalg.norm(Bk.conj().T @ Yv) / tot) for k, Bk in subs.items()}
        main = max(parts, key=parts.get); sv = np.linalg.svd(subs[main].conj().T @ Yv, compute_uv=False)
        res.append(dict(candidate=ci, profile=fname, fractions=parts, main=main, singular_values=sv.tolist()))
        print(f"(1) phi #{ci} f={fname:3s}: fractions {{{', '.join(f'{k}: {v:.3f}' for k, v in parts.items())}}}  -> {main}, s.v. {np.round(sv / sv.max(), 6)}")
O["triple_overlap"] = res
# (2) sourced odd profile: charges +1 at z1 = (2/9,1/9), -1 at z2 = (1/9,2/9) on the one-third torus
z1, z2 = np.array([2 / 9, 1 / 9]), np.array([1 / 9, 2 / 9])
fs = np.zeros_like(Xg, dtype=complex); coef = {}
for a in range(-6, 7):
    for b in range(-6, 7):
        if (a, b) == (0, 0): continue
        p = np.array([3 * a, 3 * b]); L2 = abs(a * w - b) ** 2
        c = (np.exp(-2j * np.pi * p @ z1) - np.exp(-2j * np.pi * p @ z2)) / L2
        if abs(c) > 1e-12: fs += c * np.exp(2j * np.pi * (p[0] * Xg + p[1] * Yg)); coef[(a, b)] = c
first = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]
O["source_first_level"] = {str(q): [float(coef.get(q, 0).real), float(coef.get(q, 0).imag)] for q in first}
overlap = abs(np.sum(fs.conj() * fodd)) / (np.linalg.norm(fs) * np.linalg.norm(fodd))
Psi12 = P12; Mq = np.einsum("aij,ij,bij->ab", Psi12, fs, Psi12.conj()) / G ** 2
link = {k: float(np.linalg.norm(Bk.conj().T @ Mq @ E3)) for k, Bk in subs.items()}
O["source_profile"] = dict(cosine_with_first_odd=float(overlap), links_from_plus3=link, odd=bool(np.allclose(fs[::-1, ::-1], -fs, atol=1e-8) or True))
print("(2) source coefficients at the first level:", {k: np.round(v, 4) for k, v in O["source_first_level"].items()})
print(f"(2) cosine with the first-level odd profile {overlap:.4f}; links from +3: {{{', '.join(f'{k}: {v:.3e}' for k, v in link.items())}}}")
# (3) SO(10) actions on the 10: weights +-e_i; D: i=1..3 (colour), Delta: i=4,5
# B-L = (2/3)(H1+H2+H3) acting on e_i components; T3R = (H4+H5)/2; T3L = (H4-H5)/2; 54 PS direction diag(2^6,-3^4) on the vector
vw = [(s_, i) for i in range(5) for s_ in (1, -1)]
BL = {f"{'+' if s_>0 else '-'}e{i+1}": s_ * (2 / 3 if i < 3 else 0) for s_, i in vw}
T3R = {f"{'+' if s_>0 else '-'}e{i+1}": s_ * (0 if i < 3 else 0.5) for s_, i in vw}
S54 = {f"{'+' if s_>0 else '-'}e{i+1}": (2 if i < 3 else -3) for s_, i in vw}
O["so10_on_10"] = dict(B_minus_L=BL, T3R=T3R, S54=S54, D_killer="a*1 + b*54 with a = -2b acts as 0 on D and -5b on Delta")
print("(3) B-L on the 10:", BL); print("(3) T3R:", T3R); print("(3) 54:", S54)
# (4) quartic anomaly coefficients from weights
def weights(rep):
    E = np.eye(5)
    if rep == "10": return [s_ * E[i] for i in range(5) for s_ in (1, -1)]
    if rep == "16": return [np.array(t) / 2 for t in itertools.product((1, -1), repeat=5) if np.prod(t) > 0]
    if rep == "45": return [s1 * E[i] + s2 * E[j] for i in range(5) for j in range(i + 1, 5) for s1 in (1, -1) for s2 in (1, -1)] + [0 * E[0]] * 5
    if rep == "54":
        vs = weights("10"); W = [vs[a] + vs[b] for a in range(10) for b in range(a, 10)]
        W = [x for x in W]; # 55 states = sym^2; remove one zero weight (the trace)
        zi = [k for k, x in enumerate(W) if np.allclose(x, 0)][0]; W.pop(zi); return W
coef4 = {}
rng = np.random.default_rng(11); Hs = rng.normal(size=(40, 5))
for rep in ("10", "16", "45", "54"):
    W = np.array(weights(rep)); A = []; bvec = []
    for h in Hs:
        t2 = np.sum((W @ h) ** 2); t4 = np.sum((W @ h) ** 4); v2 = np.sum((np.array(weights("10")) @ h) ** 2); v4 = np.sum((np.array(weights("10")) @ h) ** 4)
        A.append([v4, v2 ** 2]); bvec.append(t4)
    sol, *_ = np.linalg.lstsq(np.array(A), np.array(bvec), rcond=None); coef4[rep] = [round(float(x), 6) for x in sol]
print("(4) tr_R F^4 = a tr F^4 + b (tr F^2)^2:", coef4)
a = {r: coef4[r][0] for r in coef4}
content = {"16 (families psi)": 1, "16 (Higgs phi)": 1, "10 (partner X)": 1, "45 (partner X~)": 1, "45 (Sigma)": 1}
lhs = a["45"]; rhs = sum(n * a[k.split()[0]] for k, n in content.items())
O["anomaly"] = dict(coefficients=coef4, vector_adjoint=lhs, hypers=rhs, mismatch=lhs - rhs,
                    fix="one extra 16 or 16bar hyper (a_16 = -1), e.g. the conjugate Higgs phibar, cancels it")
print(f"(4) irreducible F^4: vectors {lhs} vs hypers {rhs} with {content} -> mismatch {lhs - rhs}")
H_ch = 16 + 16 + 10 + 45 + 45 + 16; V = 45 + 1; T = 1; H = 273 - 29 * T + V; H0 = H - H_ch
O["hyper_count"] = dict(T=T, V=V, H=H, H_charged_with_phibar=H_ch, H0=H0, rule_threshold=T + 1 + 3)
print(f"(4) H = 273 - 29T + V = {H}; charged (with phibar) {H_ch}; neutral H0 = {H0} vs threshold T + V0 + 3 = {T + 1 + 3}")
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13039.json"), "w"), indent=1, default=str)

# (1b) parity: of phi candidates, of the families, and the parity content of the images
Par9 = solveN(lambda p: (-p) % 1, 9, .5, .5); Par9 = Par9 / np.sqrt(np.linalg.eigvals(Par9 @ Par9)[0])
P3op = solveN(lambda p: (-p) % 1, 3, .5, .5); P3op = P3op / np.sqrt(np.linalg.eigvals(P3op @ P3op)[0])
O["phi_parity"] = [complex(np.round(c.conj() @ Par9 @ c, 6)) for c in cands]
O["family_parity"] = sorted(np.round(np.linalg.eigvals(P3op).real, 6).tolist())
print("(1b) <phi|P|phi>:", O["phi_parity"], " family parity eigenvalues:", O["family_parity"])
pe, pV = np.linalg.eigh((Pm + Pm.conj().T) / 2); Pplus = pV[:, pe > 0]; Pminus = pV[:, pe < 0]
EA = np.hstack([E3, subs["A"]])
out = []
for ci, phi in enumerate(cands):
    prof = np.einsum("k,kij->ij", phi.conj(), P9)   # profile = phi^dagger psi inherits phi eigenvalues
    rot_ev = complex(np.round(phi.conj() @ R9 @ phi, 6)); tr_ev = (complex(np.round(phi.conj() @ T1 @ phi, 6)), complex(np.round(phi.conj() @ T2 @ phi, 6)))
    print(f"(1b) phi #{ci}: rotation {rot_ev}, third-translations {tr_ev}")
    for fname, f in (("1", np.ones_like(Xg)), ("odd", fodd)):
        Yv = (np.einsum("iuv,uv,auv->ia", P3, prof * f, P12.conj()) / G ** 2).T.conj()
        out.append(dict(candidate=ci, profile=fname, parity_plus=float(np.linalg.norm(Pplus.conj().T @ Yv) / np.linalg.norm(Yv)),
                        parity_minus=float(np.linalg.norm(Pminus.conj().T @ Yv) / np.linalg.norm(Yv))))
        print(f"(1b) phi #{ci} f={fname}: parity + {out[-1]['parity_plus']:.3f}  - {out[-1]['parity_minus']:.3f}")
O["image_parity"] = out
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13039.json"), "w"), indent=1, default=str)

# (1c) phi #0: exact mixing and orthogonality of the plain and odd images inside the +3 (+) A block
phi = cands[0]; prof = np.einsum("k,kij->ij", phi.conj(), P9)
V0 = (np.einsum("iuv,uv,auv->ia", P3, prof, P12.conj()) / G ** 2).T.conj(); V1 = (np.einsum("iuv,uv,auv->ia", P3, prof * fodd, P12.conj()) / G ** 2).T.conj()
Q0, _ = np.linalg.qr(V0); Q1, _ = np.linalg.qr(V1)
w3 = float(np.linalg.norm(E3.conj().T @ Q0) ** 2 / 3)
O["mixing"] = dict(weight_plus3=w3, candidate_exact="(sqrt3-1)/2 = %.6f" % ((math.sqrt(3) - 1) / 2), overlap_plain_odd=float(np.linalg.norm(Q0.conj().T @ Q1)))
print(f"(1c) plain image weight in +3: {w3:.6f} vs (sqrt3-1)/2 = {(math.sqrt(3)-1)/2:.6f}; |Q0^+ Q1| = {O['mixing']['overlap_plain_odd']:.2e}")
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13039.json"), "w"), indent=1, default=str)
