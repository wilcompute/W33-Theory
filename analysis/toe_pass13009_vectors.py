"""Pass 13009, part 1.  Three family vectors only.  S = V V^T (V = 3 real vectors as columns, V = S^(1/2) O), and A = alpha v1 x v2 = alpha sqrt(det S) S^(-1/2) o3, o3 = third column of O, a unit vector.
 Then M_f = mu_f + V h_f V^T with h_u = 1, h_d = 1 + i alpha J3, h_e = 3 + i alpha J3 (J3 rotates v1, v2): the inverse of h_f is the mass matrix of three family-singlet fermions, and all CP violation sits in one 2x2 block.
 Potential: lambda |V^T V - G0|^2 is renormalizable and stable for every Gram matrix G0, so no alignment problem.
 Test: is o3 'ordinary'?  A_i spans a factor 250; alternative A = alpha v3 = alpha S^(1/2) o3, or A itself ordinary.  p = chance that a random isotropic unit vector has a minimum component as large as observed."""
from toe_pass13007_joint import *
if __name__ == "__main__":
    np.set_printoptions(precision=4, suppress=False, linewidth=170); Q = json.load(open(os.path.join(ROOT, "data", "toe_pass13007_joint_fit.json")))["best3"]; rng = np.random.default_rng(0); r = rng.normal(size=(400000, 3)); r = np.abs(r / np.linalg.norm(r, axis=1)[:, None]).min(1); out = []
    for q in Q[:3]:
        S = S0(tuple(q[1])); A = np.array(q[2][1:4]); s = np.abs(S); row = dict(chi2=q[0], A=A.tolist())
        for nm, p in (("cross product", .5), ("A itself", 0.), ("vector", -.5), ("S^1", 1.), ("S^1/4", .25)):
            b = A * s**p; n = np.linalg.norm(b); o = np.abs(b / n); row[nm] = dict(o3=(b / n).tolist(), spread=float(o.max() / o.min()), p=float((r >= o.min()).mean()))
            if nm == "cross product": row["alpha"] = float(n / math.sqrt(s.prod()))
        out.append(row); print("chi2 %.1f  alpha %.2f (leptons alpha/3 = %.2f)" % (q[0], row["alpha"], row["alpha"] / 3)); [print("   ", k, "o3", np.round(v["o3"], 4), "max/min %.1f  p %.2g" % (v["spread"], v["p"])) for k, v in row.items() if isinstance(v, dict)]
        # rebuild M_d, M_e from three vectors
        sg = np.sign(S); o3 = A * np.sqrt(s); o3 /= np.linalg.norm(o3); o1 = np.cross(o3, [1, 0, 0]); o1 /= np.linalg.norm(o1); V = np.sqrt(s)[:, None] * np.stack([o1, np.cross(o3, o1), o3], 1); J3 = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 0]]); X = V @ J3 @ V.T
        if (sg > 0).all(): M = V @ (np.eye(3) + 1j * 0 * J3) @ V.T; T = herm(np.zeros(3), A) / 1j; c = np.vdot(X, T) / np.vdot(X, X); assert np.allclose(M, np.diag(S)) and np.allclose(T, c * X); row["alpha_rebuilt"] = float(abs(c)); print("    rebuilt from three vectors: alpha", abs(c))
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13009_vectors.json"), "w"), indent=1)
