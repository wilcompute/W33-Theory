"""Pass 13007, part 1.  All distinct quark solutions of the shared seesaw M_f = mu_f + g_f S + i k_f [a]x (mu_u absorbed in S, k_u = g_f = 1), ordered |S1|<|S2|<|S3| = 1, polished, with parameter errors.
 Also the components in the orthonormal frame of S: b_k = a_k sqrt(|s_k / (s1 s2 s3)|), i.e. M_u = e (eta + i[b]x) e with e = sqrt|S|."""
from toe_pass13006_shared2 import *
def canon(x):
    D = np.array([sh(x[0]), sh(x[1]), 1.]); a = sh(np.array(x[2:5])); m, k = sh(x[5]), sh(x[6]); i = np.argsort(abs(D)); t = D[i[2]]; return D[i] / t, a[i] / t, m / t, k
def pack(D, a, m, k): return np.cbrt(np.r_[D[:2], a, m, k])
def polish(x): G.INV[:] = [1, 1]; T = target(0); return least_squares(fq, x, args=(T,), x_scale="jac", max_nfev=400, xtol=1e-15, ftol=1e-15, gtol=1e-15)
def sols(cut=9.):
    Z = json.load(open(os.path.join(ROOT, "data", "toe_pass13006_seesaw_zero.json")))["full"]; O = []
    for c, x in Z:
        if c > 60: continue
        b = polish(pack(*canon(x)))
        if 2 * b.cost > cut: continue
        D, a, m, k = canon(b.x); key = np.r_[np.log(abs(D[:2])), np.log(abs(a)), np.log(abs(m)), np.log(abs(k)), np.sign(D[:2]), np.sign(m)]
        if any(abs(key - o[0]).max() < .05 for o in O): continue
        O.append((key, 2 * b.cost, D, a, m, k, b))
    return O
if __name__ == "__main__":
    np.set_printoptions(precision=5, suppress=False, linewidth=180); R = []
    for _, c, D, a, m, k, b in sols():
        C = np.linalg.inv(b.jac.T @ b.jac); er = 3 * np.sqrt(np.diag(C)) / abs(b.x); fb = a * np.sqrt(abs(D / D.prod()))
        print(f"chi2 {c:.3f} S {D} a {a} |a| {np.linalg.norm(a):.4g} mu_d {m:.5g} k_d {k:.5g}\n   rel.err {np.round(er, 3)} frame b {fb}  b/|b| {fb / np.linalg.norm(fb)}  b_d {k * a * np.sqrt(abs((D + m) / (D + m).prod()))} S+mu_d {D + m}")
        R.append(dict(chi2=c, S=D.tolist(), a=a.tolist(), mu_d=m, k_d=k, rel_err=er.tolist(), frame_b=fb.tolist()))
    json.dump(R, open(os.path.join(ROOT, "data", "toe_pass13007_solutions.json"), "w"), indent=1)
