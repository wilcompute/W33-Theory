"""Pass 13122c: how firmly does the static state hold together?  On the legal cuts the law of 13121 is, after undoing the meetings, half the graph Laplacian of the
cut graph (13121 proof; uniqueness with penalties: other track, L44).  Its second level is the least cost of disturbing the history.  Line of n places, T layers."""
import json, numpy as np
from scipy.sparse import csr_matrix, diags
from scipy.sparse.linalg import eigsh


def gap(n, T):
    G = {(x, t) for t in range(T) for x in range(n - 1) if (x + t) % 2 == 0}
    def nxt(k):
        for x in range(n):
            t = k[x]
            if t == T: continue
            if (x, t) in G:
                if k[x + 1] == t: yield k[:x] + (t + 1, t + 1) + k[x + 2:]
            elif (x - 1, t) not in G: yield k[:x] + (t + 1,) + k[x + 1:]
    s = (0,) * n; I = {s: 0}; st = [s]; E = []
    while st:
        k = st.pop()
        for q in nxt(k):
            if q not in I: I[q] = len(I); st.append(q)
            E.append((I[k], I[q]))
    a, b = np.array(E).T; m = len(I); A = csr_matrix((np.ones(len(a)), (a, b)), shape=(m, m)); A = A + A.T; L = (diags(np.asarray(A.sum(1)).ravel()) - A) / 2
    w = np.linalg.eigvalsh(L.toarray())[:3] if m < 1500 else np.sort(eigsh(L.tocsc(), 3, sigma=-1e-3, which="LM")[0]); return dict(places=n, layers=T, cuts=m, ground=float(w[0]), gap=float(w[1]))


if __name__ == "__main__":
    R = [gap(n, T) for n, T in [(3, T) for T in (4, 8, 16, 32, 64)] + [(4, T) for T in (4, 8, 16, 32, 64)] + [(6, T) for T in (4, 8, 16, 32)] + [(8, 8), (8, 16), (10, 8), (12, 6), (12, 12)]]
    json.dump(R, open("data/toe_pass13122_gap.json", "w"), indent=1)
    for r in R: print(r["places"], r["layers"], r["cuts"], f'{r["gap"]:.5f}', "gap*T^2", round(r["gap"] * r["layers"]**2, 3))
