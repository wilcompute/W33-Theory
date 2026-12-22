"""Pass 13090: (1) the model's global SM gauge group Gamma; (2) octonion chain and the family number; (3) J3(O),
triality and families; (4) inflation class from the F4 scale (N*, n_s); (5) brane-axiverse mass spread."""
import json, math
import numpy as np
from fractions import Fraction as F

out = {}
# ---------------- (1) Gamma from E6 content ----------------
# (SU3 triality t, SU2 duality d, Y) for the SM pieces of 27 and 78 of E6 (via SO(10) x U(1): 27 = 16 + 10 + 1, 78 = 45 + 16 + 16bar + 1)
pieces = {
    "Q (3,2,1/6)": (1, 1, F(1, 6)), "u^c (3b,1,-2/3)": (2, 0, F(-2, 3)), "d^c (3b,1,1/3)": (2, 0, F(1, 3)), "L (1,2,-1/2)": (0, 1, F(-1, 2)),
    "e^c (1,1,1)": (0, 0, F(1)), "nu^c (1,1,0)": (0, 0, F(0)),
    "D (3,1,-1/3)": (1, 0, F(-1, 3)), "D^c (3b,1,1/3)": (2, 0, F(1, 3)), "H_u (1,2,1/2)": (0, 1, F(1, 2)), "H_d (1,2,-1/2)": (0, 1, F(-1, 2)), "S (1,1,0)": (0, 0, F(0)),
    "gluon (8,1,0)": (0, 0, F(0)), "W (1,3,0)": (0, 0, F(0)), "X (3,2,-5/6)": (1, 1, F(-5, 6)), "X' (3,2,1/6)": (1, 1, F(1, 6)), "(3,1,2/3) in 45": (1, 0, F(2, 3)), "(1,1,1) in 45": (0, 0, F(1)),
}
ok = {k: ((F(t, 3) + F(d, 2) + y) % 1 == 0) for k, (t, d, y) in pieces.items()}
allok = all(ok.values())
print("(1) every SM piece of the E6 27 and 78 satisfies t/3 + d/2 + Y in Z: %s -> the Z6 acts trivially on the whole spectrum: Gamma = Z6" % allok)
print("(1) prediction: the minimal magnetic monopole carries ONE Dirac unit (with colour and weak centre flux); no fractionally charged colour singlets")
out["Gamma"] = dict(all_trivial=allok, Gamma="Z6", minimal_monopole_dirac=1)

# ---------------- (2) octonion chain and N_f ----------------
hS = {"1": F(0), "3": F(1, 3), "3b": F(1, 3)}
hZ = {"0": F(0), "w": F(2, 3), "w2": F(2, 3)}  # the Z3 factor of Potts (E6_1-type, spins 2/3)
pairs = [(a, b) for a in hS for b in hZ if (hS[a] + hZ[b]) % 1 == 0]
# Z3 fusion: colour charge a in Z3, family charge b in Z3: local (integer spin) pairs must be a = -b or a = b? check braiding phase
def mono(a, b):  # mutual locality of (a,b) with (a',b'): exp(2 pi i (a a'/3 * 2 + ... )) -- use spins: h(a+a') - h(a) - h(a')
    return None
print("(2) G2_1 identity pairs (colour SU(3)_1 primary, family Z3 primary) with integer total spin:", pairs)
print("(2) every nontrivial colour Z3 primary must pair with a nontrivial family Z3 primary: the family Z3 is the conjugate partner of colour's centre -> |family Z3| = |Z(SU(3)_c)| = 3")
# generalisation (no circular input): require G_1 / SU(N)_1 = Fib x conj(Z_N) for an index-1 SU(N) < G. Since SU(N)_1 x conj(Z_N)
# has c = 0 mod 8, this needs c(G_1) = c(Fib) mod 8, i.e. G in {G2 (14/5), F4 (26/5)}; index-1 SU(N) subgroups: G2 > SU(2), SU(3); F4 > SU(2), SU(3), SU(4) (via Spin(6) < Spin(9))
subs = {"G2": [2, 3], "F4": [2, 3, 4]}
cG = {"G2": F(14, 5), "F4": F(26, 5)}
cands = [(G, N, str(cG[G] - (N - 1))) for G, Ns in subs.items() for N in Ns if cG[G] - (N - 1) > 0]
print("(2) Fibonacci-carrying exceptional cosets G_1/SU(N)_1 (G, N, c of coset):", cands, "-> N in {2, 3, 4}: the chain ties |family Z_N| = |Z(SU(N)_colour)| but does NOT select N = 3")
out["octonion_family"] = dict(identity_pairs=pairs, unique=cands)

# ---------------- (3) J3(O) and triality ----------------
print("(3) J3(O): 27 = 3 diagonal + 3 x 8 octonions; under Spin(8) < F4 = Aut(J3(O)): 26 = 8v + 8s + 8c + 1 + 1 (triality permutes the three 8s)")
print("(3) in the model each family is a full 27 of the visible E6 (three copies from the P1 matter curve), so a 'three octonions = three families' reading")
print("    (Dubois-Violette-Todorov) would place families inside ONE 27 - inconsistent with the E6 content here; triality's Z3 lives in the hidden F4, not on the families")
out["J3O"] = dict(dims_ok=(3 + 3 * 8 == 27 and 8 * 3 + 2 == 26), consistent_with_model=False)

# ---------------- (4) inflation class ----------------
MP = 2.435e18
rows = []
for H in (1.7e4, 5.3e5, 6.9e6, 4.6e7, 2.0e8):
    V4 = (3 * H * H * MP * MP) ** 0.25
    Nstar = 56 + (2 / 3) * math.log(V4 / 1e16)  # instant-reheating approximation
    for name, ns in [("exponential plateau / Kahler-moduli type: 1 - 2/N", 1 - 2 / Nstar), ("hilltop p=4: 1 - 3/N", 1 - 3 / Nstar)]:
        rows.append(dict(H=H, V14=V4, N=Nstar, model=name, ns=ns, within_2sigma=abs(ns - 0.9649) < 2 * 0.0042))
print("(4) caution: ACT DR6 + Planck + DESI (2025) give n_s = 0.974 +- 0.0034; plateau with N ~ 50 is then ~4 sigma low")
for r_ in rows[::2]:
    print("(4) H = %.1e GeV: V^1/4 = %.1e GeV, N* ~ %.1f; plateau n_s = %.4f (Planck 0.9649 +- 0.0042: %s)" % (r_["H"], r_["V14"], r_["N"], r_["ns"], "ok" if r_["within_2sigma"] else "tension"))
print("(4) hilltop p = 4 gives n_s = %.3f-%.3f: excluded; the F4-scale inflaton must be plateau-like (n_s = 1 - 2/N) with r fixed tiny by H" % (min(r["ns"] for r in rows[1::2]), max(r["ns"] for r in rows[1::2])))
out["inflation"] = rows

# ---------------- (5) brane axiverse ----------------
m32 = 2.2e10; t = 63.35
rng = np.random.default_rng(4)
rho = rng.uniform(0.1, 1.0, 24)
S = 2 * math.pi * t * rho
logm = np.log10(math.sqrt(m32 * MP) * 1e9) - S / (2 * math.log(10))  # eV
windows = {"stellar BH superradiance (1e-13 - 2e-11 eV)": (-13, math.log10(2e-11)), "SMBH superradiance (1e-21 - 1e-17 eV)": (-21, -17), "fuzzy DM (1e-22 - 1e-20 eV)": (-22, -20)}
cnt = {k: int(np.sum((logm > a) & (logm < b))) for k, (a, b) in windows.items()}
print("(5) 24 Wilson-line axions with instanton actions S = 2 pi t rho, rho uniform in [0.1, 1]: log10 m/eV from %.0f to %.0f; per decade ~ %.2f" % (logm.max(), logm.min(), 24 / (logm.max() - logm.min())))
print("(5) expected in windows:", cnt, "(one random draw; the rho distribution is an assumption)")
out["axiverse"] = dict(log10m_range=[float(logm.min()), float(logm.max())], windows=cnt)
json.dump(out, open("data/toe_pass13090.json", "w"), indent=1, default=str)
