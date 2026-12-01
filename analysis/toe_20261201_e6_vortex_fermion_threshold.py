"""Track the winding-only native fermion mode into the gapless vortex sector."""
import json

import numpy as np
from scipy.integrate import solve_bvp
import sympy as sp

from toe_20261201_e6_staged_monopole_confinement import DATA, load_inputs, zero_roots_and_doublet
from toe_20261201_e6_vortex_profiles import native_metric, vortex_profile


def native_radial_blocks(weights,ids,flux,y):
    cubic = json.loads((DATA/"toe_20261130_signed_e6_cubic.json").read_text(encoding="utf8"))
    pairings = []
    for i in ids:
        pairing = {}
        for term in cubic["triples"]:
            if i in term["t"]:
                a,b = [j for j in term["t"] if j!=i]
                pairing[a],pairing[b] = b,a
        pairings.append(pairing)
    shared = sorted(pairings[0].keys() & pairings[1].keys())
    blocks = [[i,pairings[0][i],pairings[1][i]] for i in shared]
    assert len(blocks)==5 and len(set(sum(blocks,[])))==15
    q = [-w.dot(y)/2 for w in weights]
    assert [q[i] for i in shared]==[2,2,2,-3,-3]
    charge = [w.dot(flux)/4 for w in weights]
    assert all([charge[i] for i in b] == [-sp.Rational(2,5),-sp.Rational(3,5),sp.Rational(2,5)]
               for b in blocks)
    outside = sorted(set(range(27))-set(sum(blocks,[])))
    assert len(outside)==12 and max(abs(charge[i]) for i in outside)<=1
    return {"triplet_blocks":blocks,"unpaired_weight_ids":outside,
            "unpaired_fluxes":[str(charge[i]) for i in outside],
            "coupled_left_weyl_fluxes_in_each_block":["-2/5","-3/5","2/5"]}


def threshold_mode(core,outer,y2):
    inner,background = core
    mesh = np.geomspace(inner,outer,620)
    masses = np.array([1.,y2])
    asymptotic = masses/np.linalg.norm(masses)
    light = np.array([-asymptotic[1],asymptotic[0]])

    def rhs(r,s):
        solution = background.sol(r)
        a1,a2 = solution[2:]
        alpha = -.4*(a1+a2)
        coefficients = np.vstack((alpha,-alpha-a1,-1-alpha-a2))/r
        mass = np.exp(solution[:2]/2)*masses[:,None]
        derivative = coefficients*s
        derivative[0] += (mass*s[1:]).sum(axis=0)
        derivative[1:] += mass*s[0]
        return derivative

    def boundary(left,right):
        return np.array([left[0]-1,left[2]-y2*np.exp(background.sol(inner)[1]/2)*inner/2,
                         right[0]+asymptotic@right[1:]])

    trial = np.vstack((np.exp(-mesh),-np.exp(-mesh),.3*y2*mesh/(1+mesh)**1.6))
    result = solve_bvp(rhs,boundary,mesh,trial,tol=2e-8,max_nodes=20000)
    assert result.success,result.message
    values = []
    for r in [20.,40.,60.]:
        pair = result.sol(r)[1:]
        values.append(float(r**.6*(light@pair)))
    assert abs(values[-1]-values[-2])<1e-7 and abs(values[-1]-values[0])<3e-5
    if y2:
        assert abs(values[-1])>.01
    else:
        assert max(map(abs,values))<1e-12
    return {"winding_yukawa":1,"nonwinding_yukawa":y2,"rescaled_light_tail_at_20_40_60":values,
            "max_scaled_residual":float(max(result.rms_residuals))}


if __name__ == "__main__":
    weights,roots,witness = load_inputs()
    ids,_,_ = zero_roots_and_doublet(weights,roots,witness)
    gram,flux,_,y = native_metric(weights,roots,ids,witness)
    core = vortex_profile(gram,72,2e-9)
    print(json.dumps({"status":"PASS","native_blocks":native_radial_blocks(weights,ids,flux,y),
                      "winding_descendant":{"angular_sector":0,"chirality_sign":-1,
                          "regular_origin_dimension":2,"mixed_normalizable_infinity_dimension":1,
                          "allowed_nonintegrable_tail":"r^(-3/5)",
                          "norm_squared_growth_from_tail":"R^(4/5)",
                          "outer_boundary_controls":[threshold_mode(core,outer,yukawa)
                              for outer,yukawa in [(65,0),(65,.1),(65,.5),(70,.5),(65,1)]]}},indent=2))
