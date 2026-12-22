"""Pass 13063: abelian anomalies of U(1)' (nine 27 hypers, charge +-1) and U(1)'' (six singlets, charge 2), T = 1 odd lattice a = (3,1):
a.b = -(1/6) sum q^2, b.b = (1/3) sum q^4.  Integer b exists?  If not, the U(1) is anomalous and must become massive (Stueckelberg via a
Green-Schwarz axion), as is standard for heterotic line bundles."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dot = lambda x, y: x[0] * y[0] - x[1] * y[1]; a = (3, 1); O = {}
for name, (n, q) in {"U(1)'": (9 * 27, 1), "U(1)''": (6, 2)}.items():
    ab = -n * q * q / 6; bb = n * q ** 4 / 3
    sol = [(b1, b2) for b1 in range(-60, 61) for b2 in range(-60, 61) if abs(dot(a, (b1, b2)) - ab) < 1e-9 and abs(dot((b1, b2), (b1, b2)) - bb) < 1e-9]
    O[name] = dict(a_dot_b=ab, b_dot_b=bb, integer_b=sol, massless_consistent=bool(sol))
print(O); json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13063.json"), "w"), indent=1)
