r"""Pass 12900c (step 1, partial) -- solvability conditions of the type-2 Koszul lift (design note TOE_PASS12899_TYPE2_KOSZUL_LIFT_PLAN).
A = Sx x Sy, N = O(1,1).  The lift for the 1_31 (and 1_12) four-point couplings solves, at A level,
   dbar Psi1 = Psi0    in  L3 - N   (needs H^3(A, L3 - N) = 0 for the class to vanish),
   dbar K    = ...     in  L3       (needs H^2(A, L3) = 0),
and the analogous conditions for the 1_12 channel in L2 (H^3(A, L2 - N), H^2(A, L2)) and for every family bundle.
Computed by Kuenneth from exact del Pezzo cohomology (12893d machinery) for the physical triple."""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12893d_vectorlike_box4.py')).read().split("curves = []")[0]
g = {'__file__': os.path.join(HERE, 'explore_pass12893d_vectorlike_box4.py'), '__name__': 'x'}; exec(src, g)
X, Y, surf_h, kun, Hcls = g['X'], g['Y'], g['surf_h'], g['kun'], g['Hcls']
def A_coh(L, shiftN=0):
    a7 = np.rint(X['K'] @ np.array(L[:3], float)).astype(int) - shiftN * Hcls
    b7 = np.rint(Y['K'] @ np.array(L[3:], float)).astype(int) - shiftN * Hcls
    return [int(v) for v in kun(surf_h(a7, X), surf_h(b7, Y))]
Ls = {'L1': [-2, -3, -2, 1, 1, 1], 'L2': [1, 0, 1, -1, -1, -1], 'L3': [1, 3, 1, 0, 0, 0]}
res = {}
for k, L in Ls.items():
    res[k] = dict(H_A_L=A_coh(L), H_A_L_minus_N=A_coh(L, 1))
for (i, j) in (('L3', 'L1'), ('L1', 'L2'), ('L2', 'L3')):
    L = [a - b for a, b in zip(Ls[i], Ls[j])]
    res[f'{i}-{j}'] = dict(H_A_L=A_coh(L), H_A_L_minus_N=A_coh(L, 1))
cond = dict(H3_A_L3_minus_N_zero=res['L3']['H_A_L_minus_N'][3] == 0, H2_A_L3_zero=res['L3']['H_A_L'][2] == 0,
            H3_A_L2_minus_N_zero=res['L2']['H_A_L_minus_N'][3] == 0, H2_A_L2_zero=res['L2']['H_A_L'][2] == 0)
res['conditions'] = cond
res['reading'] = ('Kuenneth bounds of A-level cohomology (entries are lower bounds when the del Pezzo cohomology is not forced; '
                  'see surf_h); the type-2 lift steps are unobstructed iff the listed groups vanish')
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12900c_type2_lift_solvability.json'), 'w'), indent=1)
