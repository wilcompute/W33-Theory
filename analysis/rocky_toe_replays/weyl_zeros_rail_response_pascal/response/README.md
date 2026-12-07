# Magnetic response as a weighted network

This extends the parallel `b8e662e` energy ordering into a quantitative response. Consider any finite connected configuration graph and Hermitian hopping H(θ) with diagonal V and oriented edge entry −tₑ exp(iθaₑ), tₑ>0 (reverse is conjugate). Let ψ₀ be the normalized positive ground vector at zero phase. Define cₑ=tₑψ₀(u)ψ₀(v), and Bχ=χ(v)−χ(u). Exactly,

    E₀''(0) = 2 min_χ Σₑ cₑ(aₑ + Bχₑ)².

Proof: for any complex f, the ground-state transform expresses ⟨ψ₀ f,(H(θ)−E₀)ψ₀ f⟩ as Σₑ cₑ|f(u)−exp(iθaₑ)f(v)|². The perturbed simple ground vector is analytic, and conjugation H(−θ)=conj H(θ) makes its first-order change imaginary in a suitable phase convention. Write f=1+iθχ+O(θ²). Taking an arbitrary phase test function gives an upper bound on the coefficient; the true eigenvector gives the corresponding lower bound since its derivative is one of those χ. The minimizer solves Bᵀ diag(c)(a+Bχ)=0. Gauge gradients lie in the kernel, and the Hessian is positive definite on real cycle holonomies. See [Berkolaiko's discrete magnetic perturbation theorem](https://arxiv.org/abs/1110.5373) for established context; the weighted network formula here gives its directly computable ground-state quadratic form for the relay comparator.

Equivalently let C be any independent cycle basis (rows, with C B=0) and let Φ=C a be its phase vector. Minimizing over all edge cochains with those periods yields the response 2 Φᵀ[C diag(1/c) Cᵀ]⁻¹Φ. This matrix includes cross-response between overlapping cycles; assigning separate unweighted loop energies in a multicycle graph generally misses that coupling. The replay compares both the vertex and cycle formulas.

For an isolated cycle carrying unit total inserted phase, the curvature is twice its series conductance, 2/(Σₑ 1/cₑ); on a tree the phase is entirely removable. For the parallel finite-cycle displacement model with signed cutoff one, h=.3, magnetic g=.2, J=1, cycle lengths 3–6, this gives .00897563550, .00132380845, .000152600677, .0000146496418. All match independent spectral perturbation and small-flux finite differences. The series column in the JSON is a cycle-only formula, not a prediction for a multicycle graph or tree. These are static susceptibilities on the configuration graph, not photon pole residues or a spacetime curvature action.

Run `python verify.py` (NumPy).
