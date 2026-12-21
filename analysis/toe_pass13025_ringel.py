"""Pass 13025, part B.  The genus formulas of the Csaszar (h = (v-3)(v-4)/12) and Szilassi (h = (f-4)(f-3)/12) polyhedra
(Ringel-Youngs neighbourly embeddings; corpus BT1642 applies them to W33, v = 40 -> h = 111) against the Eisenstein family.
(i) integrality <=> v = 0,3,4,7 mod 12 <=> [v = 0,1 mod 3] and [v = 0,3 mod 4];  (ii) v = 0,1 mod 3 is exactly the set of residues of
Eisenstein norms b^2+bc+c^2 mod 3;  (iii) the torus (h = 1) case is only v = 7 = N(2+zeta), and part A shows that K7 map is the
Eisenstein quotient {3,6}_(2,1);  (iv) the hexagonal maps of our flux tori ({3,6}_(3,0), 9 vertices; {3,6}_(2,2), 12 vertices) are not
neighbourly: 9 is not an allowed residue, and 12 gives h = 6, not 1."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
allowed = sorted({v % 12 for v in range(200) if (v - 3) * (v - 4) % 12 == 0})
split = sorted({v % 12 for v in range(200) if v % 3 in (0, 1) and v % 4 in (0, 3)})
norms3 = sorted({(b * b + b * c + c * c) % 3 for b in range(9) for c in range(9)})
norms12 = sorted({(b * b + b * c + c * c) % 12 for b in range(24) for c in range(24)})
genus = {v: (v - 3) * (v - 4) // 12 for v in (3, 4, 7, 9, 12, 40) if (v - 3) * (v - 4) % 12 == 0}
O = dict(allowed_mod12=allowed, crt_split=split, equal=allowed == split, eisenstein_norms_mod3=norms3, eisenstein_norms_mod12=norms12,
         genus=genus, torus_only_v7=[v for v in range(3, 200) if (v - 3) * (v - 4) == 12], nine_allowed=(9 - 3) * (9 - 4) % 12 == 0)
for k, x in O.items(): print(k, x)
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13025_ringel.json"), "w"), indent=1)
