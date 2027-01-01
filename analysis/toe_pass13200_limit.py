"""Pass 13200 K: what happens when the second small number of class N goes to zero exactly.  exact mod p.
 charges: a coloured Higgs partner T couples to Q Q and u e (both have charge 2a), so T has charge -2a and its mate +2a; the doublets have charge +-h.  class N: a = 1, h = 4."""
import json
import toe_pass13197_higgs as H
import toe_pass13198_texture as X
import toe_pass13200_class as C
import toe_pass13200_parity as A
def look(extra, seed=31):
    r = X.build(1, set(C.FIVE) | set(extra), seed); q = A.charges(1, 4); assert (2 * q["Q"] - q["u"] - q["e"]) % 5 == 0 and (q["Q"] + q["L"] - q["u"] - q["d"]) % 5 == 0
    s = H.spectrum(r)["higgs"]; return dict(smooth=not sum(r.dims(7)), families=r.dims(3), higgs=s, doublet_pairs=s[4], coloured_pairs=s[2 * q["Q"] % 5], stable=C.stable(r)[:2], tables=A.study(r, 1, 4)["tables"])
if __name__ == "__main__":
    o = [dict(off=nm, seed=s, **look(z, s)) for s in (31, 32, 33) for nm, z in (("none", []), ("second", [C.SECOND]), ("first", [C.SMALL]))]; [print(x) for x in o]; json.dump(o, open("../data/toe_pass13200_limit.json", "w"), indent=1)
