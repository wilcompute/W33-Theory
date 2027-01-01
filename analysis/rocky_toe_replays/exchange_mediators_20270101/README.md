# Exchange filters, the missing up coupling and the charged height

Run python -B verify.py with NumPy, SciPy and SymPy. Nine scripts write reproducible JSON. No previous papers or frozen tensors are overwritten. This packet distinguishes the original two-term bundle, the newer three-term SU(3) bundle of Life 0.189 and 0.191, and the independent SU(4) construction of Pass 13194. The latter has a rank-one coupling and two light pairs in its special example. None of the SU(3) mass matrices below is its spectrum. See [response.md](response.md) for the exchange geometry and clock experiments.

## New result on the actual Life 0.191 tensor

[branch.py](branch.py) imports the rational data of [the parallel cubic](../equal_cost_links_20270101/matter/matter.md). Exactly 40 of the 80 previous charge minima allow both conjugate heights with the new character multiplicities (audit.py). Use the neutral S and the other height N of Wilson charge x=1 or 2. The central weak charge is zero and central colour charge is x. Denote the corresponding cohomology character by n=-x mod five. This analysis is of the central blocks with independent nonzero singlet VEVs, at cubic order, using the stated matrices.

**Obstruction.** If the central colour block has full row rank four, every light central weak direction has vanishing ordinary up Yukawa. In particular the parallel e1, r4 example with ranks 4 and 3 has a light direction that cannot give the top mass through this cubic. This refers to the up block, not to every interaction of the surviving state.

Here is the finite proof. Write Y(v,a,b) for the contraction of a character-a vector v with the character-b row and character-(−a−b) column of the rational tensor. Split the neutral unit into four primitive directions over the real quadratic splitting field. Call the isolated one h0. The other three consist of a rational h1 and two conjugate directions from the quadratic factor. The parallel neutral algebra diagonalizes the neutral cubic by congruence. For each n the three regular matrices Y(h_i,0,n) have rank one and sum to rank three. Their row lines and column lines are each independent. Y(h0,0,n) vanishes.

Let L be a left null vector of the weak block [Y(S,0,0),Y(N,n,0)]. If L has a nonzero component on regular direction i, S must have zero component there by diagonalization. Independence of the paired row lines forces N into K_i = ker Y(h_i,0,n)^T. For each such i the script constructs v in ker Y(unit−h_i,0,n)^T with

    v^T Y(h_i,0,n) nonzero
    v^T Y(k,n,n) = 0 for every basis vector k of K_i.

These exact witnesses are in branch.json. The second quadratic root follows by field conjugation. Independence again makes v annihilate Y(S,0,n) on the left. It therefore kills both blocks of the colour matrix, contradicting full row rank. Only h0 can survive. Its insertion into either charged up pair is exactly zero. This argument covers simultaneous zeros of several neutral components.

## A deformation that selects the charged line conditionally

Fix the parallel neutral pencil normalization (unit is its first coordinate vector). Let ell be the isolated coordinate with ell(h0)=1 and zero on the regular subspace. Change only triples with one neutral and two opposite nonzero characters by sending their neutral input v to

    v + epsilon ell(v) d.

Leave purely neutral and purely charged triples alone. The rule is symmetric by singling out the unique neutral leg. It is a proposed new interaction, not a computed higher product of the monad. A gauge filter alone multiplying an existing zero cannot do this. The independent family map is essential.

On the rank-three neutral stratum tested here (S=e1 of the parallel calculation or S=unit−h0), ell(S)=0. Thus the colour blocks stay unchanged. The surviving up matrix has rank one for d=h1 and rank three for d=unit−h0, for nonzero epsilon. Rechecking the other placement of the neutral leg is essential. The N part of the weak matrix gains epsilon ell^T d^T Y(N,n,0). For the full-rank choice the light state survives **if and only if**

    N belongs to ker Y(unit−h0,0,n)^T = span(r_n).

The code checks the exact equality of these one-dimensional kernels to the stored r4 and r3. Generic N can lift the weak direction as well. Both displayed S choices and both radical choices give the desired 4 and 3 mass ranks. Thus the particular charged direction in the parallel calculation can be characterized by preserving the light pair under this coupling. This is a compatibility condition, not a vacuum minimization. The new up matrices are rectangular before vectorlike decoupling. Their ranks are not three measured masses. The extra satellites, conjugates and perturbative origin of the family map remain open. Matched conjugate heights can cancel ordinary gauge D terms. The vertex uses the same gauge-weight triples, so two singlet insertions still vanish, without addressing general moduli or higher F constraints.

## A correction and an explicit tree-level realization

The previous report's displayed inverse on the second charged leg was wrong for the weight used in its numerical calculation. For z and its inverse, using 1-W on BOTH legs gives (1-z)(1-z inverse)=2-2 cos(theta). Putting 1-W inverse on the second leg instead gives the symmetrized real part of (1-z)^2, equal to minus cosine times the desired weight. audit.py recomputes both over the 1000 successful force placements. At c=.01,.5,1,2 both split the same 80 and give full up rank. At c=2.3416407865 the original inverse convention loses colour rank for x=1. The earlier all-positive claim applies only to the corrected formula.

links.py builds a local messenger chain winding four times around a supplied five-site loop. For each input X take Y0=X and superpotential terms M barY_j (Y_j−rho U_j Y_(j−1)) for j=1 through 20. Every five steps returns to the base vertex. The triangular massive equations give Y_(5k)/rho^(5k)=W^k X. The average of the five returns is P X. The difference between the zeroth and rescaled first return is (1-W)X. Local cubic interactions of these returned fields can implement the two-term filter or a family insertion in the neutral leg, with the appropriate tensor and endpoint weights supplied. Solving the multiplier equations leaves no other tree-level superpotential term from those constraints. The scripts test random unitary changes of frame, all charge triples and the heavy block. These are algebraic tests in a five-character representation. This does not establish that the compactification contains the messengers.

There is a price. At rho=1 the kinetic norm factor from canonical copies is 21, suppressing a normalized cubic by 21^(-3/2). At rho=.5 keeping the average exactly needs a largest endpoint rescaling of 2^20. This rules out treating a long chain as free. These normalization factors were not included in the dimensionless flavor ratios below.

## Original two-term control

sectors.py extends [the actual Galerkin code](../full_reciprocal_20270101/matter/metric.py) across all five deck characters. We choose independent degree-two representatives by pivoted QR, align their evaluations on transported orbit representatives and absorb cube roots of the residue weights. All 125 character triples reproduce the unit diagonal algebra or the forbidden zero with maximum residual below 2e-15 in this replay. Each sector removes 96 trial exacts of rank 81. Two quadrature sizes, independent train and held samples, induced metric and two measures give 40 Gram matrices. The calculation is variational, without a Ricci-flat or HYM solution. The phase of a cube root and choice of orbit origin affect any new cross-orbit vertex. This convention is an input.

flavor.py uses charge-specific metrics for Q,u,d and samples all six orbit assignments and four nonzero charges. For the original corrected vertex at c=1 the fine held controls yield minimum-to-maximum up ratios .0185 to .0774. No realistic light-quark hierarchy emerged. The proxy uses the leading kinetic terms and equal holomorphic heights.

An independent low-energy R filter uses matter charge one, Higgs charge zero, superpotential charge two mod four. Assign the three central fives charge zero, all first antifive colour partners charge two, first antifive weak partners (2,2,0), second antifives charge one, and singlet heights zero. The neutral height occupies h=(1,1,0), charged height the second orbit. The second antifive mass is projected out. The first colour matrix diag(h)+2 A I is full rank. Weak masses occupy the first two columns only. This leaves one down Higgs direction and three lepton directions. The charge examples in audit.py suppress standard dimension-four and dimension-five superpotential operators. The split first antifive cannot carry a uniform SU5 charge. This is an effective filter, with no demonstrated anomaly cancellation or microscopic proton stability. The old bundle still fails D-flatness.

The simplest filter makes up and down proportional even with the five metrics. A separate all-neutral interaction c/2 sum D(P X_l,P X_k,P X_k) before R projection changes the first two weak columns to those of diag(h)+c(2I+1 h^T+h 1^T), where 1 is the all-ones vector. Its left null direction (c,c,−1−6c) allows mixing. The resulting J changes sign across the controls. The mechanism does not determine a CP sign. See flavor.json for all trials, labeled 0 baseline, 1 R filter, 2 additional neutral interaction.

Background on [discrete R symmetry](https://arxiv.org/abs/1009.0905) and [physical normalization of heterotic Yukawas](https://arxiv.org/abs/2612.46465). The discrete symmetry and messenger content are additional hypotheses.
