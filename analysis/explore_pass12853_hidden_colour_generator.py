r"""Pass 12853 -- targeted Z6-II models with a confining hidden SU(3) x SO(10) (the k_Y = 4/3 loophole of pass 12852).
Hidden shift V_hid = (1/3,1/3,1/3,0^5) breaks E8' -> SU(3) x SO(10) x U(1); hidden Wilson-line components are zero so this
survives.  The visible shift V_vis and Wilson lines W3 (= W4, order 3) and W2 (order 2) are random, subject to the
modular-invariance conditions (Ploger, Ramos-Sanchez, Ratz, Vaudrevange, hep-th/0702176):
  6(V^2 - v^2) = 0 mod 2,  3 W3^2 = 0 mod 2,  3 V.W3 = 0 mod 2,  2 W2^2 = 0 mod 2,  2 V.W2 = 0 mod 2,  W3.W2 = 0 mod 2 (as checked by the Orbifolder),
with v = (0,1/6,1/3,-1/2), 6V, 3W3, 2W2 in E8 x E8.  Writes Orbifolder model files (labels H0, H1, ...).
Usage: python explore_pass12853_hidden_colour_generator.py N OUTDIR"""
import sys, os, random
from fractions import Fraction as F
def e8_random(rng, maxa):
    while True:
        half = rng.random() < 0.5
        if half:
            a = [F(2 * rng.randint(-maxa, maxa - 1) + 1, 2) for _ in range(8)]
        else:
            a = [F(rng.randint(-maxa, maxa)) for _ in range(8)]
        if sum(a) % 2 == 0: return a
def dot(x, y): return sum(a * b for a, b in zip(x, y))
def isint(x): return x.denominator == 1
def even(x): return isint(x) and x.numerator % 2 == 0
v2 = F(1, 36) + F(1, 9) + F(1, 4)
Vh = [F(1, 3)] * 3 + [F(0)] * 5
HIDW = int(os.environ.get('HIDW', '0'))   # 1: allow hidden W3 component in {0, V_hid, 2 V_hid} (preserves SU(3) x SO(10))
MAXV = int(os.environ.get('MAXV', '4'))
def model(rng):
    while True:
        V = [x / 6 for x in e8_random(rng, MAXV)]
        Vfull = V + Vh
        if not even(6 * (dot(Vfull, Vfull) - v2)): continue
        break
    for _ in range(20000):
        W3 = [x / 3 for x in e8_random(rng, 3)]
        if even(3 * dot(W3, W3)) and even(3 * dot(V, W3)): break
    else: return None
    for _ in range(20000):
        W2 = [x / 2 for x in e8_random(rng, 2)]
        if even(2 * dot(W2, W2)) and even(2 * dot(V, W2)) and even(dot(W3, W2)): break
    else: return None
    return V, W3, W2
def fmt(vec): return ', '.join('%5s' % (str(x) if x.denominator != 1 else str(x.numerator)) for x in vec)
if __name__ == '__main__':
    N = int(sys.argv[1]); out = sys.argv[2]; seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    rng = random.Random(seed); os.makedirs(out, exist_ok=True)
    blocks = []; k = 0
    while len(blocks) < N:
        m = model(rng)
        if m is None: continue
        V, W3, W2 = m; z = [F(0)] * 16
        W3h = [F(0)] * 8
        if HIDW:
            k3 = rng.choice([0, 1, 2]); W3h = [k3 * x for x in Vh]
            # mixed conditions with the hidden part: 3 W3^2 and 3 V.W3 must stay even
            W3f = W3 + W3h; Vf = V + Vh
            if not (even(3 * dot(W3f, W3f)) and even(3 * dot(Vf, W3f)) and even(dot(W3f, W2 + [F(0)] * 8))): continue
        rows = [V + Vh, z, z, z, W3 + W3h, W3 + W3h, W2 + [F(0)] * 8, z]
        blocks.append('begin model\nLabel:H%d\nSpaceGroup:Geometry/Geometry_Z6-II_G2xSU3xSU2^2.txt\nLattice:E8xE8\nShifts and Wilsonlines:\n%s\nend model\n'
                      % (len(blocks) + (seed - 1) * N, '\n'.join(fmt(r) for r in rows)))
    for c in range(0, N, 25):
        open(os.path.join(out, 'c%03d.txt' % (c // 25)), 'w', newline='\n').write('\n'.join(blocks[c:c + 25]))
    print(len(blocks))
