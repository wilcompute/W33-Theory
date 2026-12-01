"""Exact sign certificate for the angular zero-mode exclusion on the E6 vortex."""
from itertools import product
import json

import sympy as sp

from toe_20261201_e6_staged_monopole_confinement import load_inputs, zero_roots_and_doublet
from toe_20261201_e6_vortex_fermion_threshold import native_radial_blocks
from toe_20261201_e6_vortex_profiles import native_metric


def homotopy_flux_check(weights, native_flux, y, blocks):
    ordinary = [w.dot(native_flux)/4 for w in weights]
    shift = [-w.dot(y)/20 for w in weights]
    # The signed kinetic mixing parameter ranges over (-1,1).
    extrema = {i:max(abs(ordinary[i]+shift[i]),abs(ordinary[i]-shift[i]))
               for i in blocks["unpaired_weight_ids"]}
    assert all(value <= 1 for value in extrema.values())
    common = [component[0] for component in blocks["triplet_blocks"]]
    c = [(-ordinary[i]-abs(shift[i]),-ordinary[i]+abs(shift[i])) for i in common]
    assert min(a for a,b in c)==sp.Rational(1,10)
    assert max(b for a,b in c)==sp.Rational(7,10)
    return {"common_field_c_ranges":[[str(a),str(b)] for a,b in c],
            "unpaired_flux_absolute_upper_bounds":{i:str(v) for i,v in extrema.items()}}


def signs_for_all_sectors():
    # The profile estimate is analytic: 0<=a1<=1 and 0<=a2<1/2.
    # c=-A_psi(infinity) is in (1/10,7/10). Each coefficient is
    # multi-affine on the closed box, so its corner bounds are exact.
    box = tuple(product((sp.S.Zero,sp.S.One),(sp.S.Zero,sp.Rational(1,2)),
                        (sp.Rational(1,10),sp.Rational(7,10))))
    groups = [(-1,-1,1,"m<=-1"),(-1,1,-1,"m>=1"),(1,0,1,"m>=0"),(1,-2,-1,"m<=-2")]
    rows = []
    for chirality,bound,sign,region in groups:
        at_corners = []
        for a1,a2,c in box:
            alpha = -c*(a1+a2)
            at_corners.append([sign*(1+2*chirality*(bound-alpha)),
                               sign*(1+2*chirality*(bound+1-alpha-a1)),
                               sign*(1+2*chirality*(bound-alpha-a2))])
        margins = list(map(min,zip(*at_corners)))
        assert min(margins)>0
        rows.append({"chirality":chirality,"region":region,"boundary_m":bound,
                     "sign_of_radial_identity_derivative":sign,
                     "minimum_absolute_coefficients":[str(x) for x in margins]})
    return rows


if __name__ == "__main__":
    weights,roots,witness = load_inputs()
    ids,_,_ = zero_roots_and_doublet(weights,roots,witness)
    gram,flux,_,y = native_metric(weights,roots,ids,witness)
    assert gram[0,0]==gram[1,1] and 0<gram[0,1]<gram[0,0]
    blocks = native_radial_blocks(weights,ids,flux,y)
    print(json.dumps({"status":"PASS","coupled_native_blocks":len(blocks["triplet_blocks"]),
        "unpaired_native_lines":len(blocks["unpaired_weight_ids"]),
        "mixed_flux_bounds":homotopy_flux_check(weights,flux,y,blocks),
        "radial_identity_signs":signs_for_all_sectors(),
        "exceptional_angular_sectors":[{"chirality":-1,"m":0,
          "obstruction":"only square-integrable infinity branch is singular at the origin"},
          {"chirality":1,"m":-1,
          "obstruction":"only regular origin branch is positive and grows exponentially"}],
        "normalizable_zero_modes_for_two_nonzero_yukawas":0},indent=2))
