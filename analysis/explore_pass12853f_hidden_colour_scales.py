r"""Pass 12853f -- confinement scales of the hidden SU(3) x SO(10) of the k_Y = 4/3 loophole (pass 12852e).
Level-one hidden groups start from the string coupling alpha_str^-1 ~ 45 at M_s = 10^16.15 GeV (one-loop SM running of
alpha_2, alpha_3 to the matching scale gives 46.1 and 44.9).  One-loop Lambda = M_s exp(-2 pi alpha^-1 / b0) with
b0(SU(3)) = 11 - 2 n_f/3 (n_f Dirac triplets), b0(SO(10)) = 88/3 - (4/3)(n_10 + 2 n_16) (Dirac vectors / spinors).
Hidden states carry hypercharge in units of e/12 (charges 1/12..1/3) and are confined into integer-charged hadrons by
charge-centre locking; if their masses exceed Lambda they behave as quirks (macroscopic flux tubes).  One-loop only."""
import json, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
lnMZ = math.log(91.1876); Ms = 10 ** 16.15; L = math.log(Ms) - lnMZ
a3 = 1 / 0.1180 + 7 / (2 * math.pi) * L
a2 = 0.2312 * 127.95 + 19 / 6 / (2 * math.pi) * L
res = {'alpha3_inv_at_Ms': round(a3, 2), 'alpha2_inv_at_Ms': round(a2, 2), 'M_s_GeV': Ms}
def lam(ainv, b0): return Ms * math.exp(-2 * math.pi * ainv / b0) if b0 > 0 else None
tab = {}
for ainv in (44.0, 45.0, 46.0):
    row = {}
    for nf in (0, 1, 2, 3, 4, 6):
        b = 11 - 2 * nf / 3; l = lam(ainv, b); row['SU3_nf=%d' % nf] = None if l is None else '%.3g' % l
    for n10, n16 in ((0, 0), (1, 0), (0, 1), (2, 1), (4, 2)):
        b = 88 / 3 - 4 / 3 * (n10 + 2 * n16); l = lam(ainv, b); row['SO10_n10=%d_n16=%d' % (n10, n16)] = None if l is None else '%.3g' % l
    tab['alpha_str_inv=%g' % ainv] = row
res['Lambda_GeV'] = tab
res['notes'] = ['pure hidden SU(3): Lambda ~ 1e5 GeV; three Dirac triplets: ~ 3e2 GeV; six: ~ 0.04 GeV',
                'hidden SO(10) confines near 1e12 GeV unless it carries many spinors',
                'fractional hypercharges (e/12 ... e/3) are confined into integer-charged hadrons (centre locking); heavy hidden '
                'fermions with m >> Lambda are quirks: Drell-Yan produced through their hypercharge, bound by long hidden strings']
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12853f_hidden_colour_scales.json'), 'w'), indent=1)
