"""Pass 13194 F: smallest turn that splits SO(10) into our forces times one extra, and clock charges of the sixteen."""
import itertools, json
def smallest(top=12):
    o = {}
    for n in range(2, top): o[n] = [(a, b) for a in range(n) for b in range(n) if all(x % n for x in (2 * a, 2 * b, a + b, a - b))]
    return o
def charges(a=1, b=2):                                                    # spin weights, halves mod 5 (times 3)
    S = {}
    for s in itertools.product((1, -1), repeat=5):
        if s.count(-1) % 2 == 0: k = (sum(s[:3]), sum(s[3:])); S.setdefault(k, [3 * (a * k[0] + b * k[1]) % 5, 0]); S[k][1] += 1
    return S
NAME = {(3, 2): "e", (3, -2): "N", (1, 0): "Q", (-1, 2): "d", (-1, -2): "u", (-3, 0): "L"}
if __name__ == "__main__":
    s = smallest(); c = {NAME[k]: v for k, v in charges().items()}; print({n: len(v) for n, v in s.items()}, c); json.dump(dict(smallest={n: len(v) for n, v in s.items()}, charges=c), open("../data/toe_pass13194_clock.json", "w"), indent=1)
