"""Solve the unit E6 neutral-frame vortex in a specified BPS effective model."""
import json

import numpy as np
from scipy.integrate import quad, solve_bvp
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

from toe_20261201_e6_staged_monopole_confinement import (
    CONFINED, DATA, ROOT_HIDDEN, load_inputs, zero_roots_and_doublet,
)


def native_metric(weights, roots, ids, witness):
    basis = hermite_normal_form(sp.Matrix.hstack(*(sp.Matrix(r) for r in roots)))
    projector = basis*(basis.T*basis).inv()*basis.T
    charges = sp.Matrix([list(weights[i]) for i in ids])*projector/4
    gram = charges*charges.T
    assert gram == sp.Matrix([[4,1],[1,4]])/12
    canonical = charges.T*gram.inv()*sp.Matrix([1,0])
    y = sp.Matrix(witness["hypercharge_direction"])
    assert canonical-sp.Matrix(CONFINED) == 2*y/5
    determinant = canonical+sp.Matrix(ROOT_HIDDEN)/2
    assert sp.sqrt(determinant.dot(determinant)/y.dot(y)) == sp.Rational(1,5)
    assert charges*determinant == sp.ones(2,1)/2 and charges*y == sp.zeros(2,1)
    return gram, canonical, determinant, y


def vortex_profile(gram, outer, tol):
    c = np.asarray(gram,dtype=float)
    n = np.array([1.,0.])
    inner = 1e-5
    mesh = np.geomspace(inner,outer,430)
    f_linear = mesh/np.sqrt(1+mesh**2)
    start = np.vstack((2*np.log(f_linear),np.zeros_like(mesh),f_linear**2,np.zeros_like(mesh)))

    def rhs(r,data):
        u,a = data[:2],data[2:]
        return np.vstack((2*(n[:,None]-a)/r,r*(c@(-np.expm1(u)))))

    def boundary(left,right):
        near_density = np.array([1.,-np.expm1(left[1])])
        return np.r_[left[2:]-inner**2/2*(c@near_density),right[:2]]

    result = solve_bvp(rhs,boundary,mesh,start,tol=tol,max_nodes=12000)
    assert result.success, result.message
    return inner,result


def vortex(gram, outer, tol):
    c = np.asarray(gram,dtype=float)
    c_inverse = np.linalg.inv(c)
    n = np.array([1.,0.])
    inner,result = vortex_profile(gram,outer,tol)

    def densities(r):
        logs = result.sol(r)[:2]
        fields2 = np.exp(logs)
        return fields2,-np.expm1(logs)

    def energy(r):
        f2,deficit = densities(r)
        shifts = n-result.sol(r)[2:]
        bfield = c@deficit
        return r*(2*np.dot(f2,shifts**2)/r**2 + (bfield@c_inverse@bfield+deficit@c@deficit)/2)

    tension = quad(energy,inner,outer,epsabs=3e-9,limit=140)[0]
    flux = result.sol(outer)[2:]-result.sol(inner)[2:]
    deficits = np.array([quad(lambda r: r*densities(r)[1][i],inner,outer,epsabs=3e-9,limit=140)[0]
                         for i in range(2)])
    assert abs(tension-1)<3e-7 and np.max(abs(flux-n))<3e-7
    np.testing.assert_allclose(deficits,c_inverse@n,atol=3e-7)
    profiles = []
    for r in [inner,.1,.5,1.,2.,4.,8.,16.,outer]:
        u,a = result.sol(r).reshape(2,2)
        profiles.append({"radius":r,"higgs_amplitudes":np.exp(u/2).tolist(),"gauge_profiles":a.tolist()})
    core = np.exp(result.sol(inner)[1]/2)
    assert core>1.01
    return {"outer_radius":outer,"solver_tolerance":tol,"maximum_scaled_equation_residual":
                float(max(result.rms_residuals)),"tension_divided_by_2pi_v_squared":float(tension),
            "frame_flux_divided_by_2pi":flux.tolist(),"second_higgs_core_amplitude":float(core),
            "integrated_higgs_deficits":deficits.tolist(),"profiles":profiles}


def kinetic_mixing(gram,canonical,determinant,y):
    scenarios = []
    for eps in (sp.S.Zero, sp.Rational(1,3), sp.sqrt(2)/10):
        # Orthogonal in the supplied kinetic metric after its trace/Y off-diagonal term.
        flux = canonical-eps*y/5
        unit_y = y/sp.sqrt(y.dot(y))
        unit_broken = determinant/sp.sqrt(determinant.dot(determinant))
        kinetic = sp.eye(8)+eps*(unit_y*unit_broken.T+unit_broken*unit_y.T)
        assert sp.simplify((y.T*kinetic*flux)[0])==0 and abs(eps)<1
        eff = (gram-5*sp.ones(2)/24)+5*sp.ones(2)/(24*(1-eps**2))
        assert eff.is_positive_definite
        # Since q=-w.Y/2 and the full monopole cocharacter exponentiates to 1,
        # a unit-q weight has phase exponent -(2-eps)/10.
        phase = sp.simplify(-(2-eps)/10)
        assert sp.simplify((flux-canonical+eps*y/5).dot(y))==0
        order = int(phase.q) if phase.is_Rational else None
        scenarios.append({"determinant_hypercharge_kinetic_mixing":str(eps),
                          "unit_hypercharge_phase_exponent":str(phase),
                          "holonomy_order_if_finite":order,
                          "effective_abelian_charge_gram":[[str(eff[i,j]) for j in range(2)] for i in range(2)],
                          "mixed_profile":vortex(eff,40,2e-9) if eps else None})
    assert [r["holonomy_order_if_finite"] for r in scenarios]==[5,6,None]
    return scenarios


def cubic_mass_tests(ids,weights,determinant,y):
    cubic = json.loads((DATA/"toe_20261130_signed_e6_cubic.json").read_text(encoding="utf8"))
    a,b,abar,bbar = sp.symbols("a b abar bbar")

    def slice_at(i):
        h = sp.zeros(27)
        for entry in cubic["triples"]:
            if i in entry["t"]:
                j,k = (j for j in entry["t"] if j!=i)
                h[j,k] = h[k,j] = entry["sign"]
        return h

    first,second = map(slice_at,ids)
    mass = a*first+b*second
    squared = (abar*first+bbar*second).T*mass
    norm = a*abar+b*bbar
    assert (squared*squared-norm*squared).applyfunc(sp.expand).is_zero_matrix
    assert sp.trace(squared)==10*norm
    q = [-w.dot(y)/2 for w in weights]
    qd = [w.dot(determinant)/4 for w in weights]
    assert sum(x*z for x,z in zip(q,qd))==0
    for h in [first,second]:
        support = [i for i in range(27) if not h[i,:].is_zero_matrix]
        triplet = sum(q[i]*qd[i] for i in support if abs(q[i])==2)
        doublet = sum(q[i]*qd[i] for i in support if abs(q[i])==3)
        assert (triplet,doublet)==(-sp.Rational(9,5),sp.Rational(9,5))
    return {"mass_squared_nonzero_multiplicity":10,"mass_squared_value":"abs(a)^2+abs(b)^2",
            "gapless_full_mass_kernel_dimension":17,
            "winding_higgs_can_vanish_with_heavy_gap_if_nonwinding_yukawa_nonzero":True,
            "mixed_charge_trace_for_complete_27":"0",
            "heavy_color_triplet_mixed_trace":str(triplet),"heavy_weak_doublet_mixed_trace":str(doublet),
            "doublet_triplet_mixed_threshold_factor":"(9/5) log(M_doublet/M_triplet)"}


if __name__ == "__main__":
    weights,roots,witness = load_inputs()
    ids,_,_ = zero_roots_and_doublet(weights,roots,witness)
    gram,canonical,determinant,y = native_metric(weights,roots,ids,witness)
    profiles = [vortex(gram,outer,tol) for outer,tol in [(28,2e-7),(40,2e-9)]]
    assert abs(profiles[0]["second_higgs_core_amplitude"]-profiles[1]["second_higgs_core_amplitude"])<1e-6
    print(json.dumps({"status":"PASS","native_charge_gram":[[str(c) for c in row] for row in gram.tolist()],
                      "native_unmixed_profiles":profiles,"kinetic_mixing":kinetic_mixing(gram,canonical,determinant,y),
                      "cubic_fermion_mass":cubic_mass_tests(ids,weights,determinant,y)},indent=2))
