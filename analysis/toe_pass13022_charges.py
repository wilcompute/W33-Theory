"""Pass 13022, part 1c.  Answer to the review (F1): a concrete charge assignment that protects equal couplings.
Z3 twist charge of the T^2/Z3 orbifold (point-group rule, sum of twists = 0 mod 3), families at fixed points:
  psi (16, theta) 1;  X (10) 2;  X~ (45) 2;  phi (16_H, bulk) 0;  Sigma (45 B-L, bulk) 0;  flavons s (10 masses), t (45 masses), a (arrow): 2.
Partner masses X X s, X~ X~ t, arrow X X a Sigma are fixed-point couplings (Delta(54) tensors of part 2).  Enumerate every monomial
psi X phi * (flavons)^n and psi X~ phi * (flavons)^n up to n = 4 and report the first allowed order per flavon content.
Then the size of the resulting family-dependent coupling, RELATIVE to x (review: delta x_D / x_D is what enters theta), with the
fitted scales: t ~ M_U1 = 1.75e17 GeV, s ~ M_D1, a ~ arrow mass in M_D, cutoff M_Pl = 2.4e18 GeV."""
import itertools, json, math, os
import numpy as np
from toe_pass13022_protect import S, MD, xu, xd, ROOT
q = dict(psi=1, X=2, Xt=2, phi=0, Sigma=0, s=2, t=2, a=2)
need = {"psi X phi": ["psi", "X", "phi"], "psi X~ phi": ["psi", "Xt", "phi"], "X X s": ["X", "X", "s"], "X~ X~ t": ["Xt", "Xt", "t"],
        "X X a Sigma": ["X", "X", "a", "Sigma"], "X X a (leptons)": ["X", "X", "a"]}
ok = lambda f: sum(q[x] for x in f) % 3 == 0
O = {"required": {k: ok(v) for k, v in need.items()}}
first = {}
for base in ("psi X phi", "psi X~ phi"):
    for n in range(1, 5):
        for combo in itertools.combinations_with_replacement("sta", n):
            if ok(need[base] + list(combo)) and (base, "".join(sorted(set(combo)))) not in first: first[(base, "".join(sorted(set(combo))))] = n
O["first_order"] = {f"{b} x {c}": n for (b, c), n in first.items()}
# direct Yukawas that would spoil Nelson-Barr
O["psi psi phi phi"] = {n: ok(["psi", "psi", "phi", "phi"] + ["s"] * n) for n in range(4)}
MPL = 2.4e18; t_ = np.diag(S).max(); s_ = abs(np.diag(MD)).max(); a_ = np.abs(MD - np.diag(np.diag(MD))).max()
sz = dict(t=t_ / MPL, s=s_ / MPL, a=a_ / MPL)
rel = {}
for (b, c), n in first.items():
    x = xd if b == "psi X phi" else xu
    # dominant allowed monomial with this flavon content at order n: the largest flavon fills the remaining powers
    worst = max(np.prod([sz[f] for f in combo]) for combo in itertools.combinations_with_replacement("sta", n) if set(combo) == set(c))
    rel[f"{b} x {c}"] = worst / x
O["relative_size"] = rel; O["scales_over_MPl"] = sz
for k, v in O.items(): print(k, v)
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13022_charges.json"), "w"), indent=1, default=float)
