"""Pass 13129a: do the two gravity routes agree?  Parallel route (Life 08_record_shape): R_ab = d_a phi d_b phi, box phi = 0 (plain scalar, xi=0, kappa=8 pi G=1).  Ours (13128): the balance rule wants xi=1/6.
 bridge : at fixed E-volume the plain field leaves the extra term 2 pi (1/2R) int phi^2.  Hold instead the volume of g_J=(1+kappa phi^2/6) g_E fixed: is the change of area/4G exactly minus that term?
 exact  : for g_J=F(phi)^2 g_E, R[g_J]=0 needs F''=F/6: F = a cosh + b sinh (phi/sqrt 6).  Tested on exact Kasner universes with scalar, against other F.
 frame  : capacity A_J (1-psi^2/6), psi=sqrt6 tanh(phi/sqrt6), equals A_E.
 shift  : a field where only changes matter needs F=exp(+-phi/sqrt6) (a shift rescales units): fifth force alpha^2=1/6; Cassini."""
import json, sympy as sp


def bridge():
    R, r, k, G, a, b = sp.symbols("R r kappa G a b", positive=True); f = a + b * r**2; I = lambda y: sp.integrate(4 * sp.pi * r**2 * y, (r, 0, R)); dV = -sp.Rational(3, 2) * k / 6 * I(f)                 # change of E-volume when the J-volume is held fixed
    dA = 2 / R * dV; return sp.simplify((dA / (4 * G)).subs(k, 8 * sp.pi * G) + 2 * sp.pi * I(f) / (2 * R))


def ricci_scalar(g, x):
    n = len(x); gi = g.inv(); Ga = [[[sum(gi[i, l] * (sp.diff(g[l, j], x[k]) + sp.diff(g[l, k], x[j]) - sp.diff(g[j, k], x[l])) for l in range(n)) / 2 for k in range(n)] for j in range(n)] for i in range(n)]
    Ric = sp.Matrix(n, n, lambda j, k: sum(sp.diff(Ga[i][j][k], x[i]) - sp.diff(Ga[i][j][i], x[k]) + sum(Ga[i][i][l] * Ga[l][j][k] - Ga[i][k][l] * Ga[l][j][i] for l in range(n)) for i in range(n))); return Ric, sp.simplify(sum(gi[i, j] * Ric[i, j] for i in range(n) for j in range(n)))


def exact():
    x = sp.symbols("t x y z", positive=True); t = x[0]; p = (sp.Rational(1, 6), sp.Rational(1, 3), sp.Rational(1, 2)); q = sp.sqrt(1 - sum(z * z for z in p)); phi = q * sp.log(t); g = sp.diag(-1, *[t**(2 * z) for z in p]); Ric, _ = ricci_scalar(g, x); ok = sp.simplify(Ric[0, 0] - sp.diff(phi, t)**2) == 0 and all(sp.simplify(Ric[i, i]) == 0 for i in (1, 2, 3)); s = phi / sp.sqrt(6); out = {}
    for n, F in dict(plain=sp.Integer(1), cosh=sp.cosh(s), sinh=sp.sinh(s), exp=sp.exp(s), quadratic=1 + phi**2 / 12, wrong_strength=sp.cosh(phi / 2)).items():
        _, S = ricci_scalar(g * F**2, x); out[n] = [float(abs(S.subs(t, v))) if S != 0 else 0. for v in (1.3, 2.5)]
    return bool(ok), out


def frame():
    f = sp.symbols("phi", real=True); s = f / sp.sqrt(6); psi = sp.sqrt(6) * sp.tanh(s); F2 = sp.cosh(s)**2; area = sp.simplify((F2 * (1 - psi**2 / 6)).rewrite(sp.exp)); kin = sp.simplify((sp.diff(psi, f)**2 * F2 / 1 - (1 - psi**2 / 6)).rewrite(sp.exp)); return str(area), str(kin)


if __name__ == "__main__":
    ok, S = exact(); al2 = 1 / 6; g = 2 * al2 / (1 + al2); lim = 2.3e-5; amax = (lim / 2)**.5; psi = 6**.5 * (6**.5 * amax)
    out = dict(bridge_residual=str(bridge()), kasner_is_parallel_solution=ok, curvature_of_event_metric=S, capacity_ratio=frame()[0], check_kinetic=frame()[1], shift=dict(one_minus_gamma=g, cassini=lim, too_large_by=g / lim), largest_background_in_planck_masses=psi, higgs_background=246 / 2.435e18)
    json.dump(out, open("data/toe_pass13129_join.json", "w"), indent=1); print(json.dumps(out, indent=1))
