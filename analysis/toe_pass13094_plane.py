"""Independent check of matter.md in analysis/rocky_toe_replays/ternary_control_common_spectrum_20261222 (83fdcba7a):
F = 1/a_Y - 1/a_2 - (2/3)/a_3 does not feel the partner masses at one loop, so the three link targets can meet only at one scale."""
from fractions import Fraction as Q
from math import exp, log, pi
# Dirac partner shifts (Y^2 trace, SU(2), SU(3)) computed from the quantum numbers, b = 4/3 T
def b(reps): # (multiplicity SU3, SU2, Y)
    y = sum(Q(4, 3) * c * w * y2 * y2 for c, w, y2 in reps)
    t2 = sum(Q(4, 3) * c * Q(1, 2) for c, w, _ in reps if w == 2); t3 = sum(Q(4, 3) * w * Q(1, 2) for c, w, _ in reps if c == 3)
    return y, t2, t3
def F(v): return v[0] - v[1] - Q(2, 3) * v[2]
down = b([(3, 1, Q(-1, 3))])                                            # D partner, singlet
bidoublet = b([(1, 2, Q(1, 2))])                                        # Delta = (2,2): one Dirac doublet
up = (Q(80, 9), Q(16, 3), Q(16, 3))                                     # 45-type partner as used by join_couplings
def base():
    bl = Q(2, 3) * 3 * (12 * Q(1, 36) + 4 * Q(1, 4)) + Q(1, 3) * 4 * Q(1, 4)   # (B-L)/2: families, H_L + H_R
    b2 = Q(-22, 3) + Q(1, 3) * 12 + Q(1, 6); b3 = Q(-7)
    return b2 + bl, b2, b3
def scale(v=1e12, MZ=91.19):
    a = [98.35, 29.59, 1 / .118]; sm = [Q(41, 6), Q(-19, 6), Q(-7)]
    at = [x - float(k) / (2 * pi) * log(v / MZ) for x, k in zip(a, sm)]
    f = at[0] - at[1] - 2 / 3 * at[2]; target = 20 * pi - 46 - 30
    return f, target, v * exp((f - target) * 2 * pi / float(F(base())))
if __name__ == "__main__":
    print([F(x) for x in (down, bidoublet, up)], F(base()), scale())
