"""Pass 13012, part 4.  The only embedding with affordable multiplets: D and a heavy lepton doublet in one 10.  Computed lepton leg K_e + K_n/2 (no vertex).  Which x_e/x_d at L is needed (SO(10) gives 1)?  c = 3."""
import toe_pass13011_rge as RG, toe_pass13011_single as S
from toe_pass13011_single import *
_fr = S.fr
def jj(q):
    k, xd, xn, L = q; RG.AE[:] = (1., .5); S.fr = lambda y, x, xn_, sg, L_, c, te, O, LT, rat: _fr(y, x, xn_, sg, L_, c, te, O, LT, (rat[0], k, 1)); o = S.job((xd, xn, L, 3, .01, .55))[1]
    return o and dict(ratio=k, xd=xd, xn=xn, L=L, chi2=o["chi2"], gamma=o["abg"][2], Vus=o["Vus"], res=o["res"])
if __name__ == "__main__":
    with Pool(8) as P: O = [o for o in P.imap(jj, [(k, .4, xn, L) for L in (3e16, 2e17) for xn in (.1, .6) for k in (1., 1.06, 1.1, 1.14, 1.18, 1.22)]) if o]
    for o in O: print(f"L {o['L']:.0e} xn {o['xn']} x_e/x_d {o['ratio']}: chi2 {o['chi2']:.1f} gamma {o['gamma']:.1f} Vus {o['Vus']:.4f}")
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13012_doublet.json"), "w"), indent=1, default=float)
