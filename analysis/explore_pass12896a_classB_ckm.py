r"""Pass 12896a (step 2) -- class-B quark flavour: monomial mass matrices and a trivial tree-level CKM.
Class B (the physical class, 12895b) has three QLR couplings, one per cyclic block assignment.  M^u_ac = sum_b y(Q_a L_b R_c) v^u_b,
M^d_ac = sum_b y(Q_a L_b R_c) v^d_b with the SAME couplings (u and d are components of the same Q, R blocks; H_u, H_d of the same L_b).
Each (a,c) entry receives at most one coupling, so M^u and M^d are monomial with the same pattern, for any Kaehler factors (diagonal
block metrics) and any Higgs VEVs.  Then the left rotations are permutations in both sectors and |V_CKM| is a permutation matrix:
no quark mixing at the renormalisable level; mixing must come from the singlet (eps) corrections.  Also: generation-wise mass
ratios m_u_i / m_d_i = v^u_b / v^d_b of the Higgs family that feeds that entry (three independent tan(beta)'s)."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
tx = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12883e_trinification_textures.json')))
yb = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12883b_z3_quotient_yukawa.json')))
SUPPORT = {tuple(e[0]) for e in yb['nonzero_eigen_entries']}; tau = yb['tau_label']
rng = np.random.default_rng(12896)
results = []
for b in tx['wilson_block_charges']:
    bb = dict(zip('QLR', b))
    for s in itertools.product(range(3), repeat=3):
        if sum(s) % 3 != tau: continue
        y = lambda blocks: (tuple((s[i] - bb[blocks[i]]) % 3 for i in range(3)) in SUPPORT)
        if not y(('L',) * 3): continue                              # class B only
        coup = [(a, l, c) for a, l, c in itertools.permutations(range(3)) if y(tuple({a: 'Q', l: 'L', c: 'R'}[i] for i in range(3)))]
        for trial in range(5):
            Y = {k: np.exp(1j * rng.uniform(0, 2 * np.pi)) * rng.uniform(0.5, 2) for k in coup}
            kQ, kR = rng.uniform(0.1, 3, 3), rng.uniform(0.1, 3, 3)
            vu, vd = rng.normal(size=3), rng.normal(size=3)
            def mass(v):
                M = np.zeros((3, 3), complex)
                for (a, l, c), yy in Y.items(): M[a, c] += yy * v[l]
                return np.diag(kQ) @ M @ np.diag(kR)
            Mu, Md = mass(vu), mass(vd)
            Uu, su, _ = np.linalg.svd(Mu); Ud, sd, _ = np.linalg.svd(Md)
            V = np.abs(Uu.conj().T @ Ud)
            results.append(dict(monomial=bool(all((np.abs(Mu[r]) > 1e-12).sum() <= 1 for r in range(3))),
                                ckm_is_permutation=bool(np.allclose(np.sort(V, axis=1)[:, :2], 0, atol=1e-10) and np.allclose(V.max(1), 1))))
res = dict(classB_trials=len(results), all_monomial=all(r['monomial'] for r in results),
           ckm_always_permutation=all(r['ckm_is_permutation'] for r in results),
           reading=('tree-level CKM is a permutation (no mixing): the Cabibbo angle and all quark mixing must arise at first order in the '
                    'singlet VEVs, suggesting V_us ~ eps; masses per generation set by the Higgs-family VEVs (three tan(beta)) and Kaehler factors'))
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12896a_classB_ckm.json'), 'w'), indent=1)
