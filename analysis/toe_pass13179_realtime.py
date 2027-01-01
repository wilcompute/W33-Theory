"""Pass 13179 C: walks in real time.  Keep the walk duration t real and turn only the METRIC: time-time part e^(i th), th from 0 (four space directions) to pi (one time direction).  (the other track's causalaction turned t as well and found that volume and curvature part get different phases.)
 test: closed world with changing size a(tau)=1+e cos(tau), flat space.  prediction: log det(1-W) per volume = -N A - (1/N) B , N = e^(i th/2):  A = zeta(3)/(16 pi^2 t^2) int a^3 ,  B = (6/(576 t)) int a a'^2 .  At th=pi: i(-A + B): one common factor i and kinetic MINUS volume, as Einstein's real-time action.
 operator H_k = -(1/N^2) a^-3 d a^3 d + k^2/a^2 ; space sum -> integral."""
import json
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.special import zeta
def logdet(e, th, t, M=112, nk=64):
    x = 2 * np.pi * np.arange(M) / M; a = 1 + e * np.cos(x); N = np.exp(.5j * th); n = np.fft.fftfreq(M, 1 / M); n[M // 2] = 0; D = np.fft.ifft(1j * n[:, None] * np.fft.fft(np.eye(M), axis=0), axis=0).real; s = a ** 1.5; K = -(D / s[:, None]) @ (np.diag(a ** 3)) @ (D / s[None])    # symmetric form, silent checkerboard mode pushed up
    ch = (-1.) ** np.arange(M); K = K + np.outer(ch, ch) / M * (M / 2) ** 2; g, w = np.polynomial.legendre.leggauss(nk); kmax = np.sqrt(36 / t) * (1 + abs(e)); k = kmax * (g + 1) / 2; w = w * kmax / 2; z = 0
    for q, u in zip(k, w): E = np.linalg.eigvals(K / N ** 2 + np.diag(q * q / a ** 2)); z += u * q * q / (2 * np.pi ** 2) * np.log1p(-np.exp(-t * E)).sum()
    return z
def one(a): return logdet(*a)
if __name__ == "__main__":
    J = [(e, np.radians(g), t) for e in (.2, .35) for g in (0, 30, 60, 75) for t in (.08, .04)]
    with ProcessPoolExecutor(3) as ex: Z = dict(zip(J, ex.map(one, J)))
    out = []; X = 2 * np.pi * np.arange(4096) / 4096
    for e in (.2, .35):
        a = 1 + e * np.cos(X); da = -e * np.sin(X); I3, I1 = (a ** 3).mean() * 2 * np.pi, (a * da ** 2).mean() * 2 * np.pi
        for deg in (0, 30, 60, 75):
            for t in (.08, .04):
                N = np.exp(.5j * np.radians(deg)); m = Z[(e, np.radians(deg), t)]; A = zeta(3) / 16 / np.pi ** 2 / t ** 2 * I3; B = 6 / 576 / t * I1; c = -(m + N * A) / B * N; out.append(dict(e=e, angle=deg, t=t, kinetic_part_over_prediction=[float(c.real), float(c.imag)], volume_part=[float((-m / A / N).real), float((-m / A / N).imag)])); print(out[-1], flush=True)
    json.dump(out, open("../data/toe_pass13179_realtime.json", "w"), indent=1)
