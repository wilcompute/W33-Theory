# Real fermionic orbital shell selects tetrahedral coordination, with a vacancy-induced failure mode

Baseline master 8321c4d675eb08f30822fbc2fa7dd4a3e2965db9 (Life 0.122), previous port_shell and geometry.md on the alternating permutation shell and readiness reservoir. The previous alternating representation selected at most d+1 labels under a supplied exchange penalty, but labels were not physical orbitals. Here replace the label shell by actual spinless fermionic spatial modes and directional hybridization. The new model selects a tetrahedron and a four-contact count under explicit energy conditions, yields a physical orientation-sensitive many-fermion transfer amplitude, and exposes a strong failure of that geometry when the vacancy is an actual missing bonding electron. It is not a derivation of space or of spin-statistics.

## 1. A local orbital frame acquires tetrahedral geometry by minimizing a fermionic energy

Use four real central spatial orbitals: one s scalar and three real p vector orbitals. Central energy Δ>0, candidate ligand orbital energy zero. Each candidate points in a unit direction n∈S² and couples by a normalized hybrid vector

    v(n)=(sqrt(p), sqrt(1-p) n_x, sqrt(1-p) n_y, sqrt(1-p) n_z),

with 0<p<1 and common hopping t. This is a supplied rotationally covariant s+p coupling, not a derivation of atomic orbital content. For m occupied available ligand orbitals put their hybrid rows into V. The actual number-conserving spinless fermion Hamiltonian has one-particle matrix

    H=[ Δ I_4   t V^T
        t V     0_m ].

For m fermions (one per available ligand before hybridization), fill all lower bonding branches and any remaining ligand zero modes. A nonzero Gram eigenvalue x of V^T V lowers the occupied energy by

    f(x)=(sqrt(Δ²+4t²x)−Δ)/2.

Therefore E_bind=−Σ f(x), with rank at most four, trace Σx=m. The function f is strictly increasing and strictly concave.

For four candidates and arbitrary p, write the Gram as scalar/vector blocks. Its scalar entry is 4p, lower vector trace 4(1-p), and cross block proportional to Σ_i n_i. Matrix pinching into those blocks cannot decrease Σ f of the eigenvalues: it majorizes the pinched spectrum in the usual concave trace inequality direction. Averaging the three vector eigenvalues then gives the exact binding upper bound

    Σ f(x) ≤ f(4p)+3 f(4(1-p)/3).

Equality requires zero mean direction and isotropic second moment Σ n_i n_i^T=(4/3)I. A regular tetrahedron realizes both. Conversely if four unit directions realize those conditions, the 3×4 direction matrix N satisfies NN^T=(4/3)I and N 1=0, so N^T N=(4/3)(I−11^T/4); hence every distinct pair has dot product −1/3. Thus the minimizer is a regular tetrahedron up to rotation/reflection/permutation for EVERY 0<p<1, not because tetrahedral directions or the sp3 weight were imposed. Six p choices and 900 random continuous direction configurations independently check the inequality and strict excess.

For p=1/4 the four tetrahedral hybrids are exactly orthonormal, and the selected central orbital modes span all four local channels. The model uses real spatial orbitals and real directional vectors, so this local frame result is different from merely putting fermionic signs on arbitrary spatial-slot labels. It is the familiar s/p hybrid representation in a deliberately minimal bonding model; the global energetic count and its dynamical vacancy tests below are the project-specific derivations.

## 2. Four contacts globally optimal under an explicit physical activation-energy interval

Add positive availability cost c per activated ligand. This can arise from emptying a reservoir orbital of energy −c, as implemented in Section 5, or from an earlier dimer activation energy. Set p=1/4. For m≤4, Jensen with at most m nonzero Gram eigenvalues gives E_m≥m(c−f(1)), attained by any subset of a tetrahedron. For m≥4, Jensen with four eigenvalues gives E_m≥c m−4 f(m/4). The lower bounds are continuous at m=4. Strict concavity implies the overcapacity lower bound increases for m>4 provided c>f'(1), while the undercapacity bound decreases through m=4 provided c<f(1). The resulting nonempty exact interval is

    t²/sqrt(Δ²+4t²) < c < (sqrt(Δ²+4t²)−Δ)/2.

Within it, m=4 with tetrahedral directions is the unique global optimal count among all m, even if arbitrary continuous unit directions are available and there is no imposed count cap. For Δ=t=1, the interval is (.4472135955,.6180339887); use c=.52. The tetrahedral energy is −.392135955, while a four-direction coplanar square has energy −.183785300. This is not the prior vacancy exchange kinetic saturation mechanism; it is actual filled-shell hybridization energy with physical fermionic occupancy. The positive activation cost remains a material/reservoir parameter, not a universal constant.

At the selected p=1/4 geometry, let tangent perturbations δn_i change the Gram G=VV^T. To first order δG_ij=(3/4)(δn_i·n_j+n_i·δn_j); diagonal and trace remain zero. The leading angular energy cost is

    δE = t^4/(Δ²+4t²)^(3/2) Tr(δG²)+O(δn³).

The eight-dimensional tangent Hessian at t=Δ=1 has three global rotation zero modes and five positive stiffnesses: .3577708764 threefold and .5366563146 twofold (4/5^(3/2),6/5^(3/2)). The numerical Hessian comes from the explicit Gram Jacobian and four small-angle exact energy checks converge to the quadratic prediction. This gives a local restoring-force/shape susceptibility in this orbital model, not a derivation of gravity.

## 3. Physical antisymmetric shell and an orientation amplitude

The bonding Hamiltonian is second-quantized with the canonical anticommutation relations, not with a sign convention on labels. Four central modes have exact fermionic occupancy bound n_hub≤4 at any energy or temperature, independent of number of external ligands. At tetrahedral geometry the transfer from four occupied ligand orbitals into all four fixed central orbitals has many-body amplitude

    <full hub|exp(−i H_Fock τ)|full ligands> = det U_hub,ligand(τ).

This determinant is forced by CAR antisymmetry. For orthonormal tetrahedral hybrid V, the off-diagonal single-particle propagator is a common two-level transfer amplitude times V^T. At τ=π/sqrt(5), Δ=t=1, the total filled-shell transfer probability is (4/5)^4=.4096. A reflection of the physical directions relative to the same oriented central s,p frame changes det V's sign, whereas a proper rotation preserves it. All three cases are verified independently by constructing and exponentiating the 70D four-fermion physical Fock Hamiltonian with explicit occupation parity signs. Residual between the determinant and Fock amplitudes is 1.97e-15; reflected amplitude reverses exactly to tolerance while transfer probability stays unchanged.

This is a physical occupied-orbital sign shell. A sign from passive relabeling of all physical orbitals is still a convention, and the reflected determinant sign alone is not observable without a fixed physical frame and coherent path comparison. It does not establish a universal sign representation for permuting candidate spatial sites. At full central occupancy the central shell is unique exterior state of its four local orbitals, independently of the size of any candidate catalogue.

## 4. A real missing electron destroys the desired closed-shell geometry

Distinguish a separate combinatorial vacancy marker (as in prior attachment clock) from removing an actual electron from the orbital bonding shell. For four ligands but only three electrons, the square is now preferred over the tetrahedron:

    tetrahedron +.225898034
    square      −.183785300

with t=Δ=1,c=.52,p=1/4. The square distributes its four units of hybrid norm into only three nonzero bonding eigenvalues; filling the three lower states keeps all its binding energy. The tetrahedron instead loses a whole bonding state. This is a concrete Jahn-Teller-like obstruction: the geometry is selected by a genuinely filled shell, and adding a real orbital vacancy changes the constitutive energy. It is not legitimate to identify the earlier mobile vacancy clock with a hole in this scaffold while assuming the tetrahedral frame persists.

A separate marker species or energy-isolated selector channel could preserve the filled geometry shell, as in the previous spin-dimer marker; this is a distinct physical resource to justify. No claim that the same physical hole can both carry clock information and harmlessly preserve the shape is made.

## 5. Autonomous readiness with actual fermion orbital reservoir, not an annealed count alone

For M candidate directions, use four central orbitals, M ligand orbitals l_i and M reservoir orbitals r_i. All are actual spinless fermionic modes. Let ready i mean the corresponding reservoir orbital is empty; an inactive ligand is constrained empty. The physical Hamiltonian contains

    ΔΣ hub occupations + cΣ_i(1−n_ri)
    + tΣ_i(1−n_ri)(l_i† v_i·hub + h.c.)
    + γΣ_i(l_i†r_i + r_i†l_i).

The hub-ligand term is a supplied local density-assisted hopping conditioned by the availability reservoir; this is more than an unconditional single-particle Hamiltonian. The reservoir hopping is ordinary number-conserving fermionic pair hopping and coherently creates/removes candidate contacts. Total particle number is exactly M (or M−1 in the real-hole comparator); inactive ligand emptiness is invariant because occupied reservoir prevents hub hopping. When γ=0 or weak, the static readiness sectors are precisely the bonding problems above. Full physical CAR occupation states and signs are retained in every sector; the reservoir does not act as a classical external activation schedule.

For a finite physical catalogue consisting of a tetrahedron plus up to two axial directions, the exact fixed-particle Fock model was diagonalized for both M=5,6 and with/without a real hole. M=6 uses sixteen physical modes and dimensions 2972 (six electrons) and 2364 (five electrons) on the constrained invariant subspace. At γ=0 the exact Fock energy agrees with the independent optimal subset of one-particle spectra. At weak creation γ=.01 with M=6, the no-hole ground has four-ready probability .96220190 and exact tetrahedral subset probability .96147451. At γ=.05 that tetrahedral subset probability falls to .32254576: strong coherent readiness fluctuations overcome the static geometry preference.

With one real missing electron, the γ=0 optimal count is instead five in this catalogue. At γ=.01 the five-ready probability .97944447 and tetrahedral-subset probability .000176878, confirming the vacancy obstruction under the actual dynamical fermion reservoir, not just static shapes. Every state obeys the exact central four-orbital occupation cap, but the number of ligand readiness bits can exceed four; these are different physical quantities.

## 6. Finite temperature: true local orbital capacity versus energetic candidate preference

The orbital shell has exact finite capacity at all temperatures by CAR, and rank(V)≤4 bounds the number of independent bonding channels. This DOES NOT hard-exclude more than four candidate ligands sharing the channels.

For the noninteracting orbital binding problem at chemical potential μ=Δ/2, subtract the grand potential of uncoupled central and ligand modes. Each singular-value pair contributes a binding increment

    f_β(x)=(2/β) log[cosh(β sqrt(Δ²/4+t²x)/2)/cosh(β Δ/4)].

This function is increasing and strictly concave because tanh(y)/y decreases on positive y. The tetrahedral four-direction minimizer therefore remains exact for all positive inverse temperatures β and every p. Under the same available-count model, the sufficient count-selection interval becomes f_β'(1)<c<f_β(1), with f_β'(1)=t² tanh(β sqrt(Δ²+4t²)/4)/sqrt(Δ²+4t²). This is a grand-potential comparison at fixed μ, not the canonical fixed-total-particle reservoir thermal partition. At high temperature the bonding gain weakens and fewer contacts can win; thermal cost windows are explicitly computed.

For a finite physical fourteen-direction catalogue of eight cube corners plus six axes, enumerate all 16,384 readiness subsets, with activation cost and the exact grand binding increment. There are exactly two static minimum-energy tetrahedral subsets at zero temperature. At βJ=50 (in the t=1 energy units), four-ready probability .927515 and exact tetrahedral subset probability .543429; at β=100 these become .99959684 and .95499833; at β=200 the tetrahedral probability .99953783. Distinct subsets and candidate entropy are included, rather than assuming the tetrahedron already present.

If infinitely many distinct labeled ligands are made available at fixed positive temperature, their combinatorial entropy still competes with any finite activation cost, as in the preceding shell work. No uniform annealed bound on count follows merely from four occupied orbitals or a finite energetic preference. A finite physical local catalogue or hard orthogonality/resource constraint remains necessary. The physical orbital shell itself nevertheless has a genuine Pauli cap, unlike a purely relabeled sign-representation comparator.

Primary context: actual orbital hybridization and coordination-polyhedral symmetries https://pmc.ncbi.nlm.nih.gov/articles/PMC7397313/ and the physical distinction of vacancy-induced structural distortion (Jahn–Teller phenomenon) https://pmc.ncbi.nlm.nih.gov/articles/PMC2791485/. This is a new finite spinless bonding comparator, not a claim that ordinary chemistry is a theory of gravity or that this material Hamiltonian uniquely generates spacetime dimension. All standalone geometry.py assertions passed (NumPy/SciPy).
