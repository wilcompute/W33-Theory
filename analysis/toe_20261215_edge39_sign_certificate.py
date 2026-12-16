"""Combine exact rational continuum tail and conservative roundoff bound.
IEEE binary64 or better; all shifts and gaps are exact small integers.
Normalize by the identical positive floating SCALE used in archived sum,
so no reliance on an enclosure for pi is needed to certify sign."""
import json, numpy as np
from fractions import Fraction as F
from pathlib import Path
from toe_20261215_sixth_continuum import SCALE
P=Path(__file__).parent
def main():
 q=json.loads((P/'toe_20261215_sixth_edge39_K24_results.json').read_text())
 t=json.loads((P/'toe_20261215_certified_continuum_tail_K24_results.json').read_text())
 # each pattern has <= 2 free split variables and h range <= 2K
 # (edge39 has >=4 bond arms, at least one singleton).
 # adjacent pattern has <= (2K)^2. At most (2K)^3 rows,
 # each evaluated by 64-subset recurrence, max 63 additions per node.
 # Expanded terms have <=6 insertions and 5 inverse-gap factors,
 # hence < 2,000 rounding operations per monomial's coefficient path.
 # Across summation of <=110592 rows, 303 per-pattern sums, casts and
 # final sum, 10^7 is a deliberately conservative path-length bound.
 # No underflow/overflow: even largest possible denominators/products
 # are bounded by (6*24)^2*1382 per gap, factors >= 1/(24²).
 assert np.finfo(float).eps==2**-52 and np.finfo(np.longdouble).eps<=2**-52
 u=F(1,2**52);N=10_000_000;gamma=N*u/(1-N*u)
 absmajor=F(t['whole_absolute_sum_upper']);rounding=gamma*absmajor
 center=F.from_float(q['sixth'])/F.from_float(SCALE);tail=F(t['dimensionless_tail_upper'])
 lo=center-rounding-tail;hi=center+rounding+tail
 assert hi<0
 return {'cutoff':24,'center_dimensionless_exact_float_ratio':str(center),'dimensionless_tail_exact':str(tail),'roundoff_bound_exact':str(rounding),'lower_exact':str(lo),'upper_exact':str(hi),'dimensionless_interval':[float(lo),float(hi)],'scaled_interval_approx':[float(lo)*SCALE,float(hi)*SCALE],'strictly_negative':True,'scope':'absolute rational tail plus conservative standard IEEE rounding bound for archived computation, not interval-enclosed pi conversion. Assumes labeled support census and recurrence as previously proved; no physical interpretation.'}
if __name__=='__main__':
 r=main();(P/'toe_20261215_edge39_sign_certificate_results.json').write_text(json.dumps(r,indent=2)+'\n');print(r)
