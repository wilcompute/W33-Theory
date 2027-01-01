# From the clock to a trial interaction on the three orbits

Run python -B verify.py in this directory in the W33 Python environment. Each script writes its own JSON. Inputs are the E6 coordinates and two heights of Pass 13193, the signed orbit certificate in exchange_parent_20270101, and the corrected metric in reciprocal_canonical_20270101. The four commits from d6f4053af through 1de79bf98 include the Life 0.188 source, magnetic probe and eigensolver corrections, and PDF. This review focused on the new canonical gravity, history and matter constructions. Pass 13193's three-form correction stands.

**Status.** Exact finite selection for a proposed cost and conditional mass ranks for a new effective interaction. Neither the cost nor the nonlocal interaction follows yet from the microscopic theory. The original local cup product still fails to split the pair. This calculation does not solve D-flatness, stabilize a vacuum, or identify the observed fermion spectrum.

## Which fifth turn?

phase.py enumerates all 15,624 nonzero coroot residues, checking integrality of the root and 27 pairings in the numerical input. Use d for fixed adjoint dimension, r for fixed roots orthogonal to both specified heights and n for the number of the two heights fixed individually. These are counts of invariant modes. Consider the exchange penalty

    E = d + (d - r) + (2 - n).

The first penalty suppresses stationary adjoint modes. The second counts fixed adjoint modes outside the common height-preserving root set (including a constant Cartan offset). The third counts moving heights. Equivalently use five-step group averages to evaluate the three traces. The signs are an ansatz motivated by inspecting charge patterns. This is a retrospective test, without a force-group cut in the energy.

The exact upper envelope of r+n is

| d |16|18|20|26|28|30|36|46|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| max |9|12|12|20|22|13|20|26|

Thus minimizing d - t(r+n) gives exactly the same 80 states for every 0 < t < 2/3. At 2/3 the bare class can tie. At equal penalties E has minimum 25 and gap one. All 80 satisfy the parallel twelve-force test, have r=8 and n=1, and belong to the dressed A4 classes of the previous replay. They are one orbit under the residual SU5 Weyl reflections, swapping the two heights and relabeling the generator by squaring. The last two operations need not be gauge redundancies in a physical model. This is a selection of a class, without a preferred generator.

## A testable change to the cubic

Call the height charges i,j and the colour and weak charges of the unique five a,b mod five. The five consists of weights pairing to -2/3 with both heights. Across all 1000 successful force placements 3a+2b=3(i+j) mod five. At all 80 minima, after relabeling, (i,j,a,b)=(0,x,x,0) with x nonzero. The ten has charges (2x,-2x,x) for (Q,u^c,e^c). The two antifives paired by each height have charges minus the sum of that height and the five charge, by the local cubic. A full regular covering orbit supplies every character once. A bare quotient therefore cannot discard just the colour partner.

Let X_l be three orbit fields, D the symmetric E6 cubic, W the gauge Wilson operator and P the average of its five powers. Use unit local cubic coefficients in orbit coordinates. In addition to sum D(X_l,X_l,X_l)/6, try

    c/2 sum over l,k D(P X_l, (1-W) X_k, (1-W) X_k).

This treats the Wilson operator as a fixed spurion, with a sum over orbit labels in the neutral leg. It is a new coupling between distinct orbits. It requires an actual nonlocal mechanism on the quotient. The averaging acts on gauge indices before cancellation by deck phases. Using the combined action on already invariant states would give zero. Ordinary heterotic cohomology alone supplies no such term. The equal pairing and normalization in orbit coordinates are further choices.

Correction from [the mediator replay](../exchange_mediators_20270101/README.md). The older inverse on the second charged leg gave an extra factor of minus cosine after symmetrization. The expression above now agrees with winding.py. The charged pair has opposite residues, so the multiplier is w(q)=2-2 cos(2 pi q/5). All three possible height slots are included. Set A=c w(x), B=c w(2x), and use basis vectors e,f,g for the neutral-height, charged-height and remaining orbits. Heights have unit magnitude in this example. With u=(1,1,1) the colour and weak 3 by 6 blocks are

    M_T = [ee^T + A I | ff^T]
    M_H = [ee^T       | (f+A u) f^T].

The second weak term comes from the charged height entering a difference leg. For positive c the ranks are 3 and 2. One light up doublet has vector L=(0,-A,1+A). There are four light negative-hypercharge doublets. The neutral height cannot lift a weak pair through the new term because both weak charges in that vertex vanish.

**The failed version teaches something useful.** Replacing each difference with 1-P gives A=B=c. Across all 1000 force placements the fully polarized version splits precisely the same 80 for c=.01,.5,1,2. At -1 it fails. With the binary filter the up Yukawa contracted with L has a zero row even for a general shared charged-family kernel T with a light left null vector. Indeed L contracted with the charged-height block is the same as row f of diag(L)+c sum L_l T_l. phase.py checks this on random diagonal-family controls. A uniform generator average makes the two nonzero weights equal again.

For the one-winding difference the up matrix instead gives

    Y_u = diag(B, B-A, 1+A+B)
    det Y_u = B(B-A)(1+A+B).

As w(x)+w(2x)=5 and the two weights differ, this has full rank for every positive c. The orientation of a step is immaterial here, its generator class matters. A physical map from the signed clock to this Wilson generator remains unproved.

## Attempts to falsify the result

* winding.py explicitly projects onto the light colour kernel and checks ranks. In the SU5 antifive convention the down coupling is the antisymmetric ten times two antifives. Taking the negative doublet g in the first antifive gives a full-rank down matrix. This direction is chosen. The map from all four light negative doublets to down Yukawas has rank **two**, so one cannot identify a unique down Higgs and three inert lepton directions by rotating that space. A parity or a different interaction is needed. Proton decay and lepton violation have not been bounded.
* Identity metrics give aligned quarks. metric_mix.py applies the new parallel normalized idempotent Gram as a common proxy in all sectors, including the induced metric on the colour kernel. At c=1 the smallest up singular value divided by the largest ranges from .029 to .075 across 16 controls. The mixing invariant changes sign across the controls. These are inadequate hierarchies and unstable mixings. Sector-specific harmonic representatives, cubic normalizations and Kähler data remain essential.
* The threshold check in phase.py is only a scan of the old one-loop miss at fixed reference scales. No spectrum-dependent threshold calculation for the new vertex has been performed.
* The two singlet heights have zero cubic contraction in the existing root certificate, so multiplying legs by their phases leaves this flatness check intact. Both carry positive charge under the previous obstruction. The separate D-term problem remains.

Related mechanisms and boundaries include [Witten's discrete symmetry construction](https://arxiv.org/abs/hep-ph/0201018), [heterotic line bundle models](https://arxiv.org/abs/1202.1757) and [monad Yukawa couplings](https://arxiv.org/abs/0904.2186). None is being cited as a derivation of this operator.

See [other.md](other.md) for the clock, gravitational tests, and three independent experiments.
