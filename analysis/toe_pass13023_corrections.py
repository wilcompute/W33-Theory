"""Pass 13023, part 1c.  Leading corrections to psi X phi under G162 (Delta(27) x| <R, D>) plus the twist charge mod 3.
Flavons: t (45-partner masses, plain triplet b), a (arrow, b with chi(D)=w).  Twist: psi 1, X 2, flavons 2 -> three flavons.
For each allowed cubic flavon content, contract every invariant tensor with the fitted vevs (t ~ diag S, a ~ fitted arrow, both in the
fixed-point basis = S-diagonal basis) and report whether the induced coupling matrix is diagonal (a function of S: harmless)."""
import itertools, json, os, numpy as np
from toe_pass13023_clifford import invariants, w
from toe_pass13022_protect import S, a
t = np.diag(S) / np.diag(S).max(); av = a / np.abs(a).max()
O = {}
for combo in itertools.combinations_with_replacement("ta", 3):
    chi = w ** combo.count("a")
    if abs(chi - 1) > 1e-9: O["".join(combo)] = "forbidden by chi(D)"; print(combo, O["".join(combo)]); continue
    fields = [("t",), ("b",), ("u",)] + [("b", w if f == "a" else 1) for f in combo]
    null = invariants(fields); res = []
    for T in null:
        T = T.reshape(3, 3, 3, 3, 3); vecs = [t if f == "t" else av for f in combo]
        C = np.einsum("ijklm,k,l,m->ij", T, *vecs); off = np.abs(C - np.diag(np.diag(C))).max() / max(np.abs(C).max(), 1e-30)
        res.append(float(off))
    O["".join(combo)] = dict(n_invariants=len(null), max_offdiag_fraction=max(res) if res else None); print(combo, O["".join(combo)])
json.dump(O, open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "toe_pass13023_corrections.json"), "w"), indent=1)
# physical size: delta x / x = (t_max / M_Pl)^3 / x * C, with C built from t normalised to t_max = 1 (same for a with a_max)
from toe_pass13022_protect import theta, xu, xd, MD
MPL = 2.4e18; tm = np.diag(S).max() / MPL; am = np.abs(MD - np.diag(np.diag(MD))).max() / MPL
rng = np.random.default_rng(5); phys = {}
for combo, scale in ((("t", "t", "t"), tm ** 3), (("a", "a", "a"), am ** 3)):
    fields = [("t",), ("b",), ("u",)] + [("b", w if f == "a" else 1) for f in combo]
    rows = []
    for T in invariants(fields):
        T = T.reshape(3, 3, 3, 3, 3); C = np.einsum("ijklm,k,l,m->ij", T, *[t if f == "t" else av for f in combo])
        Cd, Cu = scale / xd * C, scale / xu * C
        Hd, Hu = (Cd + Cd.conj().T) / 2, (Cu + Cu.conj().T) / 2   # the coupling enters through its Hermitian combination in the traces
        th = theta(Hu, Hd, 1.0, rng); rows.append(dict(offdiag_abs=float(np.abs(C - np.diag(np.diag(C))).max()), size_down=float(np.abs(Cd).max()), theta=th))
    phys["".join(combo)] = rows; print("".join(combo), [(f"{r['offdiag_abs']:.1e}", f"{r['size_down']:.1e}", f"{r['theta']:.1e}") for r in rows])
O["physical"] = phys
json.dump(O, open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "toe_pass13023_corrections.json"), "w"), indent=1)
