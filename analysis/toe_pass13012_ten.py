"""Pass 13012, part 2.  Down and lepton partner in one 10 of SO(10): D (3,1,1) and a heavy lepton doublet pair (1,2,2).  Then x_e = x_d exactly at L, the vector (SO(10) singlet) couples to both with equal strength, and the up partner (45 or 54) has its own coupling, its own blind mass and, technically natural, no vector.
 Free: x_u, x_d = x_e, x_n (N is a separate singlet).  Fit chi2(x_n): can the neutrino coupling supply the missing 14% in m_tau/m_b?  c = 3, r free.
 Lepton leg: E singlet (K_e/2 - 3/2 K_n) is the computed case; heavy doublet: own leg K_e (loop over SU(2)_R doublet), neutrino vertex not computed here -> two limits (+1/2: no vertex part, -3/2: as for E)."""
import toe_pass13011_rge as RG
from toe_pass13011_single import *
def j(q):
    ae, xu, xd, xn, L, te = q; RG.AE[:] = ae; o = job((xd, xn, L, 3, te, xu))[1]
    return None if o is None else dict(ae=ae, xu=xu, xd=xd, xn=xn, L=L, te=te, chi2=o["chi2"], res=o["res"], gamma=o["abg"][2], Vus=o["Vus"], r=o["r"], rho=o["mus"][1] / o["mus"][0], xu_v=o["xu_v"], sg=o["sg"], delta=o["delta"], y=o["y"])
if __name__ == "__main__":
    Q = [((.5, -1.5), .55, xd, xn, L, te) for L in (3e16, 2e17) for xd in (.3, .5) for xn in (.3, .8, 1.1, 1.4, 1.7, 2.) for te in (.01,)] + [(ae, .55, .4, xn, 2e17, .01) for ae in ((1., -1.5), (1., .5)) for xn in (.3, 1.1, 1.4, 1.7)]
    with Pool(8) as P: O = [o for o in P.imap(j, Q) if o]
    for o in O: print(f"leg {o['ae']} L {o['L']:.0e} xd=xe {o['xd']} xn {o['xn']}: chi2 {o['chi2']:.1f} r {o['r']:.3f} rho {o['rho']:.2f} gamma {o['gamma']:.1f} Vus {o['Vus']:.4f} res {o['res']}")
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13012_ten.json"), "w"), indent=1, default=float)
