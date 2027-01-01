"""Pass 13197 E: can the hidden field avoid light matter?  the band construction of 13196 with every allowed choice of coordinates:
 x = (z_a, z_{a+d}, z_{a+2d}), y = (z_b, z_{b+d}, z_{b+2d}), together using all five coordinates.  light 32s: charge zero part of H1(U); light 11s: charge zero part of H1(wedge2 U)."""
import json, sys
import toe_pass13194_four as F
import toe_pass13196_hidden as H
def run(a, b, d, k=6):
    def maps(k, t=7):
        x, y = [H.Z((a + i * d) % 5) for i in range(3)], [H.Z((b + i * d) % 5, 1 if i < 2 else t) for i in range(3)]; n = k + 2; f = [[{} for _ in range(2 * n)] for _ in range(k)]
        for i in range(k):
            for q in range(3): f[i][i + q] = x[q]; f[i][n + i + q] = y[q]
        return f, n
    H.maps = maps
    try: return H.spectrum(k)
    except AssertionError: return None
if __name__ == "__main__":
    o = []; part = int(sys.argv[1]); J = [(a, b, d) for d in (1, 2, 3, 4) for a in range(5) for b in range(5) if len({(a + i * d) % 5 for i in range(3)} | {(b + i * d) % 5 for i in range(3)}) == 5]
    for a, b, d in J[part::4]:
        r = run(a, b, d)
        if r and r["J"]: o.append(dict(a=a, b=b, d=d, ok=r["complex_ok"], onto=r["surjective"][-1], h0=r["h0"], h1=r["h1"], w1=[x[1] for x in r["wedge2"]], w0=[x[0] for x in r["wedge2"]])); print(o[-1], flush=True)
    json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/hid_%d.json" % part, "w"))
