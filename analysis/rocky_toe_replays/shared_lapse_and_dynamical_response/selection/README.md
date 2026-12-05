# Exactly the same refoliation brackets and calibrated waves, different dynamics

This independent control asks whether passing the joint matter/geometry lapse test selects a specific matter law. It does not. In a restricted single-scalar continuum class the bracket can be solved as a local functional equation, and an infinite family survives. This complements the numerical joint loop, which uses a supplied embedding and has no metric backreaction.

Use canonical pair (φ,π) with {φ(x),π(y)}=δ(x−y). Let q be a positive spatial metric, ρ_q=√det q, p=π/ρ_q, z=q^{ij}∂_iφ∂_jφ. Take H[N]=∫Nρ_q h(p,z,φ) with no lapse derivatives, and D[w]=∫w^i π∂_iφ. Boundary terms are absent (closed space or compact lapses). Functional derivatives are
    δH[N]/δπ = N h_p,
    δH[N]/δφ = Nρ_q h_φ − ∂_i(2Nρ_q h_z q^{ij}∂_jφ).
Antisymmetrizing the bracket cancels all terms where no derivative hits a lapse. With these conventions:
    {H[N],H[M]} = ∫ ρ_q·2h_p h_z q^{ij}(N∂_i M−M∂_i N)∂_jφ.
Hence reproducing D[q^(-1)(N dM−M dN)] on arbitrary nonzero spatial gradients in this ansatz requires and is guaranteed by 2h_p h_z=p. Smoothness gives continuation to z=0; the conclusion concerns open domains of regular data, not evaluation at a single background.

On a locally invertible Legendre branch v=h_p, L=pv−h, p=L_v, h_z=−L_z at fixed p. The closure condition becomes L_v+2v L_z=0, solved locally by L=P(X,φ), X=(v²−z)/2. Spatial coordinate covariance supplies the mixed bracket with the total D acting on both geometry and matter; a fixed external metric is not transformed by a matter-only D. If Einstein gravity is already supplied, the cross terms in the total normal-normal bracket cancel: its normal variation of q is ultralocal in the lapse, and this matter H depends algebraically on q and not on its momentum. The common structure function and the total normal, tangential and mixed brackets survive. A generally covariant action has not been derived from a discrete native rule; the calculation classifies a restricted ansatz and supplies countermodels to uniqueness.

## Matched pressure, energy and linear wave speed, different nonlinear response
Use dimensionless units and X₀=1/2. Compare P₀=X with Pβ=X+β X⁴(X−X₀)⁴. β≥0 is a free parameter in these units. P,P',P'',P''' agree exactly at both X=0 and X=X₀. In particular, the two laws agree in pressure and energy density at the calibrated homogeneous state, and both have linear sound speed 1 and identical first derivative of its square there. On a homogeneous timelike background the field equation's principal terms give c_s²=P'/(P'+2XP''); the stress density is 2XP'−P. See [Garriga–Mukhanov](https://arxiv.org/abs/hep-th/9904176). On X≥X₀ the chosen polynomial gives P'>0, P''≥0, a regular kinetic branch and c_s²≤1 there. Nevertheless (c_s²)''(X₀)=−3β/2, compared with zero in P₀. The mismatch is a calibrated nonlinear readout, not a small change in an assumed speed or coordinate normalization. This is an EFT neighborhood control, not an all-background UV stability or uniqueness claim.

This suggests holding out a second finite-amplitude matter/stress observable in any native lapse-locking test. Exact composition and matched linear propagation are necessary hurdles, but do not fix nonlinear matter response.

Replay: python selection/replay.py (SymPy). It checks the Legendre bracket directly for both supplied Lagrangians, calibration identities, and exact rational held-out predictions.
