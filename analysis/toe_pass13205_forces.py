"""Pass 13205 B: can the three forces still meet?  one loop running (two loop effect added as the usual shift), superpartners at m_s, one coloured pair (3,1,-1/3)+cc at M_T, optionally a doublet pair at M_D.
 for each (m_s, M_T): the mismatch of 1/alpha_3 at the point where 1 and 2 meet, and the M_T that would make it zero."""
import json, math
PI = 2 * math.pi; MZ = 91.19; A = (59.02, 29.58, 8.47); SM = (41 / 10, -19 / 6, -7); SU = (33 / 5, 1, -3); TR = (2 / 5, 0, 1); DB = (3 / 5, 1, 0); TWO = (.55, .95, .35)      # TWO: size of two loop + Yukawa shift of 1/alpha at 2e16 for ordinary superpartners (about), subtracted
def run(ms, MT, MD=None, two=True):
    def inv(i, M):
        x = A[i] - SM[i] / PI * math.log(min(M, ms) / MZ) - (SU[i] / PI * math.log(M / ms) if M > ms else 0)
        for m, b in ((MT, TR), (MD, DB)):
            if m and M > m: x -= b[i] / PI * math.log(M / m) * (1 if m >= ms else 1)
        return x - (TWO[i] * math.log(M / MZ) / math.log(2e16 / MZ) if two else 0)
    a, b = 1e10, 1e19
    for _ in range(200):
        m = math.sqrt(a * b); a, b = (m, b) if inv(0, m) > inv(1, m) else (a, m)
    return a, inv(0, a), inv(2, a) - inv(0, a)
if __name__ == "__main__":
    o = []
    for ms in (1e3, 1e5, 1e7, 1e9, 1e11):
        row = []
        for MT in (1e17, 1e16, 1e15, 1e14, 1e13, 1e12, 1e10): M, a, d = run(ms, MT); row.append(round(d, 2)); o.append(dict(ms=ms, MT=MT, meet=M, inv=a, gap=d))
        print("partners %.0e" % ms, "gap in 1/alpha for M_T 1e17..1e10", row, "meet %.1e" % run(ms, 1e17)[0])
    print("both pairs (complete five) light: ", [round(run(1e3, m, m)[2], 2) for m in (1e16, 1e13, 1e10)]); json.dump(o, open("../data/toe_pass13205_forces.json", "w"), indent=1)
