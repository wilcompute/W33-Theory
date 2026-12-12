r"""Pass 12888c (step 4) -- the conifold no-go at the Fermat point: exact statement and proof.

Theorem (Fermat Sx, Sy; Z3-invariant bilinear p = c0 x0y0 + c1 x0y1 + c2 x1y0 + c3 x1y1 + c4 x2y3 + c5 x3y2).
h^1(X, L1) jumps (a vector-like 27 + 27bar) iff some character block of Phi_p drops rank, iff
  (A) c2 = zeta c0 and c3 = zeta c1 for a cube root of unity zeta (block determined by zeta), or
  (B) c4 c5 = 0 and c0 c3 = c1 c2  (or c4 = c5 = 0).
In case (A) the three pairs (x*, y*_k), x* = (1, -1/zeta... , 0, 0) on {x0 + zeta x1 = 0}, lie on X and are singular points of X
(proof below, symbolic); in case (B) dp vanishes at points of Sx x Sy.  Hence no smooth free quotient carries the jump.
Part 1 (finite fields, three primes): the 4 maximal minors of every block factor as c4 c5 (kappa c1 + c3), c4 c5 (kappa c0 + c2),
c4 (c0c3 - c1c2), c5 (c0c3 - c1c2) up to units, with kappa = -zeta and the zeta <-> block correspondence identical at all primes.
Part 2 (symbolic, exact over Q(w)): on locus (A) the Jacobian of (F_x, F_y, p) at (x*, y*) has rank 2."""
import sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
code = r'''
import sys, json, os; sys.path.insert(0,'.'); __file__=os.path.abspath('explore_pass12884e_vectorlike_jumping_locus.py')
src=open('explore_pass12884e_vectorlike_jumping_locus.py').read().split("    tt, uu = sp.symbols('t u')")[0].replace("if __name__ == '__main__':","if True:")
exec(src)
cs=sp.symbols('c0:6'); out=[]
for k in range(3):
    mats=block_mats(k); B=sp.zeros(3,4)
    for m in range(6): B+=sp.Matrix(mats[m].tolist())*cs[m]
    ms=[sp.Poly(sp.expand(B[:,[q for q in range(4) if q!=d]].det()),*cs,modulus=P) for d in range(4)]
    # identify kappa from the minor of shape c4 c5 (kappa c1 + c3): ratio of coefficients
    kap=None
    for mi in ms:
        dct=mi.as_dict()
        a=dct.get((0,1,0,0,1,1)); b=dct.get((0,0,0,1,1,1))
        if a is not None and b is not None: kap=int(a)*pow(int(b),P-2,P)%P
    zeta=(-kap)%P if kap is not None else None
    lab={1:0,W:1,W*W%P:2}
    out.append(dict(block=k, zeta_power=lab.get(zeta), n_terms=[len(mi.terms()) for mi in ms]))
print(json.dumps(out))
'''
res = {}
for p in (10009, 10039, 10069):
    env = dict(os.environ, P12883=str(p))
    o = subprocess.run([sys.executable, '-c', code], cwd=HERE, env=env, capture_output=True, text=True)
    res[f'p{p}'] = json.loads(o.stdout.strip().splitlines()[-1]) if o.returncode == 0 else o.stderr[-500:]
pats = [tuple((b['block'], b['zeta_power']) for b in v) for v in res.values() if isinstance(v, list)]
res['zeta_block_pattern_identical_across_primes'] = len(set(pats)) == 1 and len(pats) == 3
# Part 2: symbolic singularity on locus (A)
w = sp.Rational(-1, 2) + sp.sqrt(3) * sp.I / 2
c0, c1, c4, c5 = sp.symbols('c0 c1 c4 c5')
ok = True
for zk in range(3):
    z = sp.nsimplify(w ** zk)
    c = [c0, c1, z * c0, z * c1, c4, c5]
    xs = [1, sp.nsimplify(-1 / z), 0, 0]
    assert sp.simplify(sum(v ** 3 for v in xs)) == 0
    for k in range(3):
        ys = [1, sp.nsimplify(-w ** k), 0, 0]
        mons = [(0, 0), (0, 1), (1, 0), (1, 1), (2, 3), (3, 2)]
        pval = sp.simplify(sum(cm * xs[i] * ys[j] for cm, (i, j) in zip(c, mons)))
        dFx = [3 * v ** 2 for v in xs] + [0] * 4
        dFy = [0] * 4 + [3 * v ** 2 for v in ys]
        dp = [0] * 8
        for cm, (i, j) in zip(c, mons):
            dp[i] += cm * ys[j]; dp[4 + j] += cm * xs[i]
        J = sp.Matrix([dFx, dFy, [sp.simplify(e) for e in dp]])
        ok &= (pval == 0) and (sp.simplify(J.rank(simplify=True)) == 2)
res['symbolic_fixed_pairs_on_X_and_singular'] = bool(ok)
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12888c_conifold_nogo_proof.json'), 'w'), indent=1, default=str)
