r"""Pass 12783 (1): first spin-1 (qutrit) U(1) quantum-link computation in 3+1D, against spin-1/2 (quantum ice).
Periodic 2x2x2 cubic lattice, 24 links, electric flux e on each link (spin S: e in {-S..S}), exact integer Gauss law div e = 0 at all 8 sites,
zero total flux through every lattice plane (winding sector 0).  H = (U/2) sum_l e_l^2 - J sum_p (U_p + U_p^dag), U_p = S+ S+ S- S- around
the oriented plaquette (spin-S matrix elements).  Reports: Gauss-sector dimension, connectivity of the plaquette graph (ergodicity), and the
low spectrum versus J/U -- ground energy per plaquette, the gap, and the plaquette expectation <U_p + U_p^dag> (the magnetic order
parameter of the Coulomb phase).  L = 2 cannot show a linear photon; this establishes the qutrit sector structure and its response.
usage: py -3 analysis/explore_pass12783_qlink.py"""
import json, os, time, itertools
import numpy as np
import scipy.sparse as sps
from scipy.sparse.linalg import eigsh
from scipy.sparse.csgraph import connected_components
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
Lx = 2
sites = [(x, y, z) for x in range(Lx) for y in range(Lx) for z in range(Lx)]
sid = {s: i for i, s in enumerate(sites)}
def sh(s, mu, d=1):
    t = list(s); t[mu] = (t[mu] + d) % Lx; return tuple(t)
links = [(s, mu) for s in sites for mu in range(3)]; lid = {l: i for i, l in enumerate(links)}
plaqs = []
for s in sites:
    for mu, nu in ((0, 1), (0, 2), (1, 2)):
        plaqs.append([(lid[(s, mu)], +1), (lid[(sh(s, mu), nu)], +1), (lid[(sh(s, nu), mu)], -1), (lid[(s, nu)], -1)])
out_l = {i: [lid[(s, mu)] for mu in range(3)] for s, i in sid.items()}
in_l = {i: [lid[(sh(s, mu, -1), mu)] for mu in range(3)] for s, i in sid.items()}


def gauss_states(S2):
    """all e (integer, spin S = S2/2, stored as 2e in {-S2, -S2+2, ..., S2}) with div = 0 at every site and zero plane fluxes."""
    vals = list(range(-S2, S2 + 1, 2)); nL = len(links); states = []
    order = list(range(nL)); e = [None] * nL
    site_links = {i: out_l[i] + in_l[i] for i in sid.values()}
    def site_ok(i):
        if any(e[l] is None for l in site_links[i]): return True
        return sum(e[l] for l in out_l[i]) - sum(e[l] for l in in_l[i]) == 0
    def rec(k):
        if k == nL:
            for mu in range(3):                                         # zero flux through the plane x_mu = 0
                if sum(e[lid[(s, mu)]] for s in sites if s[mu] == 0) != 0: return
            states.append(tuple(e)); return
        for v in vals:
            e[order[k]] = v
            s, mu = links[order[k]]
            if site_ok(sid[s]) and site_ok(sid[sh(s, mu)]): rec(k + 1)
        e[order[k]] = None
    rec(0); return states


def build(S2, states):
    idx = {st: i for i, st in enumerate(states)}; n = len(states)
    E2 = np.array([sum((x / 2) ** 2 for x in st) for st in states])
    rows, cols, vals = [], [], []
    def splus(m2):      # <m+1|S+|m> for 2m = m2 with spin S2/2
        S = S2 / 2; m = m2 / 2; return np.sqrt(S * (S + 1) - m * (m + 1))
    for i, st in enumerate(states):
        for p in plaqs:
            for sgn in (+1, -1):
                new = list(st); amp = 1.0; ok = True
                for (l, o) in p:
                    d = 2 * o * sgn; m2 = new[l]
                    if abs(m2 + d) > S2: ok = False; break
                    amp *= splus(m2) if d > 0 else splus(m2 - 2); new[l] = m2 + d
                if ok:
                    j = idx[tuple(new)]; rows.append(j); cols.append(i); vals.append(amp)
    P = sps.csr_matrix((vals, (rows, cols)), shape=(n, n))
    return E2, P


res = {}
for S2, lab in ((1, "spin-1/2"), (2, "spin-1")):
    t0 = time.time(); st = gauss_states(S2); n = len(st)
    E2, P = build(S2, st)
    ncomp, labels = connected_components(P + P.T, directed=False)
    sizes = np.bincount(labels)
    main = np.argmax(sizes); keep = np.where(labels == main)[0]
    Pm = P[keep][:, keep]; E2m = E2[keep]
    rows = []
    for JU in (0.05, 0.2, 0.5, 1.0, 2.0, 5.0):
        U = 1.0; J = JU
        H = sps.diags(0.5 * U * E2m) - J * Pm
        k = min(4, Pm.shape[0] - 2)
        w, v = eigsh(H, k=k, which="SA") if Pm.shape[0] > 50 else np.linalg.eigh(H.toarray())
        w = np.sort(np.real(w)); g0 = v[:, np.argmin(np.real(np.linalg.eigvalsh(np.diag(w)) if False else w))] if Pm.shape[0] > 50 else None
        # plaquette expectation in the ground state
        if Pm.shape[0] > 50:
            ww, vv = eigsh(H, k=1, which="SA"); gs = vv[:, 0]
        else:
            ww, vv = np.linalg.eigh(H.toarray()); gs = vv[:, 0]
        plaq = float(np.real(gs.conj() @ (Pm @ gs))) / len(plaqs)
        e2 = float(np.real(gs.conj() @ (E2m * gs))) / len(links)
        rows.append(dict(J_over_U=JU, E0_per_plaquette=float(w[0]) / len(plaqs), gap=float(w[1] - w[0]), plaquette_expectation=plaq, mean_e2_per_link=e2))
        print(f"{lab} J/U={JU}: E0/plaq {w[0]/len(plaqs):+.4f}  gap {w[1]-w[0]:.4f}  <U_p+h.c.>/plaq {plaq:.4f}  <e^2>/link {e2:.4f}", flush=True)
    res[lab] = dict(gauss_sector_dim=n, components=int(ncomp), largest_component=int(sizes.max()), component_sizes_top=sorted(map(int, sizes), reverse=True)[:6], rows=rows, seconds=time.time() - t0)
    print(f"{lab}: Gauss + zero-flux sector {n} states, {ncomp} plaquette-connected components (largest {sizes.max()}) ({time.time()-t0:.0f}s)", flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12783_qlink.json"), "w"), indent=1)
