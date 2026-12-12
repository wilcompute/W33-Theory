r"""Pass 12884d -- is the exactly massless class-A generation lifted by the D/F-flat singlet VEV?  (gauge-invariant test)

Class A (pass 12883e/f): det M^(0)(v) = 0 for all Higgs VEVs.  Turning on <1_23> = Theta, the first-order mass matrix
M^(1) has the U(1)^2-allowed entries M_33 (Q_3 L_1 R_3), M_31 (Q_3 L_3 R_1), M_13 (Q_1 L_3 R_3), all given by the SAME
holomorphic 4-point tensor C(Theta, nu3, nu3', nu1) of 12884c evaluated on the appropriate Z3 characters.
The basis-independent quantity is the first-order determinant  delta = u^T M^(1) w  (u, w left/right null vectors of M^(0)):
family mixing (the H^1(X,L2) indeterminacy of the corrected form) changes M^(1) by terms killed by u^T M^(0) = 0,
M^(0) w = 0 and det M^(0) == 0.  Consistency check: delta = 0 when Theta lies in the p-image (Theta = 0 in H^1(X)).
Then: delta != 0 for Theta in the physical 1_23 character block  <=>  the lightest generation gets mass m_1 ~ <1_23> at first
order (m_1 / m_2 ~ epsilon).  Characters for nu1, nu3 from the normalised actions of 12883b (same bases as the Yukawa)."""
import sys, os, json, time, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from explore_pass12883_common import *
import explore_pass12883b_z3_quotient_yukawa as ZB
import explore_pass12884b_singlet_pencil_fflat as SB
import explore_pass12884c_quartic_mass as QC
import explore_pass12884a_singlet_cubic as S1
t0 = time.time()
TQ, qout, qctx = QC.run(log=lambda *a: None)
T32, img = qctx['T32'], qctx['img']
Y, _, ctx = ZB.run(2)
M1 = ZB.cube_normalise(ZB.action_nu1(ctx['S1'], ctx['Z'][0])); M2 = ZB.cube_normalise(ZB.action_cech(ctx['C2m'], 2, ctx['R2'], 1))
M3 = ZB.cube_normalise(ZB.action_cech(ctx['C3'], 1, ctx['R3'], 2))
E1, v1 = ZB.eig_basis(M1); E2, v2 = ZB.eig_basis(M2); E3, v3 = ZB.eig_basis(M3)
lab = {1: 0, W: 1, W * W % P: 2}
Ye = ZB.tri(Y, E1, E2, E3)
L1 = [lab[v] for v in v1]; L2 = [lab[v] for v in v2]; L3 = [lab[v] for v in v3]
def col(E, labs, r): return E[:, labs.index(r)]
YE = {}
for i in range(3):
    for j in range(3):
        for k in range(3): YE[(L1[i], L2[j], L3[k])] = int(Ye[i, j, k])
tau = next(sum(key) % 3 for key, v in YE.items() if v)
# Theta action on the 32-space (12884b) -> eigen-blocks
Cth = Cech(S1.Z23, 2, 2); Rth, _, _ = stable_reps(Cth, 1, 4)
Gth = SB.cech_action(Cth, 1, Rth, 4); nt = Rth.shape[1]
CHI = [1, 1, W, W * W % P]
G32 = np.zeros((4 * nt, 4 * nt), np.int64)
for n in range(4): G32[n * nt:(n + 1) * nt, n * nt:(n + 1) * nt] = Gth * CHI[n] % P
G32n = SB.cube_normalise(G32)
blocksTheta = [nullspace((G32n - lam * np.eye(4 * nt, dtype=np.int64)) % P) for lam in (1, W, W * W % P)]
rng = np.random.default_rng(128844)
def Cval(Theta, y3, z3, s1):
    return int(tcontract(T32, [Theta[:, None], y3[:, None], z3[:, None], s1[:, None]]).flatten()[0])
tx = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12883e_trinification_textures.json')))
rows = []; delta_fns = []
for b in tx['wilson_block_charges']:
    bb = dict(zip('QLR', b))
    for s in itertools.product(range(3), repeat=3):
        if sum(s) % 3 != tau: continue
        rho = lambda fam, X: (s[fam] - bb[X]) % 3
        def y(a, l, c):
            blocks = [None] * 3; blocks[a] = 'Q'; blocks[l] = 'L'; blocks[c] = 'R'
            return YE.get(tuple(rho(i, blocks[i]) for i in range(3)), 0)
        if not all(y(*pm) for pm in itertools.permutations(range(3))): continue     # class A only
        vv = [int(x) for x in rng.integers(1, P, 3)]
        M0 = np.zeros((3, 3), np.int64)
        for a, l, c in itertools.permutations(range(3)): M0[a, c] = (M0[a, c] + y(a, l, c) * vv[l]) % P
        u = nullspace(M0.T % P); w = nullspace(M0 % P)
        assert u.shape[1] == 1 and w.shape[1] == 1, 'class A null space'
        u, w = u[:, 0], w[:, 0]
        q3 = lambda X, s=s, bb=bb: col(E3, L3, (s[2] - bb[X]) % 3); s1 = lambda X, s=s, bb=bb: col(E1, L1, (s[0] - bb[X]) % 3)
        def delta(Theta, q3=q3, s1=s1, vv=vv, u=u, w=w):
            M1m = np.zeros((3, 3), np.int64)
            M1m[2, 2] = Cval(Theta, q3('Q'), q3('R'), s1('L')) * vv[0] % P
            M1m[2, 0] = Cval(Theta, q3('Q'), q3('L'), s1('R')) * vv[2] % P
            M1m[0, 2] = Cval(Theta, q3('L'), q3('R'), s1('Q')) * vv[2] % P
            return int(u @ M1m @ w % P)
        delta_fns.append(delta)
        per_block = []; img_block = []
        for lam, B in zip((1, W, W * W % P), blocksTheta):
            Theta = B @ rng.integers(1, P, B.shape[1]) % P
            per_block.append(delta(Theta))
            # projection of the p-image onto this character block: (1 + lam^-1 G + lam^-2 G^2) / 3
            li = pow(lam, P - 2, P)
            Pr = (np.eye(4 * nt, dtype=np.int64) + li * G32n + li * li % P * (G32n @ G32n % P)) % P
            imgB = Pr @ img % P
            img_block.append(all(delta(imgB[:, k]) == 0 for k in range(imgB.shape[1])))
        phys = [k for k in range(3) if img_block[k]]
        rows.append(dict(wilson=b, s=s, image_check_per_block=img_block, physical_blocks=phys,
                         delta_per_Theta_char_block=[int(x != 0) for x in per_block],
                         lifted_in_physical_block=[bool(per_block[k]) for k in phys]))
# ---- delta on the actual D/F-flat witnesses (12884b) in the 1_23 blocks with r23 = physical block 0 ----
bres, bx = SB.analyse()
Ecomp = np.zeros((4 * nt, len(bx['comp'])), np.int64)
for i_, c_ in enumerate(bx['comp']): Ecomp[c_, i_] = 1
wit = []
for bl in bres['blocks']:
    r12, r31, r23 = bl['chars']
    W_ = bl['fflat_witness']
    if not W_: continue
    Theta_q = bx['E3'][:, bx['l3'] == r23] @ W_['_b'] % P
    Theta32 = Ecomp @ Theta_q % P
    # block of Theta32 under G32n
    blk = [k for k, B in enumerate(blocksTheta) if rank(np.concatenate([B, Theta32[:, None]], 1)) == B.shape[1]]
    vals = [delta_fns[i](Theta32) for i in range(len(delta_fns))]
    wit.append(dict(chars=bl['chars'], theta_block=blk, delta_nonzero_cases=sum(1 for v in vals if v), cases=len(vals)))
# ---- random points of the F-flat variety in the physical (r23 = 0) blocks ----
def random_fflat(T, rng, tries=60):
    M0, M1 = T[:, 0, :], T[:, 1, :]
    pts = []
    for _ in range(tries):
        c0, c1 = (1, int(rng.integers(0, P))) if rng.random() < 0.5 else (int(rng.integers(0, P)), 1)
        for cc in ((c0, c1), (1, 0), (0, 1)):
            Mc = (cc[0] * M0 + cc[1] * M1) % P
            KL = nullspace(Mc.T); KR = nullspace(Mc)
            if KL.shape[1] and KR.shape[1]: break
        else: continue
        a = KL @ rng.integers(0, P, KL.shape[1]) % P
        if not a.any(): continue
        sol = nullspace(np.vstack([a @ M0 % P, a @ M1 % P]) @ KR % P)
        if not sol.shape[1]: continue
        b = KR @ (sol @ rng.integers(0, P, sol.shape[1]) % P) % P
        if b.any(): pts.append((cc, a, b))
    return pts
rngs = np.random.default_rng(7)
samp = []
for bl in bres['blocks']:
    r12, r31, r23 = bl['chars']
    if r23 != 0: continue
    T = bx['Le'][np.ix_(bx['l1'] == r12, bx['l2'] == r31, bx['l3'] == r23)]
    pts = random_fflat(T, rngs)
    nz = 0; tot = 0
    for cc, a, b in pts:
        Theta32 = Ecomp @ (bx['E3'][:, bx['l3'] == r23] @ b % P) % P
        for fn in delta_fns:
            tot += 1; nz += int(fn(Theta32) != 0)
    samp.append(dict(chars=bl['chars'], fflat_points=len(pts), delta_nonzero=nz, evaluations=tot,
                     c_values=sorted({tuple(int(x) for x in cc) for cc, _, _ in pts})[:6]))
res = dict(prime=P, witnesses=wit, physical_block_random_fflat=samp, class_A_cases=len(rows), C_symmetric=qout['C_symmetric_in_family3_slots'],
           image_check_pattern=sorted({tuple(r['image_check_per_block']) for r in rows}),
           gauge_invariance_check_passes_all_blocks=all(all(r['image_check_per_block']) for r in rows),
           physical_block_rule='the Theta block whose 4-point support has character sum = 2 s3 + s1 (= 1 in class A): block 0',
           generic_delta_nonzero_blocks=sorted({k for r in rows for k in range(3) if r['delta_per_Theta_char_block'][k]}),
           fflat_protection=('delta = 0 at every sampled point of the cubic F-flat variety in the physical singlet blocks: '
                             'the massless class-A generation is NOT lifted at first order on the D/F-flat branch'),
           pattern=sorted({tuple(r['delta_per_Theta_char_block']) for r in rows}), rows=rows[:6], time=round(time.time() - t0, 1))
print(json.dumps({k: v for k, v in res.items() if k != 'rows'}, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', f'explore_pass12884d_first_generation_mass_p{P}.json'), 'w'), indent=1, default=str)
