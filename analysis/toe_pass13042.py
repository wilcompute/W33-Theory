"""Pass 13042.  Families on the half-period quotient.
On the twelve-flux hexagonal torus the half-period translations u, v generate E[2]; the modes invariant under E[2] are the twelve-flux
modes pulled back from the quotient torus T/E[2] (three flux units there).  Families that live on the quotient (a freely acting Z2 x Z2,
or simply fields on the smaller torus) are exactly this invariant triplet.  Then:
  (i)   the invariant subspace has dimension 3 and equals the K = +3 triplet (u = v = uv = +1 on it);
  (ii)  a constant background maps it to itself: the Delta coupling is the identity on the K = +3 triplet (k_eff = 3 exactly);
  (iii) the parity-odd background (pure first level, and the fixed-point-sourced one of Pass 13039) maps it onto triplet A only with equal
        singular values: the D coupling is the identity onto the K = -1 triplet (k_eff = -1 exactly);
  (iv)  for contrast, the Pass 13039 embedding (families with three flux units on the same torus, Higgs with nine) gives the mixed
        (sqrt3-1)/2; and a partner confined to one boundary sector sees weights (1/4, 3/4), k_eff = -3/2.
No amplitudes need to be set: the ratio 3 : -1 follows from E[2] alone, given the coupling assignment."""
import json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
src = open(os.path.join(ROOT, "analysis", "toe_pass13038.py"), encoding="utf-8").read().split("# (2) supersymmetric")[0]
src = src.replace("for mult in (1, 2, 3):", "for mult in ():")
ns = {"__file__": os.path.join(ROOT, "analysis", "toe_pass13038.py")}; exec(compile(src, "p13038", "exec"), ns)
U, X, Z, K, E3, blocks, labels, Psi, Xg, Yg, G, first = (ns[k] for k in ("U", "X", "Z", "K", "E3", "blocks", "labels", "Psi", "Xg", "Yg", "G", "first"))
N = 12; u = -np.linalg.matrix_power(X, 6); v = -np.linalg.matrix_power(Z, 6)
# (i) invariant subspace of E[2]
Pinv = (np.eye(N) + u + v + u @ v) / 4
ev = np.linalg.eigvalsh((Pinv + Pinv.conj().T) / 2); dim_inv = int(np.sum(ev > 0.5))
same = float(np.linalg.norm(Pinv @ E3 - E3))
O["invariant"] = dict(dimension=dim_inv, equals_K_plus3=same, u_on_E3=float(np.abs(E3.conj().T @ u @ E3 - np.eye(3)).max()), v_on_E3=float(np.abs(E3.conj().T @ v @ E3 - np.eye(3)).max()))
print(f"(i) E[2]-invariant modes: {dim_inv}; |P_inv E3 - E3| = {same:.1e}; u, v on E3 = 1 to {O['invariant']['u_on_E3']:.1e}, {O['invariant']['v_on_E3']:.1e}")
subs = {"plus3": E3}; jj = 0
for lab, B in zip(labels, blocks):
    if lab == "A": subs["A"] = B
    else: subs["B" if jj == 0 else "C"] = B; jj += 1
Kinv = np.linalg.inv((K + K.conj().T) / 2)
def analyse(M, name):
    Y = M @ E3; tot = np.linalg.norm(Y)
    fr = {k: float(np.linalg.norm(B.conj().T @ Y) / tot) for k, B in subs.items()}
    main = max(fr, key=fr.get); sv = np.linalg.svd(subs[main].conj().T @ Y, compute_uv=False)
    Q, _ = np.linalg.qr(Y); ke = np.linalg.eigvals(Q.conj().T @ Kinv @ Q); keff = [float(1 / x.real) for x in ke]
    print(f"    {name:28s} fractions {{{', '.join(f'{k}: {val:.4f}' for k, val in fr.items())}}} -> {main}; s.v. ratio {sv.min()/sv.max():.10f}; k_eff {np.round(keff, 8)}")
    return dict(fractions=fr, main=main, sv=sv.tolist(), k_eff=keff)
mat = lambda f: np.einsum("aij,ij,bij->ab", Psi, f, Psi.conj()) / G ** 2
rot = lambda q: (q[1], -q[0] - q[1])
orb3 = [(1, 0), rot((1, 0)), rot(rot((1, 0)))]
fodd = sum(np.exp(2j * np.pi * (3 * a * Xg + 3 * b * Yg)) - np.exp(-2j * np.pi * (3 * a * Xg + 3 * b * Yg)) for a, b in orb3)
z1, z2 = np.array([2 / 9, 1 / 9]), np.array([1 / 9, 2 / 9]); wq = np.exp(2j * np.pi / 3); fs = np.zeros_like(Xg, dtype=complex)
for a in range(-6, 7):
    for b in range(-6, 7):
        if (a, b) == (0, 0): continue
        p = np.array([3 * a, 3 * b]); c = (np.exp(-2j * np.pi * p @ z1) - np.exp(-2j * np.pi * p @ z2)) / abs(a * wq - b) ** 2
        fs += c * np.exp(2j * np.pi * (p[0] * Xg + p[1] * Yg))
print("(ii)-(iii) couplings of the quotient families:")
O["Delta_constant"] = analyse(mat(np.ones_like(Xg)), "Delta: constant background")
O["D_odd_first"] = analyse(mat(fodd), "D: odd first-level profile")
O["D_odd_sourced"] = analyse(mat(fs), "D: fixed-point sourced odd")
O["ratio"] = O["Delta_constant"]["k_eff"][0] / O["D_odd_first"]["k_eff"][0]
print(f"    ratio k_Delta / k_D = {O['ratio']:.10f}")
# (iv) contrasts
w = (math.sqrt(3) - 1) / 2
O["contrast"] = dict(flux3_on_same_torus=dict(weight_plus3=w, k_eff_plain=1 / (w / 3 - (1 - w)), k_eff_odd=1 / ((1 - w) / 3 - w)),
                     single_boundary_sector=dict(weights=[0.25, 0.75], k_eff=1 / (0.25 / 3 - 0.75)))
print(f"(iv) same-torus flux-3 families: k_eff {O['contrast']['flux3_on_same_torus']['k_eff_plain']:.4f}, {O['contrast']['flux3_on_same_torus']['k_eff_odd']:.4f};"
      f" single boundary sector: k_eff {O['contrast']['single_boundary_sector']['k_eff']:.4f}")
# rotation and qutrit translations on the quotient families: the family G162 (element orders as in Pass 13025)
X4, Z4 = np.linalg.matrix_power(X, 4), np.linalg.matrix_power(Z, 4)
gens = [E3.conj().T @ g @ E3 for g in (U, X4, Z4)]
def key(Mx):
    i = np.argmax(np.abs(Mx.flatten()) > 1e-6); ph = Mx.flatten()[i] / abs(Mx.flatten()[i]); return tuple(np.round((Mx / ph).flatten(), 6))
grp = {key(np.eye(3)): np.eye(3)}; frontier = [np.eye(3)]
while frontier and len(grp) < 1000:
    a = frontier.pop()
    for g in gens:
        b = g @ a; k_ = key(b)
        if k_ not in grp: grp[k_] = b; frontier.append(b)
O["family_group_mod_phases"] = len(grp)
print(f"(v) group generated by rotation and qutrit translations on the quotient families: {len(grp)} elements mod phases (G162/centre = 54)")
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13042.json"), "w"), indent=1, default=str)
