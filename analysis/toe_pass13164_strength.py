"""Pass 13164d2: from the ceiling to 1/137.
Known idea (Bennett, Nielsen, Froggatt 1993-97; hep-ph/9607278, 9707234): at the smallest distance every force sits exactly at its border, and each of the three families has its own copy of the links; glued together the copies give 3 x (colour, weak) or 6 x (number) weaker forces.
Here with our own measured borders (13163d, 13164c) and with the measured strengths carried up to the Planck length (two loops for the three forces, no new particles).
usage: strength.py"""
import json

import numpy as np

B1 = np.array([41 / 10, -19 / 6, -7])
B2 = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]])


def carry(inv, t0, t1, n=4000, extra=0.0):
    a = np.array(inv, float)
    h = (t1 - t0) / n
    f = lambda a: -(B1 + np.array([extra, 0, 0])) / 2 / np.pi - (B2 @ (1 / a)) / 8 / np.pi**2
    for _ in range(n):
        k1 = f(a)
        k2 = f(a + h / 2 * k1)
        a = a + h * k2
    return a


if __name__ == "__main__":
    mz, mp = np.log(91.19), np.log(1.2209e19)
    s2, al = 0.23122, 1 / 127.95
    low = np.array([3 / 5 * (1 - s2) / al, s2 / al, 1 / 0.118])
    up = carry(low, mz, mp)
    number = up[0] * 5 / 3  # strength seen by the particle of charge 1
    out = dict(at_MZ=low.tolist(), at_Planck=dict(number=float(number), weak=float(up[1]), colour=float(up[2])))
    print("1/strength at the Planck length: number %.1f weak %.1f colour %.1f" % (number, up[1], up[2]))
    rows = []
    for name, c, err in (("light alone, measured border", 1 / 0.205, 0.4),):
        for k in (1, 3, 6):
            a = up.copy()
            a[0] = c * k * 3 / 5
            d = carry(a, mp, mz)
            em = 5 / 3 * d[0] + low[1]
            rows.append(dict(border=name, copies=k, number_at_Planck=c * k, one_over_light_MZ=float(em), one_over_light_everyday=float(em + 137.036 - 127.95), error=err * k))
            print(rows[-1])
    out["from_border"] = rows
    # fair question: how often would a random rule 'small integer x border' land within 9 of 137?
    tries = [(5 / 3 * carry([k / 0.205 * 3 / 5, up[1], up[2]], mp, mz)[0] + low[1] + 9.09) for k in range(1, 13)]
    out["copies_1_to_12"] = [float(x) for x in tries]
    out["within_9"] = int(sum(abs(x - 137) < 9 for x in tries))
    # what is needed below the ceiling with one copy: extra charged particles all the way
    need = (up[0] - 3 / 5 / 0.205) / (mp - mz) * 2 * np.pi
    out["copies_needed"] = float(number * 0.205)
    out["one_copy_needs_extra_screening"] = float(need)
    out["one_family_screens"] = 4 / 3
    print({k: v for k, v in out.items() if k not in ("from_border", "at_MZ")})
    json.dump(out, open("../data/toe_pass13164_strength.json", "w"), indent=1)
