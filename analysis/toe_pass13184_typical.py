"""Pass 13184 D: a beginning in real time.  If time stays real, a phase exp(-iEt) gives no start more weight than another; then the likely start is the typical one.  Energy of random unit height fields (27 x 3) in the law of 13181 (free amplitude, cubic 1, step .5), against the lowest state; temperature if the difference becomes heat."""
import json
import numpy as np
import toe_pass13181_force as F
if __name__ == "__main__":
    r = np.random.default_rng(0); d = np.array([-1, -.5, 0]); q = json.load(open("../data/toe_pass13181_force.json"))["free_amplitude"]["0.5"]; E0 = q["energy"]; n = q["norm"]; X = r.normal(size=(4000, 27, 3)) + 1j * r.normal(size=(4000, 27, 3)); X *= np.sqrt(n / (abs(X) ** 2).sum((1, 2)))[:, None, None]; e = np.array([F.energy(x, 1., d) for x in X]); s2 = 1.2e16 ** 2 / (n * q["occupied"][0]); scale = .25 * s2 ** 2
    rho = scale * float(e.mean() - E0); zero = scale * abs(E0); g = 106.75 + 81 * 2 + 66 * 2 + 81 * 7 / 4
    o = dict(lowest=E0, typical=float(e.mean()), spread=float(e.std()), lowest_of_4000=float(e.min()), start_scale_GeV=rho ** .25, temperature_GeV=(30 * rho / np.pi ** 2 / g) ** .25, temperature_if_field_starts_at_zero_GeV=(30 * zero / np.pi ** 2 / g) ** .25, height_GeV=1.2e16); print(o); json.dump(o, open("../data/toe_pass13184_typical.json", "w"), indent=1)
