r"""Pass 12885b -- why the F-flat branch protects the massless generation (12884d): span of F-flat singlet directions vs the
common kernel of the first-order determinant functionals delta_{s,v}(Theta) over all class-A cases and Higgs directions.
Works in the physical Theta block (r23 = 0) of the 32-dim 1_23 space; dimensions are counted modulo the p-image."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'explore_pass12884d_first_generation_mass.py')).read()
src = src.split("res = dict(prime=P, witnesses=wit,")[0]
exec(src)
# delta functionals restricted to block 0: evaluate on a basis of the block
B0 = blocksTheta[0]
li = 1
Pr0 = (np.eye(4 * nt, dtype=np.int64) + G32n + (G32n @ G32n % P)) % P
img0 = colspace(Pr0 @ img % P)
funcs = []
for fn in delta_fns:
    funcs.append([fn(B0[:, t]) for t in range(B0.shape[1])])
# also extra random Higgs directions: rebuild a few delta functions with new vv is not available here; use the 18 cases
F = np.array(funcs, np.int64) % P                                   # (cases x dim B0)
# F-flat span inside block 0 (in 32-space), from the r23 = 0 singlet blocks
span = []
rng2 = np.random.default_rng(99)
for bl in bres['blocks']:
    r12, r31, r23 = bl['chars']
    if r23 != 0: continue
    T = bx['Le'][np.ix_(bx['l1'] == r12, bx['l2'] == r31, bx['l3'] == r23)]
    for cc, a, b in random_fflat(T, rng2, tries=120):
        span.append(Ecomp @ (bx['E3'][:, bx['l3'] == r23] @ b % P) % P)
S = np.array(span).T % P
# coordinates of span vectors and image in the B0 basis
def coords(Vs):
    return np.array([solve(B0, Vs[:, t]) for t in range(Vs.shape[1])]).T
Sc = coords(S); Ic = coords(img0)
res = dict(prime=P, block0_dim=int(B0.shape[1]), image_in_block0=int(Ic.shape[1]),
           fflat_span_dim_mod_image=int(rank(np.concatenate([Sc, Ic], 1)) - Ic.shape[1]),
           delta_functionals_rank=int(rank(F)))
# common kernel of all delta functionals (contains the image)
Kc = nullspace(F)
res['common_kernel_dim_mod_image'] = int(rank(np.concatenate([Kc, Ic], 1)) - Ic.shape[1])
res['fflat_span_inside_common_kernel'] = bool(rank(np.concatenate([Kc, Sc], 1)) == rank(Kc))
res['fflat_span_equals_common_kernel'] = bool(rank(np.concatenate([Sc, Ic], 1)) == rank(np.concatenate([Kc], 1)) and res['fflat_span_inside_common_kernel'])
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', f'explore_pass12885b_fflat_protection_structure_p{P}.json'), 'w'), indent=1)
