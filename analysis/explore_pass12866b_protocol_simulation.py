r"""Pass 12866b -- end-to-end simulation of the single-photon W(3,3) reconstruction (papers/witting_interference) with realistic
errors.  Per triangle (a,b,c): prepare |a'>, reflection R_b' = V(1-2P_b)V^dag, postselect <c'| ; which-path interference term
multiplied by visibility v (loss imbalance / mode mismatch).  Errors: unitary miscalibration exp(i eps H) on every preparation,
reflection and postselection element, either STATIC (one fixed error per Witting state/element) or DRIFTING (fresh per
triangle).  N prepared photons per triangle, multinomial outcomes (c,+i), (c,-i), (not c); sign = sign(n+ - n-), ties random.
Decode with belief propagation (pass 12865b) and report the probability of recovering the symplectic form exactly."""
import json, os, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12865b_bp_decoder_democracy_audit.py')).read().split('rng = np.random.default_rng(128651)')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
res = {}
rng = np.random.default_rng(128662)
def ru(eps):
    H = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)); H = (H + H.conj().T) / 2
    w_, V_ = np.linalg.eigh(H); return V_ @ np.diag(np.exp(1j * eps * w_)) @ V_.conj().T
def measured_signs(eps, vis, N, drift):
    if not drift:
        prep = [ru(eps) @ Vr[k] for k in range(40)]; post = [ru(eps) @ Vr[k] for k in range(40)]; refl = [ru(eps) for _ in range(40)]
    y = np.zeros(len(tris), dtype=int)
    for t, (a, b, c) in enumerate(tris):
        if drift:
            pa, pc, Vb = ru(eps) @ Vr[a], ru(eps) @ Vr[c], ru(eps)
        else:
            pa, pc, Vb = prep[a], post[c], refl[b]
        Rb = Vb @ (np.eye(4) - 2 * np.outer(Vr[b], Vr[b].conj())) @ Vb.conj().T
        a0, a1 = np.vdot(pc, pa), np.vdot(pc, Rb @ pa)
        base = (abs(a0) ** 2 + abs(a1) ** 2) / 4
        inter = vis * np.real(np.conj(a0) * (-1j) * a1) / 2          # Y-quadrature interference term
        pp, pm = max(base + inter, 0), max(base - inter, 0)
        n = rng.multinomial(N, [pp, pm, max(0, 1 - pp - pm)])
        s = np.sign(n[0] - n[1]) if n[0] != n[1] else rng.choice([-1, 1])
        # convert the Y-sign to the triangle equation bit exactly as for the ideal Delta: ideal Y-sign = sign(Im Delta) up to a
        # fixed convention; calibrate the convention on the noise-free ideal values
        y[t] = s
    return y
# calibrate: map Y-sign -> equation bit using the ideal (noise-free, infinite statistics) sign of each triangle
ideal_sign = np.zeros(len(tris))
for t, (a, b, c) in enumerate(tris):
    Rb = np.eye(4) - 2 * np.outer(Vr[b], Vr[b].conj())
    a0, a1 = np.vdot(Vr[c], Vr[a]), np.vdot(Vr[c], Rb @ Vr[a])
    ideal_sign[t] = np.sign(np.real(np.conj(a0) * (-1j) * a1))
# ytrue bit = f(ideal sign) must be a fixed function: check that (ideal_sign == +1) <-> ytrue is either identity or negation
hyp = np.array([int(np.sum(orth[a] & orth[b] & orth[c]) == 4) for a, b, c in tris])     # known from the state labels
res['hyperbolic_triangles'] = int(hyp.sum())
same = np.mean(((ideal_sign > 0).astype(np.uint8) ^ hyp.astype(np.uint8)) == ytrue)
res['calibration_agreement'] = round(float(same), 4)
flip = same < 0.5
def to_bits(signs): return (((signs > 0).astype(np.uint8)) ^ hyp.astype(np.uint8) ^ (1 if flip else 0)).astype(np.uint8)
rows = []
for drift in (False, True):
    for eps in (0.0, 0.05, 0.1, 0.2):
        for vis in (1.0, 0.8):
            for N in (5, 10, 20):
                ok, errs = 0, []
                trials = 8
                for _ in range(trials):
                    sg = measured_signs(eps, vis, N, drift)
                    y = to_bits(sg)
                    errs.append(float(np.mean(y != ytrue)))
                    ok += success(bp(y, max(0.02, min(0.3, np.mean(errs)))))
                rows.append(dict(drift=drift, eps=eps, visibility=vis, photons_per_triangle=N,
                                 sign_error_rate=round(float(np.mean(errs)), 4), recovery=ok / trials))
res['simulation'] = rows
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12866b_protocol_simulation.json'), 'w'), indent=1)
