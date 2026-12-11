r"""Pass 12883f -- the rephasing- and normalisation-invariant ratio of the trinification couplings (class A of pass 12883e):
   r = (y123 y231 y312) / (y132 y213 y321),   y_abc = coupling Q_a L_b R_c.
Each (family, block) field occurs exactly once in each triple product, so r is invariant under arbitrary rescaling of the
eigenvectors (holomorphic basis choice) and under the (diagonal, by Z3 x U(1)^2) Kaehler metric: r is physical, and arg r is
the CP-odd invariant of the three-Higgs quark mass determinant  det M = v1 v2 v3 y132 y213 y321 (r + 1).
Computed mod two primes from pass 12883b eigen-entries and identified in Z[w] by matching small Eisenstein numbers."""
import json, os, itertools, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def entries(prime):
    env = dict(os.environ, P12883=str(prime))
    out = subprocess.run([sys.executable, os.path.join(HERE, 'explore_pass12883b_z3_quotient_yukawa.py')], env=env, capture_output=True, text=True, cwd=HERE)
    d = json.loads(out.stdout)
    w = next(a for a in range(2, prime) if pow(a, 3, prime) == 1)
    return {tuple(e[0]): e[1] for e in d['nonzero_eigen_entries']}, d['tau_label'], w
res = {}
ids = {}
for prime in (10009, 10039):
    Ye, tau, w = entries(prime)
    tx = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12883e_trinification_textures.json')))
    vals = set()
    for b in tx['wilson_block_charges']:
        bb = dict(zip('QLR', b))
        for s in itertools.product(range(3), repeat=3):
            if sum(s) % 3 != tau: continue
            def y(a, l, c):
                blocks = [None] * 3; blocks[a] = 'Q'; blocks[l] = 'L'; blocks[c] = 'R'
                return Ye.get(tuple((s[i] - bb[blocks[i]]) % 3 for i in range(3)), 0)
            num = y(0, 1, 2) * y(1, 2, 0) * y(2, 0, 1) % prime; den = y(0, 2, 1) * y(1, 0, 2) * y(2, 1, 0) % prime
            if num and den: vals.add(num * pow(den, prime - 2, prime) % prime)
    # identify each value as (x + y w)/z with small integers
    found = {}
    for v in vals:
        for z in range(1, 13):
            for x in range(-12, 13):
                for yy in range(-12, 13):
                    if (x + yy * w - v * z) % prime == 0:
                        found.setdefault(v, (x, yy, z)); break
                if v in found: break
            if v in found: break
    ids[prime] = sorted(found.values())
    res[f'r_values_mod_{prime}'] = sorted(vals)
res['r_identified_(x+y*w)/z'] = {str(k): v for k, v in ids.items()}
same = ids[10009] == ids[10039]
res['consistent_across_primes'] = same
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12883f_cp_invariant.json'), 'w'), indent=1)
