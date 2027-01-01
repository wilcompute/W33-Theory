"""Pass 13182 A: a law at given four-volume.  (1) a constant added to the energy drops out of every comparison of states; (2) but a change of state changes the weight of empty space by the energy of the choice.  size of that step, signal in primordial waves, and whether the field could roll slowly.  (3) residual constant if volume and height scale are both given (known sequestering): minus a quarter of the history average of matter."""
import json
import numpy as np
F = json.load(open("../data/toe_pass13181_force.json"))["free_amplitude"]; MP = 2.435e18; h1 = 1.2e16; g2 = .5; o = {}
for k in ("0.37", "0.5"):
    q = F[k]; n = q["norm"]; s2 = h1 ** 2 / (n * q["occupied"][0]); V0 = g2 / 2 * s2 ** 2 * abs(q["energy"]); o[k] = dict(step_scale_GeV=V0 ** .25, tensor_ratio_if_it_drove_growth=.01 * (V0 ** .25 / 1.06e16) ** 4, eta=MP ** 2 * g2 * s2 / V0)
Om, OL = .315, .685; a = lambda t: (Om / OL) ** (1 / 3) * np.sinh(1.5 * np.sqrt(OL) * t) ** (2 / 3); t0 = np.arcsinh(np.sqrt(OL / Om)) / 1.5 / np.sqrt(OL); R = {}
for f in (1, 1.5, 2, 4): t = np.linspace(1e-9, f * t0, 200001); R[f] = -Om * t[-1] / np.trapezoid(a(t) ** 3, t) / 4
o["residual_over_critical_if_world_ends_at"] = R; o["needed"] = OL; print(json.dumps(o, indent=1)); json.dump(o, open("../data/toe_pass13182_volume.json", "w"), indent=1)
