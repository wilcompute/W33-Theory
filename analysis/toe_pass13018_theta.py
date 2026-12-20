"""Pass 13018, part 1.  The crossed two-loop diagrams of the complete 45, computed instead of estimated.
 Fermion line  q_l - U_j - q - D_i (two external Higgs) - q' - Q_j' - q'_l , bosons crossed, external momentum zero.  K = k1 + k2, K-slash K-slash = K^2 gives (Euclidean)
     I(m_j, m_j'; M_i; mu) = M_i Int d4k1 d4k2 /pi^4  (k1.k2) / [ K^2 (K^2+M_i^2) (k1^2+m_j^2) (k2^2+m_j'^2) (k1^2+mu^2) (k2^2+mu^2) ]
 H_L diagram: U left, Q right.  H_R diagram: Q left, U right.  Sum over both with quartet q = W_lj W*_ij W_ij' W*_lj' :
     theta = C (x_u^2/16pi^2)^2 Im Sum q_{li jj'} M_l [ I(U_j,Q_j';M_i;mu_L) - I(U_j,Q_j';M_i;mu_R) ]
 EXACT consequences: zero if mu_L = mu_R (parity);  zero if M_U = M_Q for any mu (I symmetric in j,j', Im q antisymmetric).
 In Landau gauge the Goldstones of H_R are massless like H_L; mu_R up to the W_R mass 0.4 v' is taken as the parity breaking, mu_L = 0 (regulated)."""
import json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
from toe_pass13017_theta import fitted
GL = np.polynomial.legendre.leggauss
def grid(n, lo, hi): x, w = GL(n); t = .5 * (x + 1) * (hi - lo) + lo; return np.exp(t), w * .5 * (hi - lo)
def ang(a, b, Mi, n=96):
    """angular average (2/pi) Int sin^2 th dth of k1.k2 /[K^2 (K^2+Mi^2)] in four dimensions; Gauss-Chebyshev second kind"""
    i = np.arange(1, n + 1); c = np.cos(np.pi * i / (n + 1)); w = 2 / (n + 1) * np.sin(np.pi * i / (n + 1))**2; K2 = a[..., None]**2 + b[..., None]**2 + 2 * a[..., None] * b[..., None] * c; return (w * a[..., None] * b[..., None] * c / (K2 * (K2 + Mi * Mi))).sum(-1)
def closed(a, b, M):
    """same in closed form: <1/(a^2+b^2+M^2+2ab c)> = 2/(S+sqrt(S^2-4a^2b^2))"""
    s = a * a + b * b; D = np.abs(a * a - b * b); m = M * M; R = np.sqrt(D * D + 2 * m * s + m * m); gM = 2 / (s + m + R); dg = 2 * (1 + (2 * s + m) / (R + D)) / ((s + D) * (s + m + R))      # dg = (g(0) - g(m)) / m without cancellation
    return .5 * (gM - s * dg)      # k1.k2/(K^2(K^2+m)) = 1/2 [1/(K^2+m) - s (1/K^2 - 1/(K^2+m))/m]
def integrals(mU, mQ, MD, mus, n=220):
    lo, hi = math.log(min(mus[mus > 0].min(), 1e8) * 1e-3), math.log(max(mU.max(), mQ.max()) * 1e3); k, w = grid(n, lo, hi); A, B = np.meshgrid(k, k, indexing="ij"); out = np.zeros((len(mus), 3, 3, 3)); W = w[:, None] * w[None, :] * A**4 * B**4 * 4      # d4k/pi^2 = 2 k^3 dk x (average) -> 2 k^4 dln k
    for i, Mi in enumerate(MD):
        ker = closed(A, B, abs(Mi)) * Mi * W
        for m, mu in enumerate(mus): p = 1 / (k * k + mu * mu); out[m, :, :, i] = np.einsum("ab,ja,kb->jk", ker, p / (k * k + mU[:, None]**2), p / (k * k + mQ[:, None]**2))
    return out
def theta(S, MD, xu, v, rQ, muR, C=4., n=220):
    md, U = np.linalg.eigh(MD); W = U.conj().T; mU = np.sqrt(np.diag(S)**2 + (xu * v)**2 * np.array([0, 0, 1.])); mQ = np.sqrt((rQ * np.diag(S))**2 + (xu * v)**2 * np.array([0, 0, 1.])); I = integrals(mU, mQ, md, np.array([1e-4 * v, muR * v]), n); D = I[0] - I[1]
    q = np.einsum("lj,ij,ik,lk->lijk", W, W.conj(), W, W.conj()); return C * (xu**2 / (16 * math.pi**2))**2 * float(np.einsum("lijk,l,jki->", q.imag, md, D)), C * (xu**2 / (16 * math.pi**2))**2 * float(np.abs(np.einsum("lijk,l,jki->lijk", q.imag, md, D)).max())
if __name__ == "__main__":
    a = np.array([.3, 1., 2.]); b = np.array([1., 1.1, .2]); print("angular closed form check:", np.abs(closed(a, b, .7) - ang(a, b, .7, 4000)).max())
    S, MD, xu, xd, v = fitted("1e12"); O = {"cases": []}
    for rQ in (1., .25, .5, 2., 4.):
        for muR in (.1, .4, 1.):
            t, m = theta(S, MD, xu, v, rQ, muR); t2, _ = theta(S, MD, xu, v, rQ, muR, n=340); O["cases"].append(dict(rQ=rQ, muR=muR, theta=t, check=t2, largest_term=m)); print(f"M_Q/M_U {rQ}  mu_R {muR} v': theta {t:+.2e} (finer grid {t2:+.2e}), largest single term {m:.1e}")
    O["max"] = max(abs(c["check"]) for c in O["cases"]); print("largest |theta|:", O["max"], " limit 1.2e-10"); json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13018_theta.json"), "w"), indent=1)
