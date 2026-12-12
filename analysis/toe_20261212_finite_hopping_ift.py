"""Audit prerequisites for the analytic full-invariant-space finite-hopping IFT.

The proof is in the accompanying report. This checks the prior rational
certificate; it does not numerically solve the full enlarged fixed point.
"""
from fractions import Fraction as F
from pathlib import Path
import json
def run(root):
    p=json.loads((root/'data/toe_20261212_rg_interval_results.json').read_text(encoding='utf-8-sig'))
    q=json.loads((root/'data/toe_20261212_unrestricted_rg_results.json').read_text(encoding='utf-8-sig'))['input_gap_certificate']
    L=max(sum(max(abs(F(a)),abs(F(b))) for a,b in row) for row in p['derivative_intervals'])
    rad=F(p['radius']);err=max(max(abs(F(a)-F(c)),abs(F(b)-F(c))) for (a,b),c in zip(p['map_at_center'],p['center']))
    assert L==F(p['contraction_upper']) and err==F(p['residual_upper'])
    assert L<1 and err+L*rad<rad
    assert all(F(a)<0 for a in p['negative_scale_box_interval'])
    assert max(abs(F(a)-F(b))+rad for a,b in zip(p['center'],q['center']))<F(q['box_radius'])
    assert F(q['uniform_gap_lower'])>0
    # Leading fourth-order image is quartic, so for complementary
    # invariant couplings z, derivative is [J K; 0 0].
    # Arbitrary finite K has no effect on eigenvalues. The lower block
    # gives identity in I-Df, invertible because ||J||<1.
    # For even analytic t, complementary output has first possible
    # normalized degree t^4 by PH degree filter at sixth order.
    return dict(contraction_upper=str(L),margin=str(1-L),center_residual=str(err),box_radius=str(rad),
        gap_lower=q['uniform_gap_lower'],normalization_scale_interval=p['negative_scale_box_interval'],
        enlarged_jacobian='[[J,K],[0,0]]',eigenvalues='spec(J) union zeros',complement_first_possible_power=4,
        conclusion='conditional on prior representation and symmetry closure: unique local real analytic exact spectral fixed-shape branch, locally attractive for sufficiently small |t|; no explicit radius or coefficients of full branch')
if __name__=='__main__':
    import sys
    print(json.dumps(run(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]),indent=2))
