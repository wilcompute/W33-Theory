r"""Pass 12899a (step 4) -- which 27bar-induced Majorana terms can make the active neutrinos light?
The parallel rank theorem (e3aa8f33e) and 12895c: with det L alone the active neutrinos are Dirac-paired at the electroweak scale.
A right-handed (nu^c / N, S) Majorana mass in E6 comes from the dimension-five operator 27_i 27_j 27b_k 27b_l / M with <27b> VEVs
(conjugate N-bar, S-bar directions of the D-flat vacuum), giving nu^c_i nu^c_j <Nb_k><Nb_l>/M.
U(1)^2 (S(U(1)^3)) neutrality: e_i + e_j - e_k - e_l = 0  <=>  {i,j} = {k,l} as multisets.  So the Majorana matrix in family space
is supported on the families carrying 27bar VEVs: M_ij != 0 only for i, j in F (the set of families with vector-like pairs and
27bar VEVs).  Rank <= |F|.  The neutral matrix of 12895c augmented by this block: count active states that become light (seesaw)."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
e = np.eye(3)
allowed = {}
for F in ((0, 1), (0, 1, 2)):
    supp = set()
    for i, j in itertools.combinations_with_replacement(range(3), 2):
        for k, l in itertools.combinations_with_replacement(F, 2):
            if np.allclose(e[i] + e[j] - e[k] - e[l], 0): supp.add((i, j))
    allowed[str(F)] = sorted(supp)
res = dict(majorana_support_by_27bar_families=allowed,
           rule='Majorana entries only between families carrying 27bar VEVs (rank <= number of such families)')
# augment the 12895c neutral mass matrix with a Majorana block on the N (3,3) components of families in F and test lightness
src = open(os.path.join(HERE, 'explore_pass12895c_neutral_lepton_spectrum.py')).read().split("rng = np.random.default_rng(12895)")[0]
g = {'__file__': os.path.join(HERE, 'explore_pass12895c_neutral_lepton_spectrum.py')}; exec(src, g)
NEU, E, D = g['NEU'], g['E'], g['D']
def spectrum_with_majorana(F, MR=1.0, v=1e-4, seed=1):
    r = np.random.default_rng(seed)
    vev = [np.zeros((3, 3)) for _ in range(3)]; vev[0][2, 2] = 1.0; vev[1][2, 1] = 0.7
    for f in range(3):
        for (i, j) in [(0, 0), (1, 1), (1, 2)]: vev[f][i, j] += v * r.normal()
    idx = [(f, e_) for f in range(3) for e_ in NEU]
    M = np.zeros((15, 15))
    for x, (a, p) in enumerate(idx):
        for y_, (b, q) in enumerate(idx):
            if a != b: M[x, y_] = D(E(*p), E(*q), vev[3 - a - b])
    for f in F:
        for comp in ((2, 2), (2, 1)):                               # Majorana on N, S of families with 27bar VEVs
            k = idx.index((f, comp)); M[k, k] += MR * (0.5 + r.random())
    U, S_, Vt = np.linalg.svd(M); order = np.argsort(S_)
    nu_idx = [k for k, (f, e_) in enumerate(idx) if e_ == (1, 2)]
    light = [i for i in order if S_[i] < 1e-6]
    nu_weight_light = float(sum(np.sum(np.abs(Vt[i, nu_idx]) ** 2) for i in light))
    ew = [i for i in order if 1e-6 <= S_[i] < 1e-2]
    nu_weight_ew = float(sum(np.sum(np.abs(Vt[i, nu_idx]) ** 2) for i in ew))
    return dict(n_light=len(light), n_ew=len(ew), active_nu_weight_in_light=round(nu_weight_light, 3), active_nu_weight_in_ew=round(nu_weight_ew, 3))
res['with_majorana_two_families'] = spectrum_with_majorana((0, 1))
res['with_majorana_three_families'] = spectrum_with_majorana((0, 1, 2))
res['scan'] = {f'F={F},MR={MR}': [spectrum_with_majorana(F, MR=MR, seed=sd) for sd in range(3)]
               for F in ((0, 1), (0, 1, 2)) for MR in (1.0, 1e-2)}
res['three_family_needed'] = all(d['n_ew'] == 0 for d in res['scan']['F=(0, 1, 2),MR=1.0']) and \
    all(d['n_ew'] > 0 for d in res['scan']['F=(0, 1),MR=1.0'])
res['reading_old'] = ('Majorana masses can only arise for families that carry 27bar VEVs; whether the active neutrinos then become light '
                  'is read off from the augmented neutral spectrum above (active-neutrino weight in the light vs electroweak states)')
# ---- with singlet insertions: 1_12, 1_23, 1_31 carry U(1)^2 charges e1-e2, e2-e3, e3-e1 (orientation reversal gives the same degrees)
qs = [e[0] - e[1], e[1] - e[2], e[2] - e[0]]
def min_singlet_degree(i, j, F, sgn=1):
    best = None
    for k, l in itertools.combinations_with_replacement(F, 2):
        need = e[i] + e[j] - e[k] - e[l]
        for a, b, c in itertools.product(range(5), repeat=3):
            if np.allclose(sgn * (a * qs[0] + b * qs[1] + c * qs[2]), -need):
                d = a + b + c
                if best is None or d < best: best = d
    return best
res['min_singlet_degree_reversed_orientation'] = {str(F): {f'{i}{j}': min_singlet_degree(i, j, F, -1) for i, j in itertools.combinations_with_replacement(range(3), 2)} for F in ((0, 1), (0, 1, 2))}
deg = {str(F): {f'{i}{j}': min_singlet_degree(i, j, F) for i, j in itertools.combinations_with_replacement(range(3), 2)} for F in ((0, 1), (0, 1, 2))}
res['min_singlet_degree_majorana'] = deg
def spectrum_with_singlets(F, eps, seed=1, v=1e-7):   # v small enough that v^2/(eps^2 M) << v << eps^2 M are cleanly separated
    r = np.random.default_rng(seed)
    vev = [np.zeros((3, 3)) for _ in range(3)]; vev[0][2, 2] = 1.0; vev[1][2, 1] = 0.7
    for f in range(3):
        for (i, j) in [(0, 0), (1, 1), (1, 2)]: vev[f][i, j] += v * r.normal()
    idx = [(f, e_) for f in range(3) for e_ in NEU]
    M = np.zeros((15, 15))
    for x, (a, p) in enumerate(idx):
        for y_, (b, q) in enumerate(idx):
            if a != b: M[x, y_] = D(E(*p), E(*q), vev[3 - a - b])
    for f in range(3):
        dg = deg[str(F)][f'{f}{f}']
        for comp in ((2, 2), (2, 1)):
            k = idx.index((f, comp)); M[k, k] += (0.5 + r.random()) * eps ** dg
    S_ = np.linalg.svd(M, compute_uv=False)
    return dict(n_ew=int(np.sum((S_ >= 1e-9) & (S_ < 1e-4))), n_light=int(np.sum(S_ < 1e-9)), smallest_heavy=float(np.sort(S_[S_ >= 1e-4])[0]))
res['two_family_with_singlets'] = {f'eps={eps}': [spectrum_with_singlets((0, 1), eps, seed=sd) for sd in range(3)] for eps in (0.3, 0.2, 0.1)}
res['two_family_with_singlets_no_eps_term'] = [spectrum_with_singlets((0, 1), 0.0, seed=sd) for sd in range(3)]
res['singlet_rescue'] = all(d['n_ew'] == 0 for v_ in res['two_family_with_singlets'].values() for d in v_)
res['reading'] = ('Selection rule: the 27 27 27bar 27bar Majorana operator is U(1)^2-neutral only for {i,j}={k,l}, so the right-handed '
                  'Majorana matrix lives on the families with 27bar VEVs.  With Majorana masses >> v on all three families every '
                  'electroweak-scale neutral state disappears (3 seesaw-light states, 0 EW states, 3 seeds); with only two families '
                  '4 EW-scale neutral states survive.  So a viable neutrino sector needs 27bar VEVs (vector-like pairs) in all three '
                  'families -- or Majorana masses much larger than the VEV scale v.  Toy: random O(1) couplings, v=1e-4.  '
                  'Including singlet VEVs relaxes this: 2e_3-e_1-e_2 = 2 q_31 + q_12, so with 27bar pairs only in families 1,2 '
                  '(the case for all 288 |c1|<=4 vector-like models, 12899c) the third right-handed neutrino gets a Majorana mass '
                  'at order eps^2 (<1_31>^2 with 27bar_1 27bar_1, or <1_23>^2 with 27bar_2 27bar_2 in the other orientation; U(1)^2 selection only; the Z3 character of the coefficient is not computed).  With eps^3 M >> v no '
                  'EW-scale neutral state survives (see two_family_with_singlets): a hierarchical M_R ~ M diag(1,1,eps^2).')
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12899a_majorana_selection.json'), 'w'), indent=1, default=str)
