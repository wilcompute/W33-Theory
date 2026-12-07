# On-shell continuation of the lapse–strain discriminator

The previous fixed-source test distinguished R² and Ricci² in two metric rectangles. A source coefficient alone is basis-dependent. This extension specifies genuine matter scattering amplitudes and the invariant combinations that can be inferred. Latest parallel master inspected at 708797b9 (Gauss cycle detection and exchange-count causal depth); neither that report nor preceding Gauss/clock packet replaces this benchmark.

## Canonical conventions and redundant terms

Use signature (−,+,+,+), four dimensions, and EH term R/(2κ²). Baseline matter consists of canonically normalized distinct real massless scalars φ, χ and, where named, σ, minimally coupled with no self interactions. Deform the action by a R² + b R_{μν}R^{μν}. This is a first-order perturbation in a,b and a leading tree-level low-energy calculation, not a nonperturbative ghost analysis. For context see [Burgess, gravitational effective field theory](https://doi.org/10.12942/lrr-2004-5) and the explicit scalar-amplitude field-redefinition treatment of [Momentum-dependent field redefinitions in asymptotic safety](https://doi.org/10.1103/PhysRevD.110.026001).

In D=4 the trace of G is −R and G_{μν}G^{μν}=R_{μν}R^{μν}. Put E_{μν}=G_{μν}−κ²T_{μν}. The difference

    a G² + b G_{μν}G^{μν} − κ⁴(a T²+b T_{μν}T^{μν})

is exactly E contracted against a g^{μν}(G+κ²T)+b(G^{μν}+κ²T^{μν}). Since δS₀/δg^{μν}=sqrt(-g)E_{μν}/(2κ²), an explicit local perturbative metric redefinition removes the difference. This replacement is valid for the on-shell amplitude to first order in the coefficients; it is not an asserted equality of off-shell stress responses. Ricci curvature terms alone are thus invisible to the vacuum on-shell external-graviton tree amplitude at this order. A vacuum Ricci-flat tidal trajectory is not an independent discriminator for them; matter is needed here.

## Two-body scalar scattering

For distinct scalars the mixed contact Lagrangian is

    2κ⁴ [a (∂φ)²(∂χ)² + b (∂φ·∂χ)²].

Label all massless legs incoming, φ on 1 and 3 and χ on 2 and 4, with s=−(p₁+p₂)², t=−(p₁+p₃)² and u=−(p₁+p₄)². The common Einstein pole amplitude is subtracted at the same measured κ. The new coefficient in S=1+iM (suppressing delta functions) is

    ΔM(φχ→φχ) = κ⁴ [2a t² + b (s²+u²)].

At E=1 per incoming particle, two **finite** center-of-mass angles, with cos θ=3/5 and 0, give coefficient rows (32/25,656/25) and (8,20); their determinant is −4608/25. Finite angles avoid interpreting the divergent forward Einstein pole as a finite observable. Small corrections can also be accessed by interference with a common nonzero Einstein tree amplitude. Neither the purely gravitational pole nor its residue shifts at this order. Using only one minimally coupled massless scalar collapses this discrimination: for a single classical scalar T² and T_{μν}T^{μν} both equal ((∂φ)²)² in four dimensions, so identical-scalar scattering constrains their sum (plus any native contact).

If baseline EFT includes independent contacts c₁ (∂φ)²(∂χ)² + c₂ (∂φ·∂χ)², only c₁+2κ⁴a and c₂+2κ⁴b are measured. The labels a,b separately are a convention, not observables; we isolate them by choosing a matched minimal basis with no extra four-derivative contacts. The pole-subtracted angular coefficients themselves are invariant.

## Inelastic extension: four-point-blind field-dependent term

Now set constant a,b to zero and add σ(a₁R²+b₁ Ricci²), with asymptotic σ background zero. The same field redefinition with a prefactor σ induces σ times the displayed stress contacts. At leading tree order this deformation affects no elastic four-point amplitude but creates the amplitude φχ→φχσ, which baseline forbids by σ parity. For incoming labels 1 and 2, outgoing legs 3,4,5 with labels φ,χ,σ (all momenta written incoming), define sᵢⱼ=−2pᵢ·pⱼ. Then

    ΔM₅ = κ⁴[2a₁ s₁₃ s₂₄ + b₁(s₁₂ s₃₄+s₁₄ s₂₃)].

Choose incoming physical momenta (6,0,0,±6) and final momenta (3,3,0,0), (4,0,4,0), (5,−3,−4,0) (energies first) in the displayed species order. Swap the last two final momenta in a second run. The two exact amplitude rows at κ=1 are (3456,5184) and (4320,9072), determinant 8957952. Momentarily large integers are units only: all momenta can be scaled by any positive small factor and each row scales as its fourth power. These are observable amplitude directions; with zero baseline, direct rate measurements determine squared magnitudes and require extra channels or interference to resolve signs. Independent five-point matter contacts shift the same invariant coefficient combinations. More generally for nonconstant F and any order in its Taylor expansion, the lowest new flavor-tagged contact involves the corresponding number of extra external scalar legs.

## Independent replay

Run `python replay.py` (standard library only). It checks exact rational on-shellness and momentum conservation, constructs each scalar pair stress tensor, checks transfer-momentum transversality, propagates via the linear Einstein harmonic-gauge solution `h=2κ² (T−η Tr(T)/2)/q²`, evaluates the full linear Ricci tensor (including longitudinal terms), and contracts the two insertions. Every result exactly agrees with the field-redefined contact expression. The independent angle and inelastic determinant certificates are in `results.txt`. This does not include loops, radiation, finite-volume scattering, or a physical W33 realization.
