"""Pass 13006, part 4.  Leptons with the winning down-quark pattern: H_e = B n n^T + i [a]x  (33, i*12, i*23 only; three numbers, fixed by m_e, m_mu, m_tau) and a REAL symmetric Majorana matrix for the neutrinos.
 U = O_e^T diag(1,-i,-1) O with O real: three angles fix O, so delta_CP is predicted up to a finite set.  All solutions for the NuFIT angles, then the control: same with random O_e angles."""
from toe_pass13005_common import *
from scipy.optimize import least_squares
from toe_pass12995_real import delta as _d
def oe(r12, r23):   # masses me:mm:mt
    b = least_squares(lambda x: np.log(np.sort(abs(np.linalg.eigvalsh(np.array([[0, math.exp(x[0]), 0], [math.exp(x[0]), 0, math.exp(x[1])], [0, math.exp(x[1]), 1]]))))[[1, 2]] / np.sort(abs(np.linalg.eigvalsh(np.array([[0, math.exp(x[0]), 0], [math.exp(x[0]), 0, math.exp(x[1])], [0, math.exp(x[1]), 1]]))))[[0, 1]]) - np.log([r12, r23]), [-.5 * math.log(r12) - math.log(r23), -.5 * math.log(r23)]); x = np.exp(b.x)
    w, O = np.linalg.eigh(np.array([[0, x[0], 0], [x[0], 0, x[1]], [0, x[1], 1.]])); return O[:, np.argsort(abs(w))], x, b.cost
def rot(a): c, s = np.cos(a), np.sin(a); return np.array([[1, 0, 0], [0, c[1], s[1]], [0, -s[1], c[1]]]) @ np.array([[c[2], 0, s[2]], [0, 1, 0], [-s[2], 0, c[2]]]) @ np.array([[c[0], s[0], 0], [-s[0], c[0], 0], [0, 0, 1]])
def ang(U): a = abs(U)**2; return np.array([a[0, 1] / (1 - a[0, 2]), a[0, 2], a[1, 2] / (1 - a[0, 2])])
def dl(U):
    s12, s13, s23 = ang(U); J = (U[0, 0] * U[1, 1] * U[0, 1].conj() * U[1, 0].conj()).imag; K = math.sqrt(s12 * (1 - s12) * s23 * (1 - s23) * s13) * (1 - s13); c = (s12 * s23 + (1 - s12) * (1 - s23) * s13 - abs(U[2, 0])**2) / (2 * math.sqrt(s12 * (1 - s12) * s23 * (1 - s23) * s13)); return math.degrees(math.atan2(J / K, c)) % 360   # tau1 element; J = s.. sin(delta)
def sols(Oe, P, t, rng, n=60):
    S = {}
    for _ in range(n):
        b = least_squares(lambda a: (ang(Oe.T @ np.diag(P) @ rot(a)) - t) / [.0055, .00055, .015], rng.uniform(-math.pi, math.pi, 3), method="lm")
        if b.cost < 1e-6: U = Oe.T @ np.diag(P) @ rot(b.x); S.setdefault(round(dl(U)) % 360, U)
    return S
if __name__ == "__main__":
    rng = np.random.default_rng(4); Oe, x, c = oe(*H.LEP); out = dict(entries=x.tolist()); print("H_e entries /33:", x, "cost", c, "O_e"); print(np.round(Oe, 4)); P = [1, -1j, -1]
    V = rot(np.array([.5, .7, .15])); assert min(dl(V), 360 - dl(V)) < 1e-4; s, c = math.sin, math.cos
    for d0 in (70., 200., 300.):   # sign convention check against PDG form
        a = [.58, .75, .15]; R12 = rot(np.array([a[0], 0, 0])); R23 = rot(np.array([0, a[1], 0])); e = np.exp(1j * math.radians(d0)); R13 = np.array([[c(a[2]), 0, s(a[2]) / e], [0, 1, 0], [-s(a[2]) * e, 0, c(a[2])]]); assert abs(dl(R23 @ R13 @ R12) - d0) < 1e-6, (dl(R23 @ R13 @ R12), d0)
    for s23 in (.45, .48, .5, .54, .56):
        S = sols(Oe, P, np.array([.3039, .0224, s23]), rng); out[f"s23_{s23}"] = sorted(S); print("sin^2 th23", s23, "delta solutions", sorted(S), "dchi2", {d: round(ddelta(d), 1) for d in sorted(S)})
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13006_lepton.json"), "w"), indent=1)
