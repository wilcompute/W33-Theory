"""Pass 12901 (Claude track), E6 part.
 (1) The accidental light multiplet at 2 of the 25 Q+U-only E6 650+78 vacua of Pass 12706: SM quantum numbers (Casimirs on the lightest
     non-Goldstone eigenspace), whether it is a near level-crossing (follow the vacuum while deforming the 650.650.78 coupling k2), and
     its effect on hybrid unification at its mass.
 (6) GUT thresholds of the whole heavy spectrum at every Q+U-only vacuum: chiral masses = |eigenvalues| of the W Hessian, massive vector
     multiplets from the D-term Gram matrix (g_G = 0.737, T = sqrt3 x tr-normalised e6 generator so that the 27 has index 3), each weighted
     by its SM Dynkin indices (s3 = <C3>/8, s2 = <C2>/3, s1 = 3/5 <Y^2>); the 27+27bar pair's heavy remainder optional (eta_650 = 1).
     Overall scale fixed by alpha1 = alpha2; output = shift of the hybrid's alpha3 mismatch delta0 = +0.26 at M12.
 (5) Which E6 coupling removes the SO(10)-truncation leftovers ((8,1,0)+(1,3,0)): switch off one cubic at a time (tr X^3, the
     d dbar XXX invariant, 78.78.650, 650.650.78) and redo the Q+U-only vacua and their full 728-field mass matrices.
usage: py -3 analysis/toe_pass12901_e6.py   (~25 min)"""
import json, math, os, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
t0 = time.time()
src06 = open(os.path.join(HERE, "toe_pass12706_round.py"), encoding="utf-8").read().split("rng = np.random.default_rng(12706)")[0]
G6 = {"__file__": os.path.join(HERE, "toe_pass12706_round.py")}
exec(src06, G6)
for k in ("n6", "n7", "grad", "opx", "opa", "qu_test", "unbroken", "least_squares", "trmat", "Jmat", "coord", "Hb", "N", "Eb", "RSM", "blocks", "BL"):
    globals()[k] = G6[k] if k in G6 else G6["G"][k]
res = {}
print(f"built e6 machinery ({time.time() - t0:.0f} s)", flush=True)


def spectrum(z, p):
    m1, l1, l2, m2, k1, k2 = p; X0 = opx(z[:n6]); A0 = opa(z[n6:])
    SX = trmat(X0); SA = trmat(A0); J = Jmat(X0); H = np.zeros((N, N))
    H[:650, :650] = 2 * m1 * np.eye(650) + 6 * l1 * SX[:650, :650] + 6 * l2 * J + 2 * k2 * SA[:650, :650]
    H[:650, 650:] = 2 * k1 * SA[:650, 650:] + 2 * k2 * SX[:650, 650:]; H[650:, :650] = H[:650, 650:].T
    H[650:, 650:] = 2 * m2 * np.eye(78) + 2 * k1 * SX[650:, 650:]
    ev, U = np.linalg.eigh(H); a = np.abs(ev); zm = a < 1e-7 * a.max()
    Gs = np.array([np.concatenate([coord(T @ X0 - X0 @ T, 0, 650), coord(T @ A0 - A0 @ T, 650, N)]) for T in Eb]).T
    ug, sg, _ = np.linalg.svd(Gs, full_matrices=False); Gs = ug[:, sg > 1e-7 * sg.max()]
    return a, U, zm, Gs


def labels(B):
    R = [B.conj().T @ r @ B for r in RSM]
    C3 = sum((R[k] / 2) @ (R[k] / 2) for k in range(8)); C2 = sum((R[8 + k] / 2) @ (R[8 + k] / 2) for k in range(3)); Yr = R[11]
    Mx = C3 + math.pi * C2 + 0.37 * math.e * Yr; _, Wv = np.linalg.eigh((Mx + Mx.conj().T) / 2); out = {}
    for j in range(Wv.shape[1]):
        v = Wv[:, j]; key = f"C3={np.real(v.conj() @ C3 @ v):.3f},C2={np.real(v.conj() @ C2 @ v):.3f},Y6={np.real(v.conj() @ Yr @ v) * 6:+.2f}"
        key = key.replace("-0.000", "0.000").replace("-0.00", "+0.00"); out[key] = out.get(key, 0) + 1
    return out


def full(z, p):
    a, U, zm, Gs = spectrum(z, p)
    Z = U[:, zm]; w, V = np.linalg.eigh(Z @ Z.T - Gs @ Gs.conj().T); Bx = V[:, w > 0.5]
    nz = np.where(~zm)[0]; amin = a[nz].min(); low = nz[a[nz] < 1.5 * amin]
    Bl = U[:, low] - Gs @ (Gs.conj().T @ U[:, low])
    return dict(zero=int(zm.sum()), gold=int(Gs.shape[1]), extra=int(Bx.shape[1]), extra_labels=labels(Bx) if Bx.shape[1] else {},
                gap=float(amin / a.max()), low_mult=int(len(low)), low_labels=labels(np.linalg.qr(Bl)[0]))


def vacua(p, nstart, rng):
    sols = []
    for _ in range(nstart):
        r = least_squares(lambda z: grad(z, p), rng.normal(size=n6 + n7) * rng.uniform(0.2, 3), xtol=1e-15, ftol=1e-15, gtol=1e-15)
        if np.linalg.norm(r.fun) < 1e-10 and np.linalg.norm(r.x) > 1e-6:
            key = tuple(np.round(sorted(np.linalg.eigvalsh(opx(r.x[:n6]) + opa(r.x[n6:]))), 5))
            if key not in [q[0] for q in sols]: sols.append((key, r.x))
    return [z for _, z in sols]


# ======================================================================= (1) the accidental light multiplet
rng = np.random.default_rng(12706); P = []; QU = []
for trial in range(3):                                                       # reproduces Pass 12706's vacua (same RNG stream)
    p = [1.0, rng.uniform(.5, 2), rng.uniform(-2, 2), rng.uniform(.5, 2), rng.uniform(-2, 2), rng.uniform(-2, 2)]; P.append(p)
    for z in vacua(p, 300, rng):
        if qu_test(z[:n6], z[n6:], True) is not None: QU.append((trial, z))
print(f"(1) reproduced {len(QU)} Q+U-only vacua ({time.time() - t0:.0f} s)", flush=True)
assert len(QU) == 25
rows1 = []
for trial, z in QU:
    o = full(z, P[trial]); o.update(trial=trial, unbroken=unbroken(z[:n6], z[n6:])); rows1.append((o, z))
light = [(o, z) for o, z in rows1 if o["gap"] < 1e-4]
assert len(light) == 2 and all(o["extra"] == 0 for o, _ in rows1)
lowlab = {}
for o, _ in rows1:
    for k_, c in o["low_labels"].items(): lowlab[k_] = lowlab.get(k_, 0) + c
for o, _ in light:
    print(f"(1) light multiplet at parameter set {o['trial']} (unbroken {o['unbroken']}): m/m_max = {o['gap']:.1e}, {o['low_mult']} states, {o['low_labels']}", flush=True)
print(f"(1) lightest multiplet over all 25 Q+U-only vacua: {lowlab}", flush=True)

# near level-crossing test: deform k2 and follow the vacuum
defo = []
for o, z in light:
    p0 = P[o["trial"]]; track = []
    for idx, eps in [(5, e) for e in (-0.02, -0.01, -0.005, -0.002, 0.0, 0.002, 0.005, 0.01, 0.02)] + [(i, e) for i in (1, 2, 3, 4) for e in (-0.02, 0.02)]:
        pp = list(p0); pp[idx] = p0[idx] * (1 + eps)
        r = least_squares(lambda zz: grad(zz, pp), z, xtol=1e-15, ftol=1e-15, gtol=1e-15)
        if np.linalg.norm(r.fun) > 1e-10 or qu_test(r.x[:n6], r.x[n6:], True) is None: track.append(dict(param=idx, eps=eps, ok=False)); continue
        a, U, zm, Gs = spectrum(r.x, pp); nz = a[~zm]; track.append(dict(param=idx, eps=eps, ok=True, gap=float(nz.min() / a.max())))
    g0 = next(t["gap"] for t in track if t["eps"] == 0.0)
    sens = {}
    for i in (1, 2, 3, 4, 5):
        tp = [t for t in track if t["param"] == i and t["eps"] in (-0.02, 0.02) and t["ok"]]
        if len(tp) == 2: sens["m1 l1 l2 m2 k1 k2".split()[i]] = (math.log(tp[1]["gap"]) - math.log(tp[0]["gap"])) / (math.log(1.02) - math.log(0.98))
    defo.append(dict(trial=o["trial"], track=track, dlnm_dlnp=sens))
    print(f"(1) set {o['trial']}: d ln m(1,3,0) / d ln p = {({k: round(v, 2) for k, v in sens.items()})} (m/m_max = {g0:.1e}; level crossing would give |d ln m/d ln p| >> 1)", flush=True)

# unification effect if the light multiplet is a (1,3,0) (hybrid, Pass 12705 machinery)
src05 = open(os.path.join(HERE, "toe_pass12705_round.py"), encoding="utf-8").read()
blk = src05.split("# ---- (2b)")[1].split("ref = unify_adj(1e30)")[0]
G5 = {"__file__": os.path.join(HERE, "toe_pass12705_round.py"), "np": np, "math": math, "os": os, "HERE": HERE, "K": 1 / (16 * math.pi ** 2)}
exec("#" + blk.replace("(bO + bT)", "PB").replace("(BO + BT)", "PBB").replace("def unify_adj(Madj,", "def unify_piece(PB, PBB, Madj,"), G5)
bT, BT = G5["bT"], G5["BT"]
uni = []
for Mh in (1e16, 2e16, 3e16):
    for o, _ in light:
        Ml = o["gap"] * Mh; M12, ai, dl = G5["unify_piece"](bT, BT, Ml); uni.append(dict(trial=o["trial"], M_heaviest=Mh, M_light=Ml, M12=M12, delta=dl))
ref = G5["unify_piece"](bT * 0, BT * 0, 1e30)
for u in uni: print(f"(1) (1,3,0) at {u['M_light']:.1e} GeV (heaviest {u['M_heaviest']:.0e}): M12 = {u['M12']:.2e}, delta = {u['delta']:+.2f} (no triplet: {ref[2]:+.2f})", flush=True)
res["light_multiplet"] = dict(rows=[dict(trial=o["trial"], unbroken=o["unbroken"], gap=o["gap"], mult=o["low_mult"], labels=o["low_labels"]) for o, _ in light],
                              lowest_multiplet_labels_all_QU=lowlab, deformation=defo, unification=uni, reference=ref)


# ======================================================================= (6) GUT thresholds of the heavy spectrum
GG = math.sqrt(4 * math.pi / 23.16)                                                    # alpha_G^-1 = 23.16 at M12 (hybrid, Pass 12705)
C3op = sum((RSM[k] / 2) @ (RSM[k] / 2) for k in range(8)); C2op = sum((RSM[8 + k] / 2) @ (RSM[8 + k] / 2) for k in range(3)); Y2op = RSM[11] @ RSM[11]
S27 = {"Q": (1 / 10, 3 / 2, 1), "D": (1 / 15, 0, 1 / 2), "u^c": (4 / 15, 0, 1 / 2), "d^c/D^c": (1 / 15, 0, 1 / 2), "L/Hd": (3 / 10, 1 / 2, 0),
       "Hu": (3 / 10, 1 / 2, 0), "e^c": (3 / 5, 0, 0), "nu^c/S": (0, 0, 0)}
BMSSM = np.array([33 / 5, 1.0, -3.0])


def sidx(V):                                                                           # Dynkin-index weights of the columns of V
    return np.stack([np.real(np.einsum("ik,ij,jk->k", V.conj(), Y2op, V)) * 3 / 5, np.real(np.einsum("ik,ij,jk->k", V.conj(), C2op, V)) / 3,
                     np.real(np.einsum("ik,ij,jk->k", V.conj(), C3op, V)) / 8], axis=1)


def thresholds(z, p, with27=True, eta27=1.0, gs=1.0):
    a, U, zm, Gs = spectrum(z, p); X0 = opx(z[:n6]); A0 = opa(z[n6:])
    ms, bs = list(a[~zm]), list(sidx(U[:, ~zm]))                                       # heavy chiral superfields
    D = np.array([np.concatenate([coord(T @ X0 - X0 @ T, 0, 650), coord(T @ A0 - A0 @ T, 650, N)]) for T in Eb]).T * math.sqrt(3)
    gram = 2 * (GG * gs) ** 2 * np.real(D.conj().T @ D); mu2, W = np.linalg.eigh(gram); heavyv = mu2 > 1e-9 * mu2.max()
    Rad = [r[650:, 650:] for r in RSM]
    Vg = W[:, heavyv]                                                                  # generator directions in the tr-orthonormal e6 basis = coordinates 650: of Hb
    sv_ = np.stack([np.real(np.einsum("ik,ij,jk->k", Vg, Rad[11] @ Rad[11], Vg)) * 3 / 5,
                    np.real(np.einsum("ik,ij,jk->k", Vg, sum((Rad[8 + k] / 2) @ (Rad[8 + k] / 2) for k in range(3)), Vg)) / 3,
                    np.real(np.einsum("ik,ij,jk->k", Vg, sum((Rad[k] / 2) @ (Rad[k] / 2) for k in range(8)), Vg)) / 8], axis=1)
    ms += list(np.sqrt(mu2[heavyv])); bs += list(-2 * sv_)                             # massive vector multiplet: -3 s (vector) + s (eaten chiral)
    nchi, nvec = int((~zm).sum()), int(heavyv.sum())
    if with27:
        BX, BA = blocks(opx(z[:n6])), blocks(opa(z[n6:]))
        Am = np.array([[1, BA["Q"][0, 0]], [1, BA["u^c"][0, 0]]]); M, e = np.linalg.solve(Am, -np.array([BX["Q"][0, 0], BX["u^c"][0, 0]]))
        for k_, v in BL.items():
            if k_ in ("Q", "u^c"): continue
            for sval in np.linalg.svd(M * np.eye(len(v)) + BX[k_] + e * BA[k_], compute_uv=False):
                ms.append(eta27 * abs(sval)); bs.append(2 * np.array(S27[k_]))
    ms, bs = np.array(ms), np.array(bs); L = np.log(ms)
    tot = bs.sum(0); univ = tot + np.array([0.0, -6.0, -9.0])                   # heavy + unbroken SM vector multiplets (b = -3 S(adj) = (0,-6,-9))
    lns = -((bs[:, 0] - bs[:, 1]) @ L) / (tot[0] - tot[1])                             # Delta1 = Delta2 fixes ln(s / M12)
    Dl = (bs * (L + lns)[:, None]).sum(0) / (2 * math.pi)
    return dict(n_chiral_heavy=nchi, n_vector_heavy=nvec, b_heavy_total=tot.tolist(), heavy_plus_SMvector_universal=float(np.ptp(univ)),
                shift_delta=float(Dl[2] - Dl[0]), spread_decades=float((L.max() - L.min()) / math.log(10)),
                lightest_over_scale=float(ms.min() / ms.max()))


th = []
for o, z in rows1:
    r0 = thresholds(z, P[o["trial"]], with27=False); r1 = thresholds(z, P[o["trial"]], True, 1.0); r2 = thresholds(z, P[o["trial"]], True, 0.1)
    rg = [thresholds(z, P[o["trial"]], with27=False, gs=f)["shift_delta"] for f in (0.5, 2.0)]
    th.append(dict(trial=o["trial"], unbroken=o["unbroken"], light_triplet=o["gap"] < 1e-4, only_650_78=r0, with_27_eta1=r1, with_27_eta0p1=r2, shift_g_half_double=rg))
    print(f"(6) set {o['trial']} dim {o['unbroken']}{' (light triplet)' if o['gap'] < 1e-4 else ''}: {r0['n_chiral_heavy']} heavy chiral + {r0['n_vector_heavy']} vectors, "
          f"spread {r0['spread_decades']:.1f} decades; delta shift 650+78 {r0['shift_delta']:+.2f}, +27 pair (eta 1) {r1['shift_delta']:+.2f}, (eta 0.1) {r2['shift_delta']:+.2f}; g x0.5/x2: {rg[0]:+.2f}/{rg[1]:+.2f}", flush=True)
assert all(abs(t["only_650_78"]["heavy_plus_SMvector_universal"]) < 1e-6 for t in th)        # heavy + SM gauge = complete E6 content (universal b)
sh = np.array([t["only_650_78"]["shift_delta"] for t in th if not t["light_triplet"]])
res["gut_thresholds"] = dict(rows=th, g_G=GG, delta0_hybrid=0.26,
                             summary=dict(median=float(np.median(sh)), min=float(sh.min()), max=float(sh.max()),
                                          frac_abs_total_lt_0p5=float(np.mean(np.abs(sh + 0.26) < 0.5)), n=len(sh)),
                             note="delta_new = 0.26 + shift. Scope: the 650 + 78 sector and the 27+27bar pair that holds Q+U; the exotic components of the "
                                  "three matter 27s and their masses are not modelled. One-loop thresholds, SUSY Dynkin weights.")
print(f"(6) shift of delta over the 23 vacua without a light triplet: median {np.median(sh):+.2f}, range {sh.min():+.2f} to {sh.max():+.2f}; "
      f"|0.26 + shift| < 0.5 in {np.mean(np.abs(sh + 0.26) < 0.5):.0%}", flush=True)

# ======================================================================= (5) which coupling removes the leftovers
names = {"l1 (tr X^3) = 0": 1, "l2 (d dbar XXX) = 0": 2, "k1 (78.78.650) = 0": 4, "k2 (650.650.78) = 0": 5}
off = {}
for nm, idx in names.items():
    for base in (0, 1):
        p = list(P[base]); p[idx] = 0.0; rr = np.random.default_rng(12901 + idx + 10 * base)
        zs = vacua(p, 300, rr); qz = [z for z in zs if qu_test(z[:n6], z[n6:], True) is not None]
        ana = [full(z, p) for z in qz]
        hist = {}
        for o in ana:
            for k_, c in o["extra_labels"].items(): hist[k_] = hist.get(k_, 0) + c
        off[f"{nm}|set{base}"] = dict(n_vacua=len(zs), n_QU_only=len(qz), n_QU_with_extra=sum(o["extra"] > 0 for o in ana),
                                      extras=[o["extra"] for o in ana], extra_labels=hist, min_gap=min([o["gap"] for o in ana], default=None))
        print(f"(5) {nm:22s} set {base}: {len(zs)} vacua, Q+U-only {len(qz)}, with extra massless states {off[f'{nm}|set{base}']['n_QU_with_extra']} {hist} ({time.time() - t0:.0f} s)", flush=True)
res["coupling_switch_off"] = off
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12901_e6.json"), "w"), indent=1, default=float)
print(f"wrote data/toe_pass12901_e6.json ({time.time() - t0:.0f} s)")
