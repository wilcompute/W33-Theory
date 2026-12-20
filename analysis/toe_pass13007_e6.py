"""Pass 13007, part 7.  The same fit read differently.  With R = S^-1 (up mass matrix) and X = mu + i[A]x:
   m_d = (R^-1 + X)^-1 = R - R (X^-1 + R)^-1 R  =  light block of [[R, R], [R, R + X^-1]]   (Woodbury).
 So down quarks have the SAME real symmetric matrix R as up quarks, and a heavy partner whose extra mass X^-1 contains only a family singlet and a family vector.  Only down quarks and charged leptons need partners: the content of an E6 27 (16 + 10 + 1).
 Checks: identity, light masses of the 6x6 matrix when the partner column is heavy, relative constants, partner spectrum."""
from toe_pass13007_joint import *
if __name__ == "__main__":
    np.set_printoptions(precision=5, suppress=False, linewidth=170); J = json.load(open(os.path.join(ROOT, "data", "toe_pass13007_joint_fit.json")))["best3"]; out = []
    for q in J[:3]:
        S = S0(q[1]); x = q[2]; R = np.diag(1 / S); A = herm(np.zeros(3), np.array(x[1:4])); r = dict(chi2=q[0])
        for nm, c, mu, ref in (("down", 1, x[0], [Y["d"], Y["s"], Y["b"]]), ("lepton", 3, x[4], [Y["e"], Y["m"], Y["l"]])):
            X = np.eye(3) * mu + A; Rc = R / c; m = np.linalg.inv(np.linalg.inv(Rc) + X); w = Rc - Rc @ np.linalg.inv(np.linalg.inv(X) + Rc) @ Rc; err = abs(m - w).max() / abs(m).max()
            t = 1e-6; M = np.block([[Rc * t, Rc], [Rc * t, Rc + np.linalg.inv(X)]]); sv = np.sort(np.linalg.svd(M, compute_uv=False)); U, s, Vh = np.linalg.svd(M)   # v = t, partner scale = 1
            lm = np.sort(np.linalg.svd(m, compute_uv=False)); k = np.array(ref) / lm; r[nm] = dict(identity=float(err), const=k.tolist(), light_direct=(sv[:3] / t).tolist(), light_formula=lm.tolist(), partners=sv[3:].tolist(), X_eig=np.linalg.eigvalsh(X).tolist())
        ku = np.array([Y["u"], Y["c"], Y["t"]]) / np.sort(abs(1 / S)); r["up_const"] = ku.tolist(); r["ratio_up_down"] = float(ku[2] / r["down"]["const"][2]); out.append(r); print(json.dumps(r, indent=1))
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13007_e6.json"), "w"), indent=1)
