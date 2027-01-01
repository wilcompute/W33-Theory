"""Pass 13196 D: gaugino condensation of the hidden SO(11).  Lambda = M exp(-2 pi / (b0 alpha_h)),  gravitino mass about Lambda^3 / M_P^2 (reduced Planck mass).
 b0 = 27 - 4 n32 - n11.  hidden coupling: 1/alpha_h = 1/alpha_v + D, D free (sign: the side with more c2 is the weaker one, here the hidden side, c2 = 6 against 4)."""
import json
import numpy as np
MP = 2.435e18
m = lambda M, av, D, b0: (M * np.exp(-2 * np.pi * (av + D) / b0)) ** 3 / MP ** 2
if __name__ == "__main__":
    o = []
    for M, av in ((6.3e15, 27.0), (2e16, 25.)):
        for b0 in (27, 24, 20, 16): o.append(dict(M=M, inv_alpha=av, b0=b0, gravitino={str(D): float(m(M, av, D, b0)) for D in (-5, 0, 2, 5, 10)})); print(o[-1])
    for M, av in ((6.3e15, 27.0), (2e16, 25.)): print("D for 1e3..1e5 GeV, b0=27:", [round(float(np.interp(-np.log(x), [-np.log(m(M, av, D, 27)) for D in np.linspace(-20, 30, 501)], np.linspace(-20, 30, 501))), 1) for x in (1e5, 1e3)])
    json.dump(o, open("../data/toe_pass13196_susy.json", "w"), indent=1)
