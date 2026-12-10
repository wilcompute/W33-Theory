r"""Pass 12831 -- gauge-boson contribution to the induced Newton constant on the spacetime-symmetric lattice.
Gauge fixing and ghosts are BRST exact, so the physical TT response is the correlator of the gauge-invariant Maxwell stress
tensor T_xy = sum_lambda F_x lambda F_y lambda (Euclidean; -dS/dh_xy).  Lattice F_mu nu(q) = s_mu A_nu - s_nu A_mu with
s_mu = exp(i q_mu) - 1, Feynman-gauge propagator <A_mu(q) A_nu(-q)> = delta_mu nu / D(q), D = sum |s_mu|^2.
chi(p) = mean_q sum_{l,l'} [ G_{xl,xl'}(q) G_{yl,yl'}(p-q) + G_{xl,yl'}(q) G_{yl,xl'}(p-q) ],  G = <F(k) F(-k)>.
Normalisation check: the same contraction code with <d_mu phi d_nu phi> = s_mu s_nu^* / D reproduces the scalar chi.
"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def grid(n):
    q = (np.arange(n) + 0.5) * 2 * np.pi / n
    return np.meshgrid(q, q, q, q, indexing="ij")
def s_of(Q): return [2j * np.sin(x / 2) for x in Q]      # symmetric (point-split) placement: no half-link phases
def GF(Q, mu, nu, rho, sg):
    s = s_of(Q); sc = [np.conj(x) for x in s]; D = sum(abs(x) ** 2 for x in s)
    d = lambda a, b: 1.0 if a == b else 0.0
    return (s[mu] * sc[rho] * d(nu, sg) - s[mu] * sc[sg] * d(nu, rho) - s[nu] * sc[rho] * d(mu, sg) + s[nu] * sc[sg] * d(mu, rho)) / D
def chi_gauge(pt, pz, n):
    Q = grid(n); Qp = [pt - Q[0], -Q[1], -Q[2], pz - Q[3]]          # p - q
    X, Y = 1, 2
    tot = 0
    for l in range(4):
        for lp in range(4):
            tot = tot + GF(Q, X, l, X, lp) * GF(Qp, Y, l, Y, lp) + GF(Q, X, l, Y, lp) * GF(Qp, Y, l, X, lp)
    return float(np.mean(tot).real)
def chi_scalar_contraction(pt, pz, n):
    Q = grid(n); Qp = [pt - Q[0], -Q[1], -Q[2], pz - Q[3]]
    def G(QQ, mu, nu):
        s = s_of(QQ); D = sum(abs(x) ** 2 for x in s)
        return s[mu] * np.conj(s[nu]) / D
    return float(np.mean(G(Q, 1, 1) * G(Qp, 2, 2) + G(Q, 1, 2) * G(Qp, 2, 1)).real)
res = {}; n = 24; e = 0.12
c0s = chi_scalar_contraction(0, 0, n); Bs = -(chi_scalar_contraction(0, e, n) - c0s) / e ** 2
c0g = chi_gauge(0, 0, n)
Bg_z = -(chi_gauge(0, e, n) - c0g) / e ** 2; Bg_t = -(chi_gauge(e, 0, n) - c0g) / e ** 2
res = dict(n=n, scalar_B=Bs, scalar_B_pass12830=0.002085777734910859, gauge_B_z=Bg_z, gauge_B_tau=Bg_t,
           gauge_c_g_squared=Bg_z / Bg_t, vector_over_scalar=Bg_z / Bs, continuum_heat_kernel_vector_over_scalar=-4.0)
f = json.load(open(os.path.join(ROOT, "data", "explore_pass12830_lattice_fermion_G.json")))
rho_w = f["explicit_model"]["weyl_scalar_equivalents_lattice"]; rho_v = res["vector_over_scalar"]
neq = 405 * (2 + rho_w) + 64 * (rho_v + rho_w)
res["explicit_model_all_lattice"] = dict(weyl=rho_w, vector=rho_v, scalar_equivalents=neq,
                                         Mbar_times_a=float(np.sqrt(neq * 16 * np.pi * Bs / (8 * np.pi))) if neq > 0 else None, link_Mbar_a=12.8)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12831_lattice_gauge_G.json"), "w"), indent=1)
