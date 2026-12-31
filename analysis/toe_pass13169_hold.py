"""Pass 13169 D: information that holds together.  A sign counts only if its bundle is bound.  Without a tying force equal charges push apart: only single particles and pairs of
opposite charge stay, so the number of signs is the number of different charges.  With a tying force bundles become drops.  Drop energy (measured numbers of our nuclei):
E = av A - as A^(2/3) - ac Z(Z-1)/A^(1/3) - aa (A-2Z)^2/A + pairing.  odd = parts that shun each other (odd number of colours); even = parts that do not: no aa term, no pairing.
Counted: (Z,A) with positive separation energies for one and two parts and for a helium drop, and Z^2/A < 50 (no instant splitting)."""
import json
import numpy as np
av, as_, ac, aa, ap = 15.75, 17.8, .711, 23.7, 11.2
Z, N = np.meshgrid(np.arange(0, 221), np.arange(0, 421), indexing="ij"); A = Z + N


def B(odd):
    with np.errstate(all="ignore"):
        b = av * A - as_ * A ** (2 / 3) - ac * Z * (Z - 1) / A ** (1 / 3) - (aa * (A - 2 * Z) ** 2 / A + 0 if odd else 0)
        if odd: b = b + ap / np.sqrt(A) * ((Z % 2 == 0) & (N % 2 == 0)) - ap / np.sqrt(A) * ((Z % 2 == 1) & (N % 2 == 1))
    return np.where(A < 4, np.where(A == 0, 0, -1.), b)


def count(odd, top=300):
    b = B(odd); ok = np.zeros(b.shape, bool); s = lambda i, j: b[i:, j:] - b[:b.shape[0] - i, :b.shape[1] - j]
    ok[2:, 2:] = (s(1, 0)[1:, 2:] > 0) & (s(0, 1)[2:, 1:] > 0) & (s(2, 0)[:, 2:] > 0) & (s(0, 2)[2:, :] > 0); ok &= (b > 0) & (Z ** 2 < 50 * np.maximum(A, 1)) & (A <= top) & (Z > 0)
    return int(ok.sum()), int(ok.any(1).sum()), int(Z[ok].max())


if __name__ == "__main__":
    o = {t: count(True, t) for t in (300, 400)}; e = {t: count(False, t) for t in (300, 400)}; laws = []
    for name, c, signs in (("SU(2)xU(1), nothing ties", 4, 5), ("SU(2)xSU(2)xU(1), two colours", 7, e[300][0]), ("SU(3)xSU(2)xU(1), three colours", 12, o[300][0]), ("SU(4)xU(1) to three colours", 16, o[300][0])):
        laws.append(dict(law=name, carriers=c, signs=signs, bits=float(np.log2(signs)), per_carrier=float(np.log2(signs) / c)))
    out = dict(odd={k: dict(kinds=v[0], elements=v[1], heaviest_Z=v[2]) for k, v in o.items()}, even={k: dict(kinds=v[0], elements=v[1], heaviest_Z=v[2]) for k, v in e.items()}, laws=laws)
    # what the drop of even parts prefers: share of charged parts at A=60 and 200
    out["preferred_charge"] = {str(a): dict(odd=int(np.argmax([B(True)[z, a - z] for z in range(1, a)]) + 1), even=int(np.argmax([B(False)[z, a - z] for z in range(1, a)]) + 1)) for a in (16, 60, 200)}
    # carriers of the law turn parts into each other: at each weight only the best charge stays
    def stay(odd):
        b = B(odd); q = set()
        for a in range(4, 301):
            z = max(range(0, min(a, 220) + 1), key=lambda z: b[z, a - z]);
            if b[z, a - z] > 0 and z ** 2 < 50 * a: q.add(int(z))
        return sorted(q)
    so, se = stay(True), stay(False); out["elements_that_stay"] = dict(odd=len(so), odd_max=max(so), even=len(se), even_list=se)
    for l, n_ in zip(laws, (5, len(set(se) - {0}), len(so), len(so))): l["settled_signs"] = n_; l["settled_bits"] = float(np.log2(max(n_, 1))); l["settled_per_carrier"] = l["settled_bits"] / l["carriers"]
    json.dump(out, open("../data/toe_pass13169_hold.json", "w"), indent=1); print(out["elements_that_stay"]); [print(l) for l in laws]
