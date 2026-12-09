r"""Pass 12813 -- heterotic E8 x E8 on T^6/Z3 with discrete Wilson lines: exact massless spectra, generation index,
and the minimal hypercharge level available to the Standard-Model states.

Conventions (Ibanez-Nilles-Quevedo; Font-Ibanez-Quevedo-Sierra).  Twist v = (1,1,-2)/3.  Gauge shift V and Wilson lines
a_1 (= a_2), a_3 (= a_4), a_5 (= a_6) in (E8 x E8)/3.  Modular invariance: 3(V^2 - v^2) in 2Z, 3 V.a in Z, 3 a^2 in 2Z,
3 a.b in Z.  Massless left movers:
  untwisted gauge:   p^2 = 2, p.V in Z, p.a_i in Z
  untwisted matter:  p^2 = 2, p.V = 1/3 mod 1, p.a_i in Z           (x3: one chiral multiplet per complex plane)
  twisted at fixed point (n1,n3,n5), V_f = V + n1 a1 + n3 a3 + n5 a5:
                     (p + V_f)^2 = 4/3 (no oscillator)  or  2/3 (x3 oscillators),   one chiral multiplet each.
The index we report is the net number of trinification 27s (equivalently E6 27s when no Wilson line breaks E6).
"""
import itertools, json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
TOL = 1e-6


def e8_vectors(maxnorm):
    r = np.arange(-3, 4)
    g = np.array(np.meshgrid(*[r] * 8, indexing="ij")).reshape(8, -1).T
    g = g[(g.sum(1) % 2 == 0) & ((g * g).sum(1) <= maxnorm)].astype(float)
    h = np.arange(-4, 3) + 0.5
    hh = np.array(np.meshgrid(*[h] * 8, indexing="ij")).reshape(8, -1).T
    hh = hh[(np.round(hh.sum(1)) % 2 == 0) & ((hh * hh).sum(1) <= maxnorm + TOL)]
    return np.vstack([g, hh])


E8 = e8_vectors(10)
N2 = np.einsum("ij,ij->i", E8, E8)
ROOTS8 = E8[np.abs(N2 - 2) < TOL]
assert len(ROOTS8) == 240
Z8 = np.zeros(8)
ROOTS16 = np.vstack([np.hstack([ROOTS8, np.zeros((240, 8))]), np.hstack([np.zeros((240, 8)), ROOTS8])])


def isint(x): return np.abs(x - np.round(x)) < TOL


def frac(x): return x - np.floor(x + TOL)


def shifted_solutions(Vf, target):
    """all p in E8 x E8 with |p + Vf|^2 = target (target <= 4/3)."""
    A, B = Vf[:8], Vf[8:]
    nA = np.einsum("ij,ij->i", E8 + A, E8 + A); nB = np.einsum("ij,ij->i", E8 + B, E8 + B)
    ia = np.where(nA <= target + TOL)[0]; ib = np.where(nB <= target + TOL)[0]
    sols = []
    for i in ia:
        need = target - nA[i]
        for j in ib[np.abs(nB[ib] - need) < TOL]:
            sols.append(np.hstack([E8[i], E8[j]]))
    return np.array(sols).reshape(-1, 16)


def modular_ok(V, wls):
    v2 = 6 / 9
    ok = isint((3 * (V @ V - v2)) / 2)
    for a in wls:
        ok &= isint(3 * (V @ a)) and isint(3 * (a @ a) / 2)
    for a, b in itertools.combinations(wls, 2): ok &= isint(3 * (a @ b))
    return bool(ok)


def gauge_roots(V, wls):
    m = isint(ROOTS16 @ V)
    for a in wls: m &= isint(ROOTS16 @ a)
    return ROOTS16[m]


def components(roots):
    """connected components of the root system (non-orthogonality graph)"""
    n = len(roots); G = np.abs(roots @ roots.T) > TOL
    seen = -np.ones(n, int); comps = []
    for s in range(n):
        if seen[s] >= 0: continue
        stack = [s]; seen[s] = len(comps); members = [s]
        while stack:
            x = stack.pop()
            for y in np.where(G[x] & (seen < 0))[0]:
                seen[y] = len(comps); stack.append(y); members.append(y)
        comps.append(roots[members])
    return comps


def spectrum(V, wls3):
    """wls3 = (a1, a3, a5).  Returns gauge roots, untwisted matter weights, and twisted weights per fixed point."""
    wls = [a for a in wls3 if np.any(a)]
    g = gauge_roots(V, wls)
    m = isint(ROOTS16 @ V - 1 / 3)
    for a in wls: m &= isint(ROOTS16 @ a)
    untw = ROOTS16[m]
    tw = {}
    for n in itertools.product(range(3), repeat=3):
        Vf = V + sum(k * a for k, a in zip(n, wls3))
        s0 = shifted_solutions(Vf, 4 / 3) + Vf
        s1 = shifted_solutions(Vf, 2 / 3) + Vf
        tw[n] = (s0, s1)
    return g, untw, tw


def su3_frame(comp):
    """simple roots and fundamental weight of an A2 component (6 roots)"""
    assert len(comp) == 6
    a = comp[0]; b = next(r for r in comp if abs(a @ r + 1) < TOL)
    P = np.vstack([a, b])                      # basis of the span
    Gm = P @ P.T
    w1 = np.linalg.solve(Gm, np.array([1.0, 0.0])) @ P   # w1.a = 1, w1.b = 0
    three = [w1, w1 - a, w1 - a - b]
    return P, three


def label(w, frame):
    P, three = frame
    proj = np.linalg.lstsq(P.T, w, rcond=None)[0] @ P
    if np.linalg.norm(proj) < TOL: return "1"
    for t in three:
        if np.linalg.norm(proj - t) < TOL: return "3"
        if np.linalg.norm(proj + t) < TOL: return "3b"
    return "x"


def main():
    res = {}
    V = np.zeros(16); V[:3] = [1 / 3, 1 / 3, -2 / 3]
    zero = np.zeros(16)
    # ---- (A) standard embedding, no Wilson lines: expect E6 x SU(3) x E8 and 36 net 27s
    g, untw, tw = spectrum(V, (zero, zero, zero))
    comps = components(g)
    n_untw_27 = len(untw) * 3 // 27
    tw0 = [len(tw[n][0]) for n in tw]; tw1 = [len(tw[n][1]) for n in tw]
    res["standard_embedding"] = dict(modular=modular_ok(V, []), gauge_dim=len(g) + 16, components=sorted(len(c) for c in comps),
                                     untwisted_matter_weights=len(untw), twisted_N0_per_fp=sorted(set(tw0)), twisted_N1_per_fp=sorted(set(tw1)))
    # E6 27 count: untwisted (27,3) x 3 planes -> 9 copies of 27 ; twisted (27,1) per fixed point -> 27
    res["standard_embedding"]["net_27"] = (len(untw) // 27) * 3 // 3 * 3 // 3 * 1 + 0  # filled below
    res["standard_embedding"]["net_27"] = 3 * (len(untw) // 81) * 3 + sum(t // 27 for t in tw0)
    print("standard embedding:", res["standard_embedding"])

    # ---- (B) search a first Wilson line a1 = lambda/3 breaking E6 -> SU(3)^3 in the observable sector
    e6 = [c for c in comps if len(c) == 72][0]
    cand = E8[(N2 > 0) & (N2 <= 8)] / 3.0
    found = []
    for x in cand:
        a_obs = x
        if not isint(3 * (V[:8] @ a_obs)): continue
        surv = e6[isint(e6[:, :8] @ a_obs)]
        if len(surv) != 18: continue
        found.append(a_obs)
    res["wilson_obs_candidates_trinification"] = len(found)
    # complete with a hidden part so that 3 a^2 in 2Z (hidden-sector breaking pattern recorded)
    hid = E8[(N2 > 0) & (N2 <= 8)] / 3.0
    def complete(a_obs, others=()):
        for h in sorted(hid, key=lambda y: y @ y):
            a = np.hstack([a_obs, h])
            if modular_ok(V, list(others) + [a]): return a
        return None
    a1 = None
    for a_obs in found:
        a1 = complete(a_obs)
        if a1 is not None: break
    assert a1 is not None
    g1, untw1, tw1d = spectrum(V, (a1, zero, zero))
    comps1 = components(g1)
    res["one_wilson_line"] = dict(a1=a1.tolist(), components=sorted(len(c) for c in comps1), untwisted_weights=len(untw1),
                                  twisted_N0=[len(tw1d[(n, 0, 0)][0]) for n in range(3)], twisted_N1=[len(tw1d[(n, 0, 0)][1]) for n in range(3)])
    print("one Wilson line:", res["one_wilson_line"])

    # identify the three observable SU(3)s of trinification and count net (3,3b,1)+(1,3,3b)+(3b,1,3) sets
    def trin_frames(comps_):
        a2s = [c for c in comps_ if len(c) == 6 and np.linalg.norm(c[:, 8:]) < TOL]
        return a2s
    def generation_index(g_, untw_, tw_, mult_fp):
        a2s = trin_frames(components(g_))
        e6dir = e6[:, :8]
        # observable A2s lying inside E6 span
        tri = [c for c in a2s if np.linalg.matrix_rank(np.vstack([e6dir, c[:, :8]])) == 6]
        if len(tri) != 3: return None, len(tri)
        frames = [su3_frame(c) for c in tri]
        counts = {}
        def add(ws, mult):
            for w in ws:
                lab = tuple(label(w, f) for f in frames)
                counts[lab] = counts.get(lab, 0) + mult
        add(untw_, 3)
        for n, (s0, s1) in tw_.items():
            add(s0, mult_fp(n)); add(s1, 3 * mult_fp(n))
        # orientation-invariant bifundamental index: N_ij = #(3_i,3b_j) - #(3b_i,3_j) (third factor singlet).
        # Flipping the orientation of factor i flips the sign of N_ij and N_ki, so |N_ij| and the cyclic product are invariant.
        def lab3(i, x, j, y):
            l = ["1", "1", "1"]; l[i] = x; l[j] = y; return tuple(l)
        N = {}
        for i, j in [(0, 1), (1, 2), (2, 0)]:
            N[f"{i}{j}"] = counts.get(lab3(i, "3", j, "3b"), 0) - counts.get(lab3(i, "3b", j, "3"), 0)
        Nb = {}
        for i, j in [(0, 1), (1, 2), (2, 0)]:
            Nb[f"{i}{j}"] = counts.get(lab3(i, "3", j, "3"), 0) - counts.get(lab3(i, "3b", j, "3b"), 0)
        best = ([0, 1, 2], [N["01"], N["12"], N["20"]], [Nb["01"], Nb["12"], Nb["20"]])
        return dict(N_33bar=[int(x) for x in best[1]], N_33=[int(x) for x in best[2]], net_9plets=[abs(int(x)) // 9 for x in best[1]] if all(abs(x) for x in best[1]) else [abs(int(x)) // 9 for x in best[1] + best[2]]), counts
    gi1, _ = generation_index(g1, untw1, tw1d, lambda n: 1)
    res["one_wilson_line"]["generation_index"] = gi1
    print("  generation index:", gi1)

    # ---- (C) second Wilson line a3: search for the choice that reduces the net count to 3
    trials = []
    keep = isint(e6[:, :8] @ a1[:8])
    same = [x for x in found if np.array_equal(isint(e6[:, :8] @ x), keep) and not np.allclose(x, a1[:8])]
    res["second_wl_same_trinification_candidates"] = len(same)
    print("second-WL candidates preserving the same SU(3)^3:", len(same), flush=True)
    hid_sorted = sorted(hid, key=lambda y: y @ y)[:300]
    seen_obs = set()
    for a_obs in same:
        key_ = tuple(np.round(a_obs * 3).astype(int))
        if key_ in seen_obs: continue
        seen_obs.add(key_)
        for h in hid_sorted:
            a3 = np.hstack([a_obs, h])
            if np.allclose(a3, a1) or np.allclose(a3, 2 * a1 % 1): continue
            if not modular_ok(V, [a1, a3]): continue
            g2, u2, t2 = spectrum(V, (a1, a3, zero))
            gi, _ = generation_index(g2, u2, t2, lambda n: 1)
            if gi is None: continue
            trials.append((sum(gi["net_9plets"]), gi, a3)); print('  trial', len(trials), gi, flush=True)
            break
        if len(trials) >= 30: break
    trials.sort(key=lambda t: t[0])
    hist = {}
    for t in trials: hist[str(t[1]["net_9plets"])] = hist.get(str(t[1]["net_9plets"]), 0) + 1
    res["two_wilson_lines"] = dict(n_trials=len(trials), net_9plet_histogram=hist,
                                   example=dict(a3=trials[0][2].tolist(), index=trials[0][1]) if trials else None)
    print("two Wilson lines:", res["two_wilson_lines"])
    json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12813_z3orbifold.json"), "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
