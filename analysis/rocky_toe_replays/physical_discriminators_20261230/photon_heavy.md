# Exact full compact heavy neutral polarization and controlled low-energy comparison

This supplements photon.md; unlike its compact removable dressing control, keep actual non-removable polarization interaction with all compact sectors. Gauge link A compact, E integer, neutral x,p canonical, Gauss D E=q, finite graph/cell complex. Positive Hamiltonian

    H = sum(E-gx)²/(2ε) + K sum_p[1-cos(CA)_p] + sum(p²+Ω²x²)/2.

For simplicity no neutral spatial gradient term; this is local and finite-coupling. Define Ω_L²=Ω²+g²/ε, ε_eff=ε+g²/Ω², c=g/(ε Ω_L²). Complete square in x to obtain E²/(2ε_eff)+(p²+Ω_L²(x-cE)²)/2. The exact on-link unitary exp(i c Σ E p) shifts x→x+cE and A→A+c p. It commutes with Gauss and is defined for every compact rotor state (integer E); no curvature or monopole projection. Thus after subtracting oscillator vacuum energy

    H' = E²/(2ε_eff) + H_osc,exc(Ω_L)
          + K sum_p[1-cos(CA+c C p)_p].

Unlike the intentionally removable benchmark of photon.md, the residual Peierls operator now couples the gauge field to oscillator momentum. Let P project onto oscillator vacuum, Q=1-P. Then P H' P is *exactly* pure compact Wilson Hamiltonian with K_eff,p=K α_p, α_p=exp(-c² Ω_L ||C_p||²/4), plus constant KΣ(1−α_p). This follows from Gaussian oscillator momentum characteristic functions. No approximation so far. The Q block satisfies QH'Q≥Ω_L Q because electric and residual magnetic terms are nonnegative. Off-diagonal

    ||Q H' P|| <= b = K Σ_p sqrt(1−α_p²).

Indeed Q exp(±i c C_p p)P has norm sqrt(1−α_p²), the compact gauge shifts have norm one, and summing the two terms of cosine gives that per-plaquette bound.

For finite graph and λ<Ω_L, the Schur complement operator P H'P−PH'Q(QH'Q−λ)^−1QH'P differs from P H'P by a negative semidefinite operator of norm at most b²/(Ω_L−λ). Equivalently the block inertia principle counts eigenvalues below λ by the negative spectrum of the Schur complement minus λ (the Q block shifted by λ is strictly positive). Hence if the jth ascending projected eigenvalue f_j<Ω_L, the jth full eigenvalue E_j≤f_j by minmax; testing λ approaching f_j−b²/(Ω_L−f_j) from below gives

    0 <= f_j−E_j <= b²/(Ω_L−f_j).

Compact finite-volume H' has discrete eigenvalues, so multiplicities included. The estimate asserts only the specified low-energy eigenvalues; no high-energy or spectral residue result without additional isolation assumptions. For a normalized low eigenvector, Qnorm <= b/(Ω_L−E_j) by the Q component of eigen-equation. Pure Wilson K_eff differs from K by uniform operator norm at most 2KΣ(1−α_p) plus a constant. With g/Ω fixed, ε_eff remains fixed nontrivially, α=1−O(1/Ω), b=O(number of plaquettes / sqrt Ω). For a bounded-degree spatial growing box with F=O(L³) and fixed physical ε_eff,K, pure ground energy and any fixed O(1) low excitation are bounded by O(F) by a simple trial constant rotor state in neutral sector. If Ω≫L⁴ the norm comparison O(F/Ω) and Schur error O(F²/Ω²) are o(1/L). Thus finite low spectra converge to those of the fixed-elementary-coupling pure compact gauge model on the acoustic O(1/L) energy scale (for corresponding indexed levels below the heavy threshold). It does not prove compact pure sharp residues or a fixed finite Ω thermodynamic result, and does not amount to deriving physical dielectric constants.

This gives a mathematically controlled heavy neutral matter limit retaining *nonzero static dielectric change*, all compact sectors, finite gauge coupling, and a genuinely coupled finite Ω Hamiltonian. The induced finite-volume limit is supported by 27 actual level comparisons in seven controls (square physical rotor m=-10..10 and 15-state normalized oscillator; after exact transform use finite oscillator exponential). Ω=3..192, g/Ω=.8, ε_eff=2.04 from ε=1.4. At Ω=192, Ω_L=231.767, α=.99903359, ground projection error9.3311e-6, bound2.7109e-5; first excited error1.9270e-5, bound2.7304e-5. Max projected matrix residual 7.03e-16. All tests passed. Run python photon_heavy.py. Scope: comparison to pure model, no assertion of a sharp magnetic pole of an interacting fixed finite mass model; field operator residues would next require isolated spectral windows or a direct three-Matsubara certificate on the real model.
