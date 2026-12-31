# Can a self-consistent wall act on one unknown quantum record?

The parallel clock_star_20261231 result and Life v0.95 exhibit an exact nonlinear mean-field wall, with state-dependent rotation sin(mu_n)=g m_n, m_n=2 cumulative probability−1. It correctly labels this as a mean-field model and proves contraction of its local tangent volume. We ask a stronger operational question: could *any* deterministic quantum channel, with an arbitrary initially independent environment, implement its state update exactly on unknown single-record inputs? A two-mode subspace provides an explicit no-go and a sharp error bound.

Choose the incident pair at one interior site (a_n,b_{n+1}) as the only nonzero amplitudes. Its cumulative field is m=|a|²−|b|². The output pair (a'_{n+1},b'_n) is exactly

    F_g(a,b) = [[sqrt(1-g²m²), -g m],[g m,sqrt(1-g²m²)]] (a,b)^T.

This is a norm-preserving nonlinear spin map within a single two-state sector. Other modes have zero amplitudes. Put c=sqrt(1-g²). The two orthogonal z inputs |0>,|1> map to (c,g) and (g,c), respectively. The x inputs |+>,|-> both have m=0 and hence remain unchanged (on the output pair). Thus the same mixed input I/2, decomposed into z-basis or x-basis ensembles, is predicted to lead to

    rho_z=I/2+cg X,     rho_x=I/2.

Their trace distance is cg>0 for 0<g<1. No affine completely positive trace-preserving (CPTP) channel can realize this map for all four inputs. A deterministic isolated single-record implementation would permit signaling if the two decompositions were remotely steered; physical quantum dynamics cannot treat these ensembles differently when no classical side record is supplied. This strengthens the parallel nonunitarity statement: merely moving information to a fixed independent environment does not solve it.

## Quantitative single-copy bound, sharp at one coupling

Let epsilon be the worst trace distance from the ideal nonlinear output on the four pure inputs above. Let b=Tr[X E(I/2)]. From the z ensemble and the inequality |Tr[X(ρ−σ)]|≤2 D(ρ,σ), b≥2cg−2epsilon. From the x ensemble, E(|+>) has X expectation at most 1, and E(|−>) at most −1+2epsilon, so b≤epsilon. Therefore every deterministic channel satisfies epsilon≥2cg/3. At g=1/sqrt(2) this is exactly 1/3. It is attainable on these four states by a physical channel that measures X, maps + to |+>, maps − to (I−X/3)/2. Its output X expectation is 1/3+2x/3. The worst errors on z inputs and minus input are 1/3 and the plus input is perfect. The minimax value is for those four specified inputs, not an optimum for all states.

## No exact deterministic finite-copy simulation of the continuum map

Allow any fixed finite number N of independent identical pure input records. For a deterministic channel on their tensor product, any output expectation is a polynomial in the input Bloch components of degree at most N. Consider pure states with Bloch coordinates (±sqrt(1-z²),0,z), and average the two signed x cases. Odd x terms cancel, leaving a polynomial in z. The actual mean-field prediction for the averaged output X is 2g z² sqrt(1-g²z²). Its square is 4g² z^4(1-g²z²), which has simple roots at ±1/g, impossible for the square of a polynomial. Therefore no finite N deterministic CPTP channel with independent input copies exactly realizes the continuum map at any 0<g<1. Approximation, conditional nonlinear evolution with measurement outcomes, correlated input environments, or a many-body mean-field limit can avoid this restriction. The theorem does not exclude a linear microscopic field-plus-matter model whose nonlinear mean field is only an approximation or depends on physical hidden degrees of freedom.

## Verification

selfwall_channel.py checks seven couplings, exact four-state minimax at g=1/sqrt(2), 404 pure-state pairs and the polynomial simple-root identity. For standard ensemble/no-signaling context see Gisin, https://doi.org/10.1016/0375-9601(90)90786-N. The specific counterexample uses the native mean-field wall's own rotation rule. It does not assert that the parallel simulation violated physical quantum theory, since its approximation status was explicitly stated.
