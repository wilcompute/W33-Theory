"""Pass 13044.
(1) Wall elements of arXiv:2612.30255: J e_j = -e_{-j} in each SU(3) factor.  Does J invert the clock and shift (the qutrit parity, our
    180-degree rotation) and lie in SU(3)?  Their tau: (g1,g2,g3) -> (conj g1, conj g3, conj g2) on SU(3)^3 (inner in E6): with factor 1 =
    colour and factors 2,3 = SU(3)_L, SU(3)_R (trinification), it conjugates and swaps L <-> R, i.e. the C x (L<->R) found necessary in
    Pass 13043.  Check on the 27 = (3b,3,1) + (1,3b,3) + (3,1,3b) that tau maps the 27 to itself (inner), and its order.
(2) Hexagonal twisted torus: base flux energy of quanta p_k along base one-forms; with equal quanta along x, y and x+y the energy
    E(tau) = sum_k |n_k tau - m_k|^2 / Im tau is minimal exactly at tau = omega; Hessian there.  Compare a two-flux (x, y) choice.
(3) Green-Schwarz beyond T = 1: (a) SO(10) role-complete contents with T = 2, 3 in diag(1,-1^T) and a = (3, 1^T); (b) E6 bulk gauge group
    (lambda = 6; A_27 = 1, C_27 = 1/12; A_78 = 4, C_78 = 1/2; no independent quartic Casimir), hypers n27 x 27 + n78 x 78, T = 1."""
import itertools, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
z = np.exp(2j * np.pi / 3)
D = np.diag([z ** j for j in range(3)]); S = np.roll(np.eye(3), 1, axis=0)
J = np.zeros((3, 3), complex)
for j in range(3): J[(-j) % 3, j] = -1
Ji = np.linalg.inv(J)
O["J"] = dict(det=complex(np.round(np.linalg.det(J), 9)).real, inverts_D=bool(np.allclose(J @ D @ Ji, np.linalg.inv(D))), inverts_S=bool(np.allclose(J @ S @ Ji, np.linalg.inv(S))),
              square=str(np.round(J @ J, 6).tolist()))
print("(1) J: det", O["J"]["det"], " J D J^-1 = D^-1:", O["J"]["inverts_D"], " J S J^-1 = S^-1:", O["J"]["inverts_S"], " J^2 = 1:", np.allclose(J @ J, np.eye(3)))
# tau on SU(3)^3 representations: map (g1,g2,g3) -> (conj g1, conj g3, conj g2); on reps a rep R(g1,g2,g3) goes to R(conj g1, conj g3, conj g2)
pieces = {"(3b,3,1)": ("3b", "3", "1"), "(1,3b,3)": ("1", "3b", "3"), "(3,1,3b)": ("3", "1", "3b")}
conj = {"3": "3b", "3b": "3", "1": "1"}
def tau_piece(p): a, b, c = p; return (conj[a], conj[c], conj[b])
images = {k: str(tau_piece(v)) for k, v in pieces.items()}
inside = all(tuple(eval(images[k])) in pieces.values() for k in pieces)
O["tau"] = dict(images=images, maps_27_to_27=inside)
print("(1) tau on the 27 pieces:", images, " stays in the 27:", inside)
# (2) base flux energies
def E(t, dirs):
    return sum(abs(n * t - m) ** 2 for n, m in dirs) / t.imag
tri = [(0, 1), (1, 0), (1, 1)]          # one-forms dual to lattice directions 1, tau, 1+tau (equal quanta)
two = [(0, 1), (1, 0)]
w0 = complex(0.5, math.sqrt(3) / 2)
xs = np.linspace(0.2, 0.8, 121); ys = np.linspace(0.5, 1.4, 181)
grid = [(E(complex(x, y), tri), x, y) for x in xs for y in ys]; best = min(grid)
h = 1e-4; Exx = (E(w0 + h, tri) - 2 * E(w0, tri) + E(w0 - h, tri)) / h ** 2; Eyy = (E(w0 + 1j * h, tri) - 2 * E(w0, tri) + E(w0 - 1j * h, tri)) / h ** 2
Exy = (E(w0 + h + 1j * h, tri) - E(w0 + h - 1j * h, tri) - E(w0 - h + 1j * h, tri) + E(w0 - h - 1j * h, tri)) / (4 * h * h)
g2 = [(E(complex(x, y), two), x, y) for x in xs for y in ys]; best2 = min(g2)
O["base_flux"] = dict(triple_min=[best[1], best[2]], hessian=[[Exx, Exy], [Exy, Eyy]], two_flux_min=[best2[1], best2[2]])
print(f"(2) equal flux triple: minimum at tau = {best[1]:.3f} + {best[2]:.4f} i (omega = 0.5 + 0.8660 i); Hessian [[{Exx:.3f}, {Exy:.1e}], [., {Eyy:.3f}]]")
print(f"(2) two fluxes (x, y) only: minimum at tau = {best2[1]:.3f} + {best2[2]:.4f} i (square)")
# (3a) SO(10) with T = 2, 3
coef = {"10": (1, 1, 0), "16": (2, -1, .75), "45": (8, 2, 3), "54": (12, 18, 3)}; lam = 2
res3 = {}
for T in (2, 3):
    a = np.array([3] + [1] * T); sig = np.array([1] + [-1] * T); dot = lambda x, y: float(np.sum(sig * x * y))
    sols = []
    for n10, n16, n45, n54 in itertools.product(range(1, 9), range(3, 11), range(3, 6), range(0, 2)):
        if not (n45 >= 4 or (n45 >= 3 and n54 >= 1)): continue
        n = {"10": n10, "16": n16, "45": n45, "54": n54}
        if abs(coef["45"][1] - sum(n[r] * coef[r][1] for r in n)) > 1e-9: continue
        ab = lam / 6 * (coef["45"][0] - sum(n[r] * coef[r][0] for r in n)); bb = lam ** 2 / 3 * (sum(n[r] * coef[r][2] for r in n) - coef["45"][2])
        H0 = 273 - 29 * T + 45 - sum(n[r] * int(r) for r in n)
        if H0 < 0 or abs(ab - round(ab)) > 1e-9 or abs(bb - round(bb)) > 1e-9: continue
        found = None
        for b in itertools.product(range(-8, 9), repeat=T + 1):
            b = np.array(b)
            if abs(dot(a, b) - ab) < 1e-9 and abs(dot(b, b) - bb) < 1e-9: found = b.tolist(); break
        if found: sols.append(dict(n10=n10, n16=n16, n45=n45, n54=n54, ab=ab, bb=bb, b=found, H0=H0))
    res3[T] = sols
    print(f"(3a) T={T}: role-complete SO(10) contents passing: {len(sols)}", [(s['n10'], s['n16'], s['n45'], s['n54'], s['H0']) for s in sols[:8]])
O["gs_T"] = {str(k): v for k, v in res3.items()}
# (3b) E6 bulk, T = 1 (even lattice U, a = (-2,-2); odd diag(1,-1), a = (3,1))
lam6 = 6; e6 = []
for n27 in range(0, 13):
    for n78 in range(0, 4):
        ab = lam6 / 6 * (4 - n27 * 1 - n78 * 4); bb = lam6 ** 2 / 3 * (n27 / 12 + n78 / 2 - 1 / 2)
        H0 = 273 - 29 + 78 - 27 * n27 - 78 * n78
        if H0 < 0: continue
        found = []
        for b1 in range(-15, 16):
            for b2 in range(-15, 16):
                if abs(-2 * (b1 + b2) - ab) < 1e-9 and abs(2 * b1 * b2 - bb) < 1e-9: found.append(("U", b1, b2))
                if abs(3 * b1 - b2 - ab) < 1e-9 and abs(b1 * b1 - b2 * b2 - bb) < 1e-9: found.append(("odd", b1, b2))
        if found: e6.append(dict(n27=n27, n78=n78, ab=ab, bb=bb, b=found[:2], H0=H0))
O["gs_E6"] = e6
print("(3b) E6 bulk, T=1, passing (n27, n78, H0):", [(s["n27"], s["n78"], s["H0"]) for s in e6])
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13044.json"), "w"), indent=1, default=str)
