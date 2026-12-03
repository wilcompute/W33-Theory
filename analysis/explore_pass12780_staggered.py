r"""Pass 12780 (addendum, answering the other track's 2026-12-02i note): redo the isotropic-momentum census and the spin-2 stiffness ranks
with the STAGGERED half-angle derivative q_k = u^k - u^-k, u a primitive 2L-th root of unity (finite-field analogue of 2 sin(k/2), the
convention of their positive spin-2 comparator), instead of the centered w^k - w^-k used in explore_pass12780_isotropic/spin2_field.
The characteristic-3 diagonal argument (three equal-magnitude components: q.q = 3 q^2 = 0) is convention independent.
usage: py -3 analysis/explore_pass12780_staggered.py"""
import json, os, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
G = {"__file__": os.path.join(HERE, "explore_pass12780_spin2_field.py"), "__name__": "s"}
exec(open(os.path.join(HERE, "explore_pass12780_spin2_field.py"), encoding="utf-8").read().split(chr(10) + "fields = {")[0], G)
GF, primitive_root_of_order, K_matrix, rank_mod = G["GF"], G["primitive_root_of_order"], G["K_matrix"], G["rank_mod"]
fields = {"F7": (7, 1, [0, 1]), "F13": (13, 1, [0, 1]), "F5": (5, 1, [0, 1]), "F11": (11, 1, [0, 1]), "F9": (3, 2, [1, 0, 1]), "F27": (3, 3, [1, 2, 0, 1]), "F81": (3, 4, [2, 1, 0, 0, 1])}
out = []
for name, (p, m, poly) in fields.items():
    F = GF(p, m, poly); n = p ** m
    for L in [d for d in range(2, 14) if (n - 1) % (2 * d) == 0]:
        u = primitive_root_of_order(F, 2 * L); uinv = F.pow(u, 2 * L - 1)
        qk = [F.sub(F.pow(u, k), F.pow(uinv, k)) for k in range(L)]
        iso = tot = 0; ranks = {}
        do_rank = len(qk) ** 3 <= 3000
        for ks in itertools.product(range(L), repeat=3):
            q = [qk[k] for k in ks]
            if all(x == F.zero() for x in q): continue
            tot += 1; s = F.zero()
            for x in q: s = F.add(s, F.mul(x, x))
            iso += int(s == F.zero())
            if do_rank:
                rk = rank_mod(K_matrix(q, F), F); ranks[rk] = ranks.get(rk, 0) + 1
        out.append(dict(field=name, L=L, nonzero=tot, isotropic=iso, rank_histogram={str(k): v for k, v in sorted(ranks.items())} if do_rank else None))
        print(f"{name} L={L} (staggered): isotropic {iso}/{tot}; stiffness ranks {dict(sorted(ranks.items())) if do_rank else 'skipped'}", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12780_staggered.json"), "w"), indent=1)
