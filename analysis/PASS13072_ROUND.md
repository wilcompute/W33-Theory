# Pass 13072: E8 holds both the abelian family memory (E6_1 x SU(3)_1) and universal Fibonacci anyons (G2_1 x F4_1); tunnelling does not explain S; the family qutrit is topologically protected but its modular symmetry is geometric; a photonic circuit for G162

Script: `analysis/toe_pass13072.py`, data `data/toe_pass13072.json`.

## 1. Masses from tunnelling?
With S_n ~ exp(-L_n/xi) over closed-loop lengths of the hexagonal lattice, only 0.9% of 324 triples give kappa in the data band (random sqrt-spaced null: 0.4%). The hits use long, arbitrary loops (norms 61, 64, 67). **Not a natural mechanism.** S stays an input.

## 2. E6_1 or SU(3)_1?
The two modular data are complex conjugates (T to T^-1), i.e. related by CP, and the real lepton sector (delta_CP = 180 deg) cannot tell them apart. The choice is the chirality of the gauge embedding. The E6 of the heterotic/wall construction selects **E6_1** (spins 0, 2/3, 2/3).

## 3. Protection
Local operators cannot distinguish the three ground states, so the logical qutrit is protected (as in any torus code). But the **modular (rotation) symmetry breaks linearly in the shape deformation**, 0.74 eps (Pass 13032), not exponentially. That symmetry is geometric, not topological, so the 0.3% hexagonality tolerance is a real fine-tuning condition that topology does not remove.

## 4. Photonic circuit for G162 (OAM qutrits l = -1, 0, +1)
- clock D: OAM-dependent phase (spiral phase plate or SLM);
- shift S: cyclic OAM shift (q-plate plus mode sorter);
- Fourier F: three-port multiport (tritter);
- quadratic phase Q = diag(w^(j^2)): SLM phase;
- parity J (l to -l): Dove prism / image inversion.

<D, S, F Q^-1 C (F Q^-1)^-1, J> generates G162/centre (54 elements mod phases, Passes 13065-66). The factor-3 twirl K = 4 P_Bell - 1 needs two OAM-entangled photons (Bell projector). All elements are standard in OAM photonics. Not built.

## 5. A non-abelian partner inside the same E8
Conformal embeddings of E8 level 1, all with c = 8:
- **E6_1 x SU(3)_1** (6 + 2): abelian Z3, the family memory (Pass 13071);
- **G2_1 x F4_1** (2.8 + 5.2): **Fibonacci** anyons (h = 2/5 and 3/5), universal for topological quantum computation;
- E7_1 x SU(2)_1 (7 + 1): semion.

**The same E8 contains both the protected qutrit memory and a universal anyon model.** Whether any physical sector realises G2_1 is open.

This is not a theory of everything.
