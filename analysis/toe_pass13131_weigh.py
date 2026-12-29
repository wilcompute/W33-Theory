"""Pass 13131e: weighing by counting.  The count sees rho - 3p (energy minus pressure), not energy.  Which mass does it read?
 laue : anything that holds itself together at rest has pressure adding up to zero (von Laue 1911), so the count reads its whole energy.   lump: a self-held ball of field (Q-ball), solved numerically.   bag: free light plus a wall of constant pressure (a toy proton).
 noise : how strongly does the total of 13131a fluctuate in flat random orders of n events?  Gives the time needed to weigh something."""
import json, numpy as np, sympy as sp
from scipy.integrate import solve_ivp


def bag():
    R, x, B = sp.symbols("R x B", positive=True); V = 4 * sp.pi * R**3 / 3; E = x / R + B * V; Bs = sp.solve(sp.diff(E, R), B)[0]; return sp.simplify((4 * B * V / E).subs(B, Bs))                # light contributes 0, constant pressure 4B


def lump(om2=.75, g=.2):
    """V = s^2/2 - s^4/4 + g s^6/6, spinning with om2; shoot for the ball"""
    V = lambda s: s**2 / 2 - s**4 / 4 + g * s**6 / 6; f = lambda r, y: [y[1], (1 - om2) * y[0] - y[0]**3 + g * y[0]**5 - (2 * y[1] / r if r > 1e-9 else 0)]; lo, hi = .5, np.sqrt((1 + np.sqrt(1 - 4 * g * (1 - om2))) / (2 * g)) - 1e-12
    e1 = lambda r, y: y[0]; e2 = lambda r, y: y[1] if r > .5 else -1.; e1.terminal = e2.terminal = True
    for _ in range(70):
        m = (lo + hi) / 2; q = solve_ivp(f, (1e-6, 60), [m, 0], events=(e1, e2), rtol=1e-11, atol=1e-13, dense_output=False)
        if len(q.t_events[0]): hi = m
        else: lo = m
    q = solve_ivp(f, (1e-6, 60), [(lo + hi) / 2, 0], events=(e1, e2), rtol=1e-11, atol=1e-13, max_step=.01); r, s, p = q.t, *q.y; I = lambda y: float(4 * np.pi * np.trapezoid(r * r * y, r)); L = om2 * s * s / 2 - p * p / 2 - V(s); rho = om2 * s * s / 2 + p * p / 2 + V(s); P3 = p * p + 3 * L; return dict(energy=I(rho), pressure_sum=I(P3), size_of_pressure=I(abs(P3)), count_reads=I(rho - P3))


def noise(ns=(500, 1000, 2000, 4000), k=(120, 60, 30, 12)):
    out = []
    for n, m in zip(ns, k):
        z = []
        for s in range(m):
            r = np.random.default_rng([n, s]); X = r.random((n, 4)) - .5; X = X[np.argsort(X[:, 0])]; D2 = ((X[:, None, 1:] - X[None, :, 1:])**2).sum(-1).astype(np.float32); C = np.triu((X[None, :, 0] - X[:, None, 0])**2 >= D2, 1).astype(np.float32); B = C @ C; c = [int(((C > 0) & (B > i - .5) & (B < i + .5)).sum()) for i in range(4)]; z.append(n - c[0] + 9 * c[1] - 16 * c[2] + 8 * c[3])
        out.append(dict(events=n, worlds=m, mean=float(np.mean(z)), spread=float(np.std(z, ddof=1))))
    return out


if __name__ == "__main__":
    N = noise(); x = np.log([q["events"] for q in N]); a, b = np.polyfit(x, np.log([q["spread"] for q in N]), 1); T = {}
    for n, M, V in (("1 kg of water", 1., 1e-3), ("Earth", 5.97e24, 1.08e21), ("Sun", 1.99e30, 1.41e27), ("neutron star", 2.8e30, 7.2e12)): m, v = M / 2.176e-8, V / 1.616e-35**3; T[n] = float((np.exp(b) * v**a / (6**.5 * np.pi * m))**(1 / (1 - a)) * 5.39e-44) if a < 1 else None                              # signal sqrt6 pi M T, noise e^b (V T)^a
    out = dict(bag_ratio=str(bag()), lump=lump(), noise=N, noise_power=float(a), noise_size=float(np.exp(b)), seconds_to_weigh=T); json.dump(out, open("data/toe_pass13131_weigh.json", "w"), indent=1); print(json.dumps(out, indent=0))
