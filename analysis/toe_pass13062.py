"""Pass 13062: Green-Schwarz for the full gauge group E6 x U(1)' x E7 x U(1)'' with T = 1 (odd lattice diag(1,-1), a = (3,1)).
Kumar-Morrison-Taylor (arXiv:1008.1062) coefficients: E6: lambda 6, A_27 1, C_27 1/12, A_78 4, C_78 1/2; E7: lambda 12, A_133 3, C_133 1/6
(no hypers charged under E7 here).  Find integer b for each factor and one j with j.j > 0, j.a < 0, j.b_i > 0; gravitational count
H - V + 29 T = 273 with V = 78 + 133 + 2, charged H = 9 x 27 + 6."""
import itertools, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dot = lambda x, y: x[0] * y[0] - x[1] * y[1]; a = (3, 1)
def solve(ab, bb):
    return [(b1, b2) for b1 in range(-20, 21) for b2 in range(-20, 21) if dot(a, (b1, b2)) == ab and dot((b1, b2), (b1, b2)) == bb]
bE6 = solve(1 * (4 - 9), round(36 / 3 * (9 / 12 - 1 / 2)))
bE7 = solve(2 * 3, round(144 / 3 * (0 - 1 / 6)))
js = [(j1, j2) for j1 in range(-12, 13) for j2 in range(-12, 13) if dot((j1, j2), (j1, j2)) > 0 and dot((j1, j2), a) < 0
      and any(dot((j1, j2), b) > 0 for b in bE6) and any(dot((j1, j2), b) > 0 for b in bE7)]
V = 78 + 133 + 2; H = 273 - 29 + V; Hch = 9 * 27 + 6
O = dict(b_E6=bE6, b_E7=bE7, j_example=js[0] if js else None, n_j=len(js), H=H, H_charged=Hch, H0=H - Hch)
print(O); json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13062.json"), "w"), indent=1)
