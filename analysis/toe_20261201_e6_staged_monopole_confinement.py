"""Integral monopole and string charges for the native E6 adjoint-first stage."""
from itertools import combinations
from collections import Counter
import json
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form


DATA = Path(__file__).resolve().parents[1] / "data"
ROOT_COLORS = [(2,-2,0,0,0,0,0,0),(0,2,-2,0,0,0,0,0)]
ROOT_WEAK = (0,0,0,2,-2,0,0,0)
ROOT_HIDDEN = (1,1,1,1,1,1,1,1)
FREE = (2,0,0,-2,0,0,0,0)
CONFINED = (-1,-1,-1,1,1,-1,-1,-1)


def load_inputs():
    cubic = json.loads((DATA/"toe_20261130_signed_e6_cubic.json").read_text(encoding="utf8"))
    joint = json.loads((DATA/"toe_20261201_trinification_joint_stabilizer.json").read_text(encoding="utf8"))
    weights = [sp.Matrix(w) for w in cubic["weights"]]
    roots = set()
    for w,v in combinations(weights,2):
        candidate = w-v
        if candidate.dot(candidate)==8:
            roots.add(tuple(map(int,candidate)))
            roots.add(tuple(map(int,-candidate)))
    assert len(roots)==72
    return weights, sorted(roots), joint["SM"]


def zero_roots_and_doublet(weights, roots, witness):
    hypercharge = sp.Matrix(witness["hypercharge_direction"])
    neutral = [i for i,w in enumerate(weights) if not w.dot(hypercharge)]
    assert neutral == [row["i"] for row in witness["singlets"]]
    assert len(neutral)==2
    fixed_roots = [r for r in roots if not sp.Matrix(r).dot(hypercharge)]
    ab = ROOT_COLORS+[ROOT_WEAK,ROOT_HIDDEN]
    expected = ab+[tuple(sp.Matrix(ROOT_COLORS[0])+sp.Matrix(ROOT_COLORS[1]))]
    assert set(fixed_roots)==set(expected+[tuple(-v for v in r) for r in expected])
    assert weights[neutral[1]]-weights[neutral[0]]==sp.Matrix(ROOT_HIDDEN)
    root_pairings = [[int(weights[i].dot(r)/4) for i in neutral] for r in ab]
    assert root_pairings == [[0,0],[0,0],[0,0],[-1,1]]
    return neutral,fixed_roots,root_pairings


def monopole_map(roots, weights, neutral):
    lattice = hermite_normal_form(sp.Matrix.hstack(*(sp.Matrix(r) for r in roots)))
    vectors = ROOT_COLORS+[ROOT_WEAK,ROOT_HIDDEN,FREE,CONFINED]
    assert all(v in roots for v in vectors)
    columns = sp.Matrix.hstack(*(lattice.gauss_jordan_solve(sp.Matrix(r))[0] for r in vectors))
    assert all(x.is_Integer for x in columns) and abs(columns.det())==1
    cocharacters = lattice*columns
    frame_pairing = sp.Matrix([list(weights[i]) for i in neutral])*cocharacters/4
    assert frame_pairing == sp.Matrix([[0,0,0,-1,0,1],[0,0,0,1,0,0]])
    # Integer determinant of the neutral-doublet representation on the two torus columns.
    assert abs(frame_pairing[:,[3,5]].det())==1
    kernel = frame_pairing.nullspace()
    assert kernel == [sp.eye(6)[:,i] for i in (0,1,2,4)]
    # Columns 0--3 are exactly the centralizer coroot lattice; the surviving
    # quotient columns are the color-compensated SM loop and the determinant loop.
    quotient = sp.Matrix([[0,0,0,0,1,0],[0,0,0,0,0,1]])
    determinant_winding = sp.ones(1,2)*frame_pairing
    assert determinant_winding == quotient[1,:]
    return {"e6_coroot_hnf_basis":[[int(x) for x in row] for row in lattice.tolist()],
            "native_magnetic_basis":[list(v) for v in vectors],
            "change_of_basis_determinant":int(columns.det()),
            "neutral_frame_winding_matrix":[[int(x) for x in row] for row in frame_pairing.tolist()],
            "first_stage_monopole_group":"Z^2","final_stage_monopole_group":"Z",
            "final_to_first_monopole_inclusion":[1,0],"first_monopole_to_vortex_winding":[0,1],
            "single_neutral_vector_orbit":"S^3","ordered_two_vector_frame_orbit":"U(2)"}


def global_standard_model(weights):
    color = sp.Matrix([1,1,-2,0,0,0,0,0])
    weak = sp.Matrix([0,0,0,1,-1,0,0,0])
    y = sp.Matrix([2,2,2,-3,-3,0,0,0])
    q = [-w.dot(y)/2 for w in weights]
    color_phase = [w.dot(color)/6 for w in weights]
    weak_phase = [w.dot(weak)/4 for w in weights]
    assert all(n.is_Integer for n in q) and sp.gcd_list(q)==1
    assert all((3*a).is_Integer and (2*b).is_Integer for a,b in zip(color_phase,weak_phase))
    kernel = [(i,j,k) for i in range(3) for j in range(2) for k in range(6)
              if all((i*a+j*b+k*c/6).is_Integer for a,b,c in zip(color_phase,weak_phase,q))]
    assert set(kernel)=={(k%3,k%2,k) for k in range(6)}
    return {"kernel_of_color_weak_hypercharge_cover":kernel,"connected_stabilizer":"S(U(3) x U(2))"}


def projected_vortex_holonomy(weights, roots, neutral, witness):
    basis = hermite_normal_form(sp.Matrix.hstack(*(sp.Matrix(r) for r in roots)))
    ambient_projector = basis*(basis.T*basis).inv()*basis.T
    # The native weight chart has a common component outside the E6 Cartan.
    # First restrict the neutral characters to the actual Cartan subspace.
    frame = sp.Matrix([list(weights[i]) for i in neutral])*ambient_projector
    flux = frame.T*(frame*frame.T).inv()*frame*sp.Matrix(CONFINED)
    unbroken = sp.Matrix(CONFINED)-flux
    y = sp.Matrix(witness["hypercharge_direction"])
    assert unbroken == -2*y/5
    assert frame*flux == frame*sp.Matrix(CONFINED)
    assert all(flux.dot(r)==0 for r in ROOT_COLORS+[ROOT_WEAK])
    exponents = [sp.Mod(w.dot(flux)/4,1) for w in weights]
    counted = Counter(map(str,exponents))
    assert counted == {"0":2,"1/5":10,"2/5":10,"3/5":5}
    assert sp.ilcm(*(e.q for e in exponents)) == 5
    return {"kinetic_inner_product":"ambient simply laced E6 Killing metric",
            "broken_cartesian_flux":[str(x) for x in flux],
            "unbroken_component_in_units_of_native_Y":"-2/5",
            "holonomy_exponent_distribution_mod_one":dict(counted),
            "conditional_holonomy_order":5}


if __name__ == "__main__":
    weights, roots, witness = load_inputs()
    neutral, fixed_roots, character_check = zero_roots_and_doublet(weights, roots, witness)
    print(json.dumps({"status":"PASS","neutral_frame_weight_ids":neutral,
                      "adjoint_centralizer_roots":fixed_roots,
                      "neutral_weights_on_centralizer_simple_coroots":character_check,
                      "charge_map":monopole_map(roots,weights,neutral),
                      "global_final_group":global_standard_model(weights),
                      "orthogonal_vortex_holonomy":projected_vortex_holonomy(weights,roots,neutral,witness)},indent=2))
