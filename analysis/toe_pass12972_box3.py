"""Pass 12972 (Claude track): alternative hypercharge Y = (-2,-2,-2,1,1,4)/6 on the flag, box |p|,|q| <= 3 (w1..w4 free, w5, w6 fixed by
sum w = 0 and sum Y_a w_a = 0, |w5|,|w6| <= 6).  Vectorised index of every component; classes:
 'SM3' = exactly three net families of Q,u,d,L(+H_d-H_u),e and ZERO zero modes in every exotic component (incl. fractional-charge
 Y=0 doublets and Y=1/2 singlets) - a fully clean spectrum;  'net' = three net families with exotics net-zero per (rep, Y) class."""
import json, os, itertools
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
k = np.array([-2, -2, -2, 1, 1, 4]); Y = k / 6
vals = np.arange(-3, 4)
grid = np.array(list(itertools.product(vals, repeat=8)), dtype=np.int64) if False else None
ind = lambda p, q: p * q * (p + q) / 2.0
def components():
    C = []
    for a in range(6): C.append(("32", (a,), Y[a]))
    for a, b in itertools.combinations(range(6), 2): C.append(("31", (a, b), Y[a] + Y[b]))
    for S in itertools.combinations(range(6), 3):
        Cc = tuple(sorted(set(range(6)) - set(S)))
        if S < Cc:
            ys = Y[list(S)].sum()
            C.append(("12", S, ys) if ys <= 0 else ("12", Cc, -ys))
    for a, b in itertools.combinations(range(6), 2):
        y = Y[a] - Y[b]
        C.append(("11", (a, b), y) if y >= 0 else ("11", (b, a), -y))
    return C
comps = components()
SMkeys = {("32", 1 / 6): "Q", ("31", -2 / 3): "u", ("31", 1 / 3): "d", ("12", -1 / 2): "L", ("11", 1.0): "e"}
def key(c): return (c[0], round(c[2], 6))
smk = {(r, round(y, 6)) for (r, y) in SMkeys}
clean, netsol, tot = [], 0, 0
w14 = np.array(list(itertools.product(vals, repeat=2)))  # 49
for i1 in range(49):
    for i2 in range(49):
        A = np.array(list(itertools.product(range(49), repeat=2)))
        W = np.zeros((len(A), 6, 2))
        W[:, 0] = w14[i1]; W[:, 1] = w14[i2]; W[:, 2] = w14[A[:, 0]]; W[:, 3] = w14[A[:, 1]]
        s4 = W[:, :4].sum(1); ky4 = (k[:4, None] * W[:, :4]).sum(1)
        # w5 + w6 = -s4 ; 1*w5 + 4*w6 = -ky4  -> w6 = (-ky4 + s4)/3, w5 = -s4 - w6
        w6 = (-ky4 + s4) / 3.0; w5 = -s4 - w6
        okint = np.all(np.abs(w6 - np.round(w6)) < 1e-9, 1) & np.all(np.abs(w5) <= 6, 1) & np.all(np.abs(w6) <= 6, 1)
        W[:, 4] = w5; W[:, 5] = w6; W = W[okint]
        if not len(W): continue
        tot += len(W)
        n = {}
        cls = {}
        for c in comps:
            if c[0] == "11":
                w = W[:, c[1][0]] - W[:, c[1][1]]
            else:
                w = W[:, list(c[1])].sum(1)
            v = -ind(w[:, 0], w[:, 1])
            kk = key(c)
            if c[0] == "11" and abs(c[2]) < 1e-12: continue
            cls.setdefault(kk, np.zeros(len(W)))
            cls[kk] += v
            n[c] = v
        ok_sm = np.ones(len(W), bool)
        for kk in smk: ok_sm &= np.abs(cls.get(kk, 0) - 3) < 1e-9
        ok_net = ok_sm.copy()
        for kk, v in cls.items():
            if kk not in smk: ok_net &= np.abs(v) < 1e-9
        ok_clean = ok_sm.copy()
        for c, v in n.items():
            if key(c) not in smk: ok_clean &= np.abs(v) < 1e-9
        netsol += int(ok_net.sum())
        for j in np.where(ok_clean)[0][:20 - len(clean)]: clean.append(W[j].tolist())
res = dict(box=3, n_weight_sets=tot, n_net_SM=netsol, n_clean_SM=len(clean), clean_examples=clean[:10])
print({k_: v for k_, v in res.items() if k_ != "clean_examples"})
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12972_box3.json"), "w"), indent=1)
# --- control: relaxed criterion (allow Y=0 doublets) restricted to the |p|,|q|<=2 sub-box must reproduce Pass 12970's 24
cnt_box2 = 0; cnt_box3_relaxed = 0
for i1 in range(49):
    for i2 in range(49):
        A = np.array(list(itertools.product(range(49), repeat=2)))
        W = np.zeros((len(A), 6, 2)); W[:, 0] = w14[i1]; W[:, 1] = w14[i2]; W[:, 2] = w14[A[:, 0]]; W[:, 3] = w14[A[:, 1]]
        s4 = W[:, :4].sum(1); ky4 = (k[:4, None] * W[:, :4]).sum(1); w6 = (-ky4 + s4) / 3.0; w5 = -s4 - w6
        okint = np.all(np.abs(w6 - np.round(w6)) < 1e-9, 1) & np.all(np.abs(w5) <= 6, 1) & np.all(np.abs(w6) <= 6, 1)
        W[:, 4] = w5; W[:, 5] = w6; W = W[okint]
        if not len(W): continue
        cls = {}
        for c in comps:
            w = W[:, c[1][0]] - W[:, c[1][1]] if c[0] == "11" else W[:, list(c[1])].sum(1)
            if c[0] == "11" and abs(c[2]) < 1e-12: continue
            cls.setdefault(key(c), np.zeros(len(W))); cls[key(c)] += -ind(w[:, 0], w[:, 1])
        ok = np.ones(len(W), bool)
        for kk in smk: ok &= np.abs(cls.get(kk, 0) - 3) < 1e-9
        for kk, v in cls.items():
            if kk not in smk and kk != ("12", 0.0): ok &= np.abs(v) < 1e-9
        in2 = np.all(np.abs(W[:, :5]) <= 2, (1, 2))
        cnt_box2 += int((ok & in2).sum()); cnt_box3_relaxed += int(ok.sum())
res["control_relaxed_box2_count"] = cnt_box2; res["relaxed_box3_count"] = cnt_box3_relaxed
print("control (should be 24):", cnt_box2, " relaxed in box 3:", cnt_box3_relaxed)
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12972_box3.json"), "w"), indent=1)
