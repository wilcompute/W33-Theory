"""Pass 13186 C: which field we have could drive the slow growth?  need |eta| < .02 (tilt .965 to .974).  eta = MP^2 V''/V.
 height: 13182.  circle size: 13185.  family field and every field of range v: curvature at least loop size g2/(16 pi^2) per v^2.  phase of a circle U(1): range 1/(2 pi R g).  R^2 gravity: needs scalaron 1.3e-5 MP -> coefficient 1/(12 M^2)."""
import json
import numpy as np
MP = 2.435e18; v = 1.2e16; iR = 3.12e17; g2 = .5; o = dict(height=json.load(open("../data/toe_pass13182_volume.json"))["0.5"]["eta"], circle=json.load(open("../data/toe_pass13185_grow.json"))["eta"], loop_flat=float(g2 / 16 / np.pi ** 2 * (MP / v) ** 2), coupling_needed_for_phase=float(iR / 2 / np.pi / (5 * MP)), R2_needed=float(1 / 12 / 1.3e-5 ** 2), R2_from_2000_kinds=float(2000 / 72 / 16 / np.pi ** 2), flatness_needed=float(.02 * (v / MP) ** 2)); print(o); json.dump(o, open("../data/toe_pass13186_slow.json", "w"), indent=1)
