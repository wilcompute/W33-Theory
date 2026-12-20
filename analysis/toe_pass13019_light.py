"""Pass 13019, part 2.  Idea of the user: the primordial electron charge comes from light.  Exact mechanism: the chiral anomaly.  Helical hypercharge fields change the number of right-handed electrons:
    d n_eR/dt = (alpha_Y/pi) E.B ,  dh/dt = -2 E.B   ->   n_eR + (alpha_Y/2 pi) h = const .
 Needed: n_eR/s = 8.2e-10 (Pass 13017) before/while nu_R1 washes in B-L at T = 2-4e5 GeV.  (Anomaly source for wash-in: Domcke et al. 2011.09347, 2210.06412.)
 (a) helicity and energy needed;  (b) survival: if the field diffuses (k^2/sigma > H) the charge goes back;  (c) relic field today with h conserved and the turbulence relation B = 5e-15 G (lambda/pc);
 (d) source: CP-odd scalar phi with coupling (alpha_Y/4 pi)(phi/f) B B~ in the plasma: growth (c k - k^2)/sigma, c = (alpha_Y/pi) phidot/f, maximum c^2/(4 sigma) > H."""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); MP = 1.22e19
def numbers(T=3e5, ne=8.2e-10, gs=106.75):
    aY = 1 / (98.4 - 41 / (12 * math.pi) * 2 * math.log(T / 91.19) * .5 * 2 / 2 * 1.); aY = 1 / (98.4 - 41 / (12 * math.pi) * math.log(T / 91.19)); s = 2 * math.pi**2 / 45 * gs * T**3; H = 1.66 * math.sqrt(gs) * T**2 / MP; rho = math.pi**2 / 30 * gs * T**4; h = 2 * math.pi / aY * ne * s; sig = 70 * T; kd = math.sqrt(sig * H); o = dict(T=T, alpha_Y_inv=1 / aY, h_over_s=h / s, H=H, kd_over_T=kd / T, frac_at_kd=h * kd / 2 / rho, frac_at_H=h * H / 2 / rho, B_at_kd=math.sqrt(h * kd), EB=ne * s * H * 3 * math.pi / aY)
    s0 = 2891.; hb = 1.973e-14; h0 = o["h_over_s"] * s0 * hb**3; pc = 3.086e18 / hb; G = 1.95e-20; b = (h0 * 5e-15 / (G * G * pc))**(1 / 3); o.update(B0_gauss=b, lambda0_pc=b / 5e-15)
    c = math.sqrt(4 * sig * H); o.update(phidot_over_f=c * math.pi / aY, f_max=math.sqrt(2 * rho) / (c * math.pi / aY)); return o
if __name__ == "__main__":
    O = [numbers(T) for T in (2e5, 3e5, 4e5, 1e6)]; [print({k: f"{v:.2e}" for k, v in o.items()}) for o in O]; json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13019_light.json"), "w"), indent=1)
