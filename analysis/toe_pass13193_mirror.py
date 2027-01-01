"""Pass 13193 A: check of the all-order claim of 13192 with explicit ten dimensional gamma matrices.
 directions 0-3 ours, 4 = circle, 5 6 7 free, 8 9 = plane of the height field.  masses of a ten dimensional Majorana-Weyl spinor without labels = internal three-forms.  which survive: J' (rotation 89), rotation of 567, the mirror (reflect 4 and 9, with E8 root reversal, which is +1 on the label-neutral mass), and space parity x reflect 5?
 then size of what is allowed: it is odd under turn -> -turn and odd under plane orientation, so it needs the signed part of the contact: sum over matter of index x sin(k phase) x signed contact."""
import itertools, json, os, sys
import numpy as np
s0, s1, s2, s3 = np.eye(2), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1. + 0j, -1])
def K(*a):
    o = np.eye(1)
    for x in a: o = np.kron(o, x)
    return o
E = [K(*[s3] * i, s, *[s0] * (4 - i)) for i in range(5) for s in (s1, s2)]; G = [1j * E[0]] + E[1:]; ETA = np.array([-1] + [1] * 9)   # G0^2 = -1
CH = np.linalg.multi_dot(G)
def conj():                                                               # C with C G C^-1 = - G^T
    C = np.eye(32, dtype=complex)
    for A in [g for g in G if np.allclose(g.T, g)]: C = C @ A
    for cand in (C, C @ CH): 
        for e in (1, -1):
            if all(np.allclose(cand @ g @ np.linalg.inv(cand), e * g.T) for g in G): yield cand, e
def forms():
    w, v = np.linalg.eigh(CH); P = v[:, w > 0]; out = {}
    for C, e in conj():
        for n in (1, 3):
            for I in itertools.combinations(range(4, 10), n): M = P.T @ C @ np.linalg.multi_dot([np.eye(32), *[G[i] for i in I]]) @ P; out[(e, I)] = (float(np.abs(M).max()), bool(np.allclose(M, -M.T)))
    return out
def sign(I, refl): return (-1) ** len(set(I) & set(refl))
def survive():
    F = list(itertools.combinations(range(4, 10), 3)); J = [I for I in F if len({8, 9} & set(I)) != 1]; S = [I for I in J if len({5, 6, 7} & set(I)) in (0, 3)]; M = [I for I in S if sign(I, (4, 9)) == 1]; return len(F), J, S, M, {str(I): sign(I, (4,)) for I in M}
if __name__ == "__main__":
    f = forms(); ok = [k for k, v in f.items() if v[0] > 1e-9 and v[1]]; print("allowed by statistics:", len([k for k in ok if len(k[1]) == 3]), "three-forms,", len([k for k in ok if len(k[1]) == 1]), "vectors"); n, J, S, M, T = survive(); print(n, "-> J'", len(J), "-> rotation 567", S, "-> mirror", M, "sign under turn reversal alone", T)
    import toe_pass13186_full as F; import toe_pass13187_parent as P; import toe_pass13189_label as B; import toe_pass13191_full as A
    o = dict(forms=n, left=[list(i) for i in M]); rows = []
    for z in json.load(open("../data/toe_pass13191_full.json"))["turns"]:
        t = np.array(z["t"]); pr = F.ROOT @ t / 2 / np.pi; un = abs(pr - np.round(pr)) < .008; fi, r = B.index(un & B.HH); m = A.g2 * 2 * np.pi * z["f"] ** 2 * 9 / 7 * .207 ** 2; W = P.E8[78:159].reshape(27, 3, 8); sg = (7 * W @ P.A1 + 2 * W @ P.A2) / 18; k = np.arange(1, 400)[:, None]; tot = 0.
        for j, x in enumerate((.4, -.4, 0.)): ph = F.W27 @ t / 2 / np.pi + x; tot = tot + ((np.sin(2 * np.pi * k * ph) / k ** 2).sum(0) * sg[:, j]) @ fi
        rows.append(dict(f=z["f"], contact=m, loop_number=(abs(tot) * m / 3).tolist())); print(z["f"], "contact %.1e" % m, "k about", np.round(rows[-1]["loop_number"], 5))
    o["size"] = rows; json.dump(o, open("../data/toe_pass13193_mirror.json", "w"), indent=1)
