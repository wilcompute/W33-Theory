"""Pass 13171 F: laws and light as ONE kind of field.  Same grid, same rule, same sharpness; only the number N of values differs.
 rule 'quantum': weights prod_loops exp(b cos(angle)) -- the imaginary-time picture of a coherent field (all witnesses multiply; detailed balance)
 rule 'witness': four witnesses (13170): (sum over loops and own value of exp(k(cos-1)/4))^4 -- heat-like repair
Measured: loops exactly closed; and whether there is LIGHT: strength of loop waves running along a direction of the loop (across, T) minus those running at right angles to it (L).
 In a field with a finite range both agree for long waves, T-L ~ k^2/(k^2+m^2); with light T-L stays constant down to the longest wave.  (first version looked at T alone and could not
 tell light from disorder: the disordered control passed it.)   straight line of k^2/(T-L) gives the mass^2.
usage: onefield.py rule N sharp L steps seed"""
import json, os, sys
import numpy as np
from toe_pass13168_gauge import ask
HERE = os.path.dirname(os.path.abspath(__file__))


def run(rule, N, b, L, steps, seed, d=4):
    r = np.random.default_rng(seed); U = np.zeros((d,) + (L,) * d, np.int16); par = np.indices((L,) * d).sum(0) % 2; co = np.cos(2 * np.pi * np.arange(N) / N); ker = np.exp((b if rule == "quantum" else b / 4) * (co - 1)); ks = np.arange(1, L // 2 + 1); tr = []; hist = []
    v0 = np.arange(N).reshape((N,) + (1,) * d)
    for t in range(steps):
        for m in range(d):
            for h in (0, 1):
                A = ask(U, m, d, N); D = (v0[:, None] - A[None]) % N; lw = ker[D]
                p = lw.prod(1) if rule == "quantum" else (lw.sum(1) + ker[(v0 - U[m][None]) % N]) ** 4
                c = np.cumsum(p, 0); v = (c <= r.random(c.shape[1:]) * c[-1]).sum(0); U[m] = np.where(par == h, v, U[m])
        if t >= steps // 3 and t % 2 == 0:
            one = np.zeros(len(ks)); cl = []; cc = []
            for i in range(d):
                for j in range(i + 1, d):
                    F = (U[i] + np.roll(U[j], -1, i) - np.roll(U[i], -1, j) - U[j]) % N; s = np.sin(2 * np.pi * F / N); cl.append((F == 0).mean()); cc.append(np.cos(2 * np.pi * F / N).mean())
                    for ax in range(d):
                        z = np.fft.fft(s.sum(tuple(q for q in range(d) if q != ax))); one += (1 if ax in (i, j) else -1) * abs(z[ks]) ** 2 / L ** d
            hist.append(one / 12); tr.append([np.mean(cc), np.mean(cl)])
    H = np.array(hist) + 0.; kh = 4 * np.sin(np.pi * ks / L) ** 2; S = H.mean(0); B = H[: len(H) // 10 * 10].reshape(10, -1, len(ks)).mean(1)
    def mass(S):                                                 # khat^2/S = (khat^2+m^2)/Z, straight line through k = 1,2
        y = kh / S; s = (y[1] - y[0]) / (kh[1] - kh[0]); return (y[0] - s * kh[0]) / s
    jk = [mass(np.delete(B, i, 0).mean(0)) for i in range(10)] if S.min() > 1e-6 else [np.nan]; a = np.mean(tr, 0)
    return dict(rule=rule, N=N, sharp=b, L=L, seed=seed, loop=float(a[0]), exactly_closed=float(a[1]), difference=[float(x) for x in S], khat2=[float(x) for x in kh], ratio_long_to_short=float(S[0] / S[-1]) if S[-1] > 0 else None, mass2=float(mass(S)) if S.min() > 1e-6 else None, err=float(np.std(jk) * 3), difference_err=[float(x) for x in B.std(0) / 3])


if __name__ == "__main__":
    rule = sys.argv[1]; N = int(sys.argv[2]); b = float(sys.argv[3]); L, st, sd = map(int, sys.argv[4:7]); x = run(rule, N, b, L, st, sd); json.dump(x, open(HERE + f"/../data/toe_pass13171_onefield_{rule}_{N}_{b:g}_{L}_{sd}.json", "w"), indent=1)
    print(rule, N, b, L, f"loop={x['loop']:.3f} closed={x['exactly_closed']:.3f} long/short={x['ratio_long_to_short']} m2={x['mass2']} +- {x['err']:.2f}", np.round(x['difference'], 4), "+-", np.round(x['difference_err'], 4))
