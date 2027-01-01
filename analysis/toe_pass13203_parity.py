"""Pass 13203 L: does a member have an accidental matter parity?  that is: can the four doublets be split into one Higgs x and three leptons W so that all of Q d W, e W W vanish, and u d d = 0?
 Q d W = 0 needs span one: W = kernel.  e W W = 0: every antisymmetric form A_e must vanish on W."""
import json, glob, collections
import numpy as np
import toe_pass13194_four as F
import toe_pass13203_quartic as S
P = F.P; rk = lambda A: int(F.rank(np.array(A, np.int64).copy())) if np.size(A) else 0
def test(d):
    Qd = np.array(d["QdL"], np.int64).reshape(-1, 4); e = np.array(d["eLL"], np.int64); u = np.array(d["udd"], np.int64); o = dict(udd=bool(u.any()), QdL=rk(Qd))
    if o["QdL"] == 1:          # W is forced: the kernel of the one functional
        W = np.array(F.null(Qd, 4), np.int64); o["eWW"] = rk(np.array([(W @ (a @ W.T % P) % P).ravel() for a in e])); x = next(v for v in np.eye(4, dtype=np.int64) if (Qd @ v % P).any()); T = np.array([(a @ x % P) @ W.T % P for a in e]); o["lepton"] = rk(T)
    elif o["QdL"] == 0: o["eWW"] = None
    return o
if __name__ == "__main__":
    M = S.setup(2)[0]; C = collections.Counter(); ex = {}
    for f in sorted(glob.glob("C:/Users/wiljd/AppData/Local/Temp/down_[1239]_[0-5].json")):
        for d in json.load(open(f)):
            t = test(d); s = d["summary"]; k = (d["support"][2], s["down"], t.get("lepton"), "udd" if t["udd"] else "no udd", "QdL span %d" % t["QdL"], "eWW %s" % t.get("eWW"), str(d["support"][3])); C[k] += 1; ex.setdefault(k, []).append(d["support"][0])
    for k, v in sorted(C.items(), key=str):
        if k[4] == "QdL span 1" or k[3] == "no udd": print(v, k, ex[k][:3], [m for i, m in enumerate(M) if min(ex[k], key=lambda z: bin(z).count("1")) >> i & 1])
