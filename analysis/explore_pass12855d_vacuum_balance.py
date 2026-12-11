r"""Pass 12855d -- the parallel vacuum-balance dimension rule (5a6d5f562): a0(d) = 2 n_s + n_v (d-2) - n_f 2^(d/2-1) (complex
scalars, gauge vectors, Weyl fermions; free determinant counting in even d), which for their content gives
6 + 78 d - 159*2^(d/2-1), zero only at d = 4.  Claim tested: a0(4) = 0 is exactly 4-D boson/fermion d.o.f. balance
(2 n_s + 2 n_v = 2 n_f); then for d > 4 the fermion term grows exponentially, for d = 2 a0 = 2 n_s - n_f.  So 'selects d = 4'
holds for every content balanced in 4-D (e.g. any supersymmetric spectrum) and fails for the Standard Model (96 fermionic vs
28 bosonic), which is the light content the paper uses for its fermion-dominated selection of extended space."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def a0(ns, nv, nf, d): return 2 * ns + nv * (d - 2) - nf * 2 ** (d // 2 - 1)
contents = {
    'parallel (81 cplx scalars + 78 vectors + 159 Weyl? as given)': None,
    'Standard Model (H: 2 cplx, 12 vectors, 48 Weyl)': (2, 12, 48),
    'MSSM (49 cplx: 45 sfermion+4 higgs..., 12 vectors, 61 Weyl)': (49, 12, 61),
    'E6 SUSY: 78 vector multiplets + 3x27 chiral': (81, 78, 78 + 81),
    'E6 SUSY: 78 vector + 4x27 chiral (3+1 Higgs)': (108, 78, 78 + 108),
}
res = {}
for name, c in contents.items():
    if c is None:
        res[name] = {str(d): 6 + 78 * d - 159 * 2 ** (d // 2 - 1) for d in (2, 4, 6, 8, 10)}
        continue
    ns, nv, nf = c
    vals = {str(d): a0(ns, nv, nf, d) for d in (2, 4, 6, 8, 10)}
    res[name] = dict(values=vals, zero_dims=[d for d in (2, 4, 6, 8, 10) if a0(ns, nv, nf, d) == 0],
                     balanced_in_4d=(2 * ns + 2 * nv == 2 * nf))
res['theorem'] = ('a0(4)=0 <=> n_s + n_v = n_f; then a0(d)<0 for all even d>=6 and a0(2)=n_s-n_v; d=4 is the unique even zero '
                  'whenever n_s != n_v. The rule therefore encodes 4-D boson/fermion matching (SUSY-like content), not geometry.')
res['SM_dof_4d'] = dict(bosonic=2 * 2 + 2 * 12, fermionic=2 * 48)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12855d_vacuum_balance.json'), 'w'), indent=1)
