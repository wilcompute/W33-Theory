r"""Pass 12855e -- an experimental protocol for the real-dimension witness.
States: 16 Witting rays from the five disjoint bases found in pass 12854b (with linearly independent projectors);
measurements: the five bases (20 outcomes).  T_v = v T + (1 - v)/4 J (white noise of visibility v on the states).
Real QT in dimension d has rank <= d(d+1)/2: excluding d <= 5 needs rank 16 (sigma_16 > 0), excluding d = 4 needs rank 11.
Shot noise: N shots per (state, basis) context -> entry std <= 1/(2 sqrt N); Weyl: |sigma_k(T_hat) - sigma_k(T)| <= ||E||_2 <=
||E||_F.  Report sigma_11, sigma_16 versus v and the N needed for a 5-sigma-style margin sigma_k > 5 ||E||_F."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
exec(src)
m = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12854b_witness_min_and_psd.json')))
B5 = m['example_bases']; effects = [r for b in B5 for r in b]
Tn = np.where(ov > 0.99, 1.0, np.where(ov > 0.2, 1 / 3, 0.0))
# choose 16 states among the 20 rays with independent projectors (greedy on operator vectors)
P = {r: np.outer(rays[r], rays[r].conj()).ravel() for r in effects}
states = []
for r in effects:
    M = np.array([P[s] for s in states + [r]])
    if np.linalg.matrix_rank(M, tol=1e-9) == len(states) + 1: states.append(r)
    if len(states) == 16: break
res = {'states': len(states), 'effects': len(effects)}
T = Tn[np.ix_(states, effects)]
res['rank_T'] = int(np.linalg.matrix_rank(T, tol=1e-9))
rows = []
for v in (1.0, 0.99, 0.95, 0.9, 0.8):
    Tv = v * T + (1 - v) / 4
    s = np.linalg.svd(Tv, compute_uv=False)
    s11, s16 = s[10], s[15]
    # ||E||_F <= sqrt(#entries) / (2 sqrt N)  -> N >= (5 sqrt(n_entries) / (2 sigma))^2
    ne = T.size
    N16 = (5 * np.sqrt(ne) / (2 * s16)) ** 2; N11 = (5 * np.sqrt(ne) / (2 * s11)) ** 2
    rows.append(dict(v=v, sigma_11=round(float(s11), 4), sigma_16=round(float(s16), 4),
                     shots_per_context_exclude_real_d_le_5=int(np.ceil(N16)), shots_per_context_exclude_real_d4=int(np.ceil(N11))))
res['noise_table'] = rows
res['contexts'] = '16 states x 5 bases = 80 preparation/measurement contexts'
# better conditioned: all 20 states of the five bases (still rank 16)
T20 = Tn[np.ix_(effects, effects)]
rows20 = []
for v in (1.0, 0.95, 0.9, 0.8):
    s = np.linalg.svd(v * T20 + (1 - v) / 4, compute_uv=False); ne = T20.size
    rows20.append(dict(v=v, sigma_11=round(float(s[10]), 4), sigma_16=round(float(s[15]), 4), sigma_17=round(float(s[16]), 6),
                       shots_per_context_exclude_real_d_le_5=int(np.ceil((5 * np.sqrt(ne) / (2 * s[15])) ** 2)),
                       shots_per_context_exclude_real_d4=int(np.ceil((5 * np.sqrt(ne) / (2 * s[10])) ** 2))))
res['noise_table_20_states'] = rows20
res['contexts_20'] = '20 states x 5 bases = 100 contexts'
# spread protocol: a spread of W(3,3) (10 disjoint bases = an E6 root / double-six) covers all 40 effects
Bl = [sorted(b) for b in bases]
spread = None
for combo in itertools.combinations(range(40), 10):
    if len({r for i in combo for r in Bl[i]}) == 40: spread = combo; break
T40 = Tn
rowsS = []
for v in (1.0, 0.95, 0.9, 0.8):
    s = np.linalg.svd(v * T40 + (1 - v) / 4, compute_uv=False); ne = T40.size
    rowsS.append(dict(v=v, sigma_16=round(float(s[15]), 4), sigma_17=round(float(s[16]), 6),
                      shots_per_context_exclude_real_d_le_5=int(np.ceil((5 * np.sqrt(ne) / (2 * s[15])) ** 2))))
res['spread_protocol'] = dict(bases=[Bl[i] for i in spread], contexts='40 states x 10 bases = 400', noise_table=rowsS,
                              total_shots_v1=400 * rowsS[0]['shots_per_context_exclude_real_d_le_5'],
                              total_shots_five_basis_v1=100 * res['noise_table_20_states'][0]['shots_per_context_exclude_real_d_le_5'])
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12855e_witness_protocol.json'), 'w'), indent=1)
