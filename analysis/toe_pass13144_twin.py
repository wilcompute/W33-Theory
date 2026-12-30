"""Pass 13144a: an electron without a twin.  Give every text its own set of directions (a frame) and let the wave carry four numbers at each text:
H = sum over pairs w [ i a.e/(2L) + r b/(2L) (hop - stay) ] + m b,  a, b = Dirac's matrices, e = direction of the pair (Wilson 1974, here on A15).
1) slow waves at k -> 0 and in the whole cell of wave numbers; speed in several directions;  2) hollow: places per level;
3) free choice of the frame at each text: levels unchanged;  4) round world of 5880 texts: Dirac levels 1.5/R, 2.5/R with 4 and 12 places
(two spin senses x both chiralities);  5) charge from the filled sea with this electron."""
import json
import sys

import numpy as np
from scipy.sparse import coo_matrix, csc_matrix, diags, kron
from scipy.sparse.linalg import eigsh
from toe_pass13140_cell import cell
from toe_pass13142_flight import bonds
from toe_pass13143_charge import grid
from toe_pass13143_shells import level

s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1.0 + 0j, -1])]
al = np.array([np.kron(s[0], q) for q in s])
be = np.kron(s[2], np.eye(2))
B, K, F, _ = bonds("A15")
AB = np.array([[b[0], b[1]] for b in B])
E = np.array([F[b[1]] + b[2:] - F[b[0]] for b in B])
L = np.linalg.norm(E, axis=1)
# one weight per kind of pair (its length), so that sum w e e = 1 at every text on average
C = np.zeros(len(L)) + 2 * K / (L**2).sum() * 3  # each pair is seen from both ends: sum_j w e_i e_j = 2 delta gives speed 1
M2 = np.einsum("p,pi,pj->ij", C, E, E) / K


def bloch(k, m, r=1.0):
    H, dH = np.zeros((4 * K, 4 * K), complex), np.zeros((4 * K, 4 * K), complex)
    for (a, b), e, w, l in zip(AB, E, C, L):
        z = np.exp(1j * (e @ k))
        h = w * (-1j * np.tensordot(e, al, 1) - r * l * be) / 2
        H[4 * a : 4 * a + 4, 4 * b : 4 * b + 4] += h * z * 1
        dH[4 * a : 4 * a + 4, 4 * b : 4 * b + 4] += 1j * e[0] * h * z
        H[4 * a : 4 * a + 4, 4 * a : 4 * a + 4] += r * w * l * be / 2
    H += m * np.kron(np.eye(K), be)
    return H, dH


def torus_H(n, mass, frames=None):
    G = np.array(list(np.ndindex(n, n, n)))
    num = lambda g, p: ((g[:, 0] % n * n + g[:, 1] % n) * n + g[:, 2] % n) * K + p
    N = n**3 * K
    H = csc_matrix((4 * N, 4 * N), dtype=complex)
    I, J, V = [], [], []
    for (a, b), e, w, l, bb in zip(AB, E, C, L, B):
        h = w * (-1j * np.tensordot(e, al, 1) - l * be) / 2
        i, j = num(G, a), num(G + bb[2:], b)
        for x in range(4):
            for y in range(4):
                if h[x, y]:
                    I.append(4 * i + x), J.append(4 * j + y), V.append(np.full(len(i), h[x, y]))
    H = coo_matrix((np.concatenate(V), (np.concatenate(I), np.concatenate(J))), shape=(4 * N, 4 * N)).tocsc()
    st = np.bincount(AB[:, 0], C * L / 2, K)
    X = (np.repeat(G, K, 0) + np.tile(F, (n**3, 1))) % n
    H = H + kron(diags(np.tile(st, n**3) + mass(X)), be).tocsc()
    if frames is not None:
        q = frames.normal(size=(N, 4))
        q /= np.linalg.norm(q, axis=1)[:, None]
        U = np.array([np.kron(np.eye(2), x[0] * np.eye(2) + 1j * sum(x[c + 1] * s[c] for c in range(3))) for x in q])
        from scipy.sparse import block_diag

        U = block_diag(U).tocsc()
        H = U @ H @ U.conj().T
    return H, X


def sphere_world(path):
    """texts of a round world placed on a three-sphere by its four lowest waves; spin carried along great arcs"""
    e = np.array([list(map(int, x.split())) for x in open(path).read().strip().split("\n")[1:]])[:, :2]
    n = e.max() + 1
    A = coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(n, n))
    A = (A + A.T).tocsr()
    v = eigsh(diags(np.asarray(A.sum(1)).ravel()) - A, 5, sigma=-1e-3)[1][:, 1:]
    x = v * np.sqrt(n)
    rad = np.linalg.norm(x, axis=1)
    x = x / rad[:, None]
    i, j = np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]]
    # unit quaternions: g = conj(x_i) x_j = cos t + n sin t
    a, b = x[i], x[j]
    re = (a * b).sum(1)
    im = a[:, :1] * b[:, 1:] - b[:, :1] * a[:, 1:] - np.cross(a[:, 1:], b[:, 1:])
    t = np.arctan2(np.linalg.norm(im, axis=1), re)
    u = im / np.linalg.norm(im, axis=1)[:, None]
    out = {}
    w = 6 * n / (t**2).sum()
    for sg in (-1, 1)[: int(sys.argv[3])]:
        S = np.einsum("pc,cxy->pxy", u, np.array(s))
        U = np.cos(t / 2)[:, None, None] * np.eye(2) + sg * 1j * np.sin(t / 2)[:, None, None] * S
        SU = np.einsum("pxy,pyz->pxz", S, U)
        h = np.zeros((len(t), 4, 4), complex)
        hop = -1j * w / 2 * t[:, None, None] * SU
        wil = -w / 2 * t[:, None, None] * U
        h[:, :2, 2:] = h[:, 2:, :2] = hop
        h[:, :2, :2], h[:, 2:, 2:] = wil, -wil
        I = (4 * i[:, None, None] + np.arange(4)[None, :, None]).repeat(4, 2)
        J = (4 * j[:, None, None] + np.arange(4)[None, None, :]).repeat(4, 1)
        H = coo_matrix((h.ravel(), (I.ravel(), J.ravel())), shape=(4 * n, 4 * n)).tocsc()
        st = np.bincount(i, w * t / 2, n)
        H = H + kron(diags(st), be).tocsc()
        assert abs(H - H.conj().T).max() < 1e-12
        z = np.sort(np.abs(eigsh(H.tocsc(), 20, sigma=0.3, return_eigenvectors=False)))
        out[sg] = z.tolist()
        print("round world, sense", sg, z.round(4).tolist(), "scatter of radius", round(float(rad.std() / rad.mean()), 4), flush=True)
    return out


if __name__ == "__main__":
    what = sys.argv[1]
    out = {}
    if what == "wave":
        print("sum w e e", M2.round(6).tolist())
        for u in ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 2, 3)):
            u = np.array(u) / np.linalg.norm(u)
            e = np.sort(abs(np.linalg.eigvalsh(bloch(1e-3 * u, 0)[0])))
            out[str(u.round(3).tolist())] = [(e[:4] / 1e-3).tolist(), float(e[4])]
            print("speeds", (e[:4] / 1e-3).round(5), "next level", e[4].round(3))
        g = np.linspace(0, 2 * np.pi, 13)[:12]
        q = [(np.sort(abs(np.linalg.eigvalsh(bloch(np.array([a, b, c]), 0)[0])))[0], a, b, c) for a in g for b in g for c in g]
        q.sort()
        out["slow_points"] = [list(map(float, x)) for x in q[:4]]
        print("lowest over the cell", np.round(q[:4], 3).tolist())
        # charge
        ms = [0.4, 0.2, 0.1, 0.05]
        kk, wk = grid(10)
        tot = np.zeros(len(ms))
        for i in range(10):
            for j in range(10):
                for l in range(j + 1):
                    k = np.array([kk[i], kk[j], kk[l]])
                    for z, m in enumerate(ms):
                        H, dH = bloch(k, m)
                        e, U = np.linalg.eigh(H)
                        h = 2 * K
                        M = U[:, h:].conj().T @ dH @ U[:, :h]
                        tot[z] += 8 * (1 if l == j else 2) * wk[i] * wk[j] * wk[l] * (abs(M) ** 2 / (e[h:, None] - e[None, :h]) ** 3).sum()
        inv = 2 * tot / (2 * np.pi) ** 3
        th = 1 / (6 * np.pi**2)
        c = inv - th * np.log(1 / np.array(ms))
        out["charge"] = dict(m=ms, inv=inv.tolist(), slope=(np.diff(inv) / np.log(2)).tolist(), theory=th, constant=c.tolist())
        F_ = [(1, 1, 0.000511), (1, 1, 0.10566), (1, 1, 1.777), (2 / 3, 3, 0.3), (2 / 3, 3, 1.5), (2 / 3, 3, 173), (1 / 3, 3, 0.3), (1 / 3, 3, 0.5), (1 / 3, 3, 4.8)]
        M = 1.2209e19
        one = 4 * np.pi * sum(a * a * b * (c[-1] + th * np.log(M / m)) for a, b, m in F_)
        out["one_over_alpha"] = [float(4 * np.pi * (c[-1] + th * np.log(M / 0.000511))), float(one), float(one - 7 / (2 * np.pi) * np.log(M / 80.4))]
        print(out["charge"], out["one_over_alpha"])
    if what == "hollow":
        n, R, m = 6, 2.35, 2.04
        f = lambda X: (np.linalg.norm(X - n / 2, axis=1) > R) * m
        H, _ = torus_H(n, f)
        e = np.sort(eigsh(H, 14, sigma=1.95 / R, return_eigenvectors=False))
        H, _ = torus_H(4, lambda X: 0.5 + 0 * X[:, 0])
        a = np.sort(eigsh(H, 10, sigma=0.3, return_eigenvectors=False))
        H, _ = torus_H(4, lambda X: 0.5 + 0 * X[:, 0], np.random.default_rng(1))
        b = np.sort(eigsh(H, 10, sigma=0.3, return_eigenvectors=False))
        out = dict(levels_times_radius=(e * R).tolist(), smooth={x: level(l, u, m, R) * R for x, l, u in (("s1/2", 0, 1), ("p3/2", 1, 1), ("p1/2", 1, 0))}, frame_change=float(abs(a - b).max()))
        print({x: np.round(y, 4).tolist() if not isinstance(y, dict) else y for x, y in out.items()})
    if what == "round":
        out = {str(a): b for a, b in sphere_world(sys.argv[2]).items()}
        what += "_" + sys.argv[4]
    json.dump(out, open(f"../data/toe_pass13144_twin_{what}.json", "w"), indent=1)
