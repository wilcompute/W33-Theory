"""Pass 13067: anomalous U(1)' and U(1)'' (Pass 13063).  Dine-Seiberg-Witten Fayet-Iliopoulos term xi = g^2 Tr Q M_P^2 / (192 pi^2)
(4D after compactification; Tr Q over all charged chiral states) and the Stueckelberg mass M ~ g sqrt(xi) / ... ~ g^2 sqrt(Tr Q/(192 pi^2)) M_P.
U(1)': 9 x 27 states with charge +-1 -> 4D chiral index per hyper (Pass 13050: 3 tens, 3 singlets, charges -1 and +... ) -- use |Tr Q| = 9 x
(3 x 10 + 3 x 1) as the scale; U(1)'': six singlets of charge 2 -> Tr Q = 12.  g^2 = 4 pi / 25 to 4 pi / 45."""
import json, math
MP = 2.435e18; O = {}
for name, trq in {"U(1)'": 9 * (3 * 10 + 3 * 1), "U(1)''": 12}.items():
    for ia in (25, 45):
        g2 = 4 * math.pi / ia; xi = g2 * trq * MP ** 2 / (192 * math.pi ** 2)
        O[f"{name}, 1/alpha={ia}"] = dict(TrQ=trq, sqrt_xi=math.sqrt(xi), mass=math.sqrt(2 * g2 * xi))
for k, v in O.items(): print(f"{k}: Tr Q = {v['TrQ']}, sqrt(xi) = {v['sqrt_xi']:.2e} GeV, vector mass ~ {v['mass']:.2e} GeV")
json.dump(O, open("data/toe_pass13067.json", "w"), indent=1)
