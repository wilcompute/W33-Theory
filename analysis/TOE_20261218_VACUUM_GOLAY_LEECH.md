# Two different rank-24 lattices and the code between them

## Scope and input

Start with the 240 simultaneous local minima in TOE_20261218_ICOSA_AND_SECTORS.md. They are ground states for small heavy-loop coupling, and already excluded as ground states at coupling four. Each row of X is one representative from an opposite pair, in the 720 triangle-sign coordinates of icosa.json. All reported coordinates are zero-based. The scripts below have prefix toe_20261218_.

**Main result.** The integer span of the normalized states is not Leech. Its shortest dual vectors yield a binary code. A finite set of choices gives extended Golay completions, hence actual Leech lattices, with explicit integral numerators. This bridge changes the lattice. Direct identification, a unique physical choice and physical unification do not follow.

## 1. Arithmetic fingerprint

Use Gram XXᵀ/120, the primitive integral normalization. arithmetic.py uses Hermite normal form for the generated lattice L, Smith form for the discriminant and exact LDL enumeration with integer square-root bounds for both minima. Floating point only suggests unimodular basis changes, which are checked. The Gram determinant is 75,582,720 = 2⁸ 3¹⁰ 5. The Smith list is 1 fourteen times, 3 twice, 6 seven times and 30 once.

A rational uniform change of Gram scale contributes a 24th power and changing finite index contributes a square. Neither cancels the odd valuation at five. Even allowing arbitrary real rescaling does not evade this argument for commensurability with an integral lattice, since a shared nonzero vector would force the squared scale rational.

| quantity | value |
|---|---:|
| rank | 24 |
| minimum squared length | 6 |
| shortest vectors | 1680 |
| shortest dual squared length | 6/5 |
| shortest dual vectors | 80 |
| full isometry group order | 103680 |

The original 240 are intrinsically distinguished among the 1680. They alone have no absolute inner products of three with any shortest vector. Any isometry must preserve them. Conversely any isometry of this spanning generating set preserves L. The Windows lattice_sym.py computes the graph automorphism group at inner product two and verifies its generators preserve the **whole** signed Gram. The graph of 120 lines at absolute product two has order 155520, whereas the signed symmetry modulo inversion has order 51840. Not all line symmetries lift.

## 2. Forty coordinates and a second construction of the vacuum lattice

Choose one from each opposite pair of shortest dual vectors. Let Z contain their pairings with the original 120 representatives. Its entries are 0 or ±1. We verify ZᵀZ=2 XXᵀ/120. Thus L is isometric to the column span over the integers of Z divided by √2. All 1680 shortest vectors become signed words supported on twelve coordinates.

Reducing modulo two gives a doubly even self-orthogonal [40,16,8] code C. Its weight counts from 0 through 20 are 1, 45, 1120, 15570, 32064 at weights 0,8,12,16,20, reflected above 20. The 45 octads yield 270 unordered disjoint pairs with distinct unions. The induced group of order 51840 is transitive on these choices, with stabilizer 192, verified in orbits.py.

There is also an exact section statement. The nonzero Smith factors of Z are sixteen ones and eight twos. Let S be the integer saturation of its column span. Then 2S lies in the column lattice. The reduction of S is precisely C-perp, verified by rank and orthogonality. So L is the section of Construction A of C by the real span of Z. No choice of Golay code enters this statement.

### The other 270

The quotient C-perp/C is an eight-dimensional binary quadratic space with quadratic function weight/2 mod 2. Enumerating totally singular four-spaces yields 270 Type II supercodes of length 40, all of minimum eight. Their scaled real 24-sections are index-16 even overlattices of L, all with minimum four and 480 shortest vectors. Enumeration in the saturated lattice gives 480 vectors of numerator squared norm six and 4320 of norm eight. The singular-space condition discards the former and selects 480 of the latter for each extension.

These 270 objects are **not** the transitive set of 270 coordinate cuts. They split under the vacuum symmetry into orbits of sizes 27, 36, 72 and 135. For the 27, joining complementary four-spaces yields the Schläfli graph with parameters (27,16,10,8). The 36 give exactly the 36 double-sixes via the twelve complementary members of the 27. The 72 give the same supports twice. As a permutation action these 72 are the double-sixes with an extra sheet exchanged by the determinant on the six-dimensional adjacency eigenspace at 4. The code verifies two equivariant identifications with that cover and none with either the action on six-cliques or its determinant twist. Counting alone misses the distinction.

## 3. From one 40-coordinate cut to 128 Golay codes

Puncture C on a disjoint octad pair, retaining 24 coordinates. The image P has dimension 14 and hull P ∩ P-perp of dimension six. Its alternating form has rank eight. Every totally isotropic subspace has dimension at most ten and equality forces it to contain the hull. In particular **no Golay code sits inside P**.

golay_bridge.py enumerates four-dimensional totally singular subspaces of P/hull by reduced binary coset representatives. Of 270 maximal doubly even ten-spaces, 80 have no weight-four vector. For each such B enumerate all singular two-planes of B-perp/B and discard completions containing weight four. Every accepted code has parameters [24,12,8] and intersects P exactly in B, since the intersection is isotropic. Distinctness is checked by canonical row reduction.

| B choices | Golay completions each | distance of the CSS code from B |
|---:|---:|---:|
| 32 | 0 | 4 |
| 16 | 1 | 4 |
| 8 | 2 | 4 |
| 24 | 4 | 2 |

The sum is 128 labeled completions per cut or 34560 marked cut/completion pairs. These are not inequivalent abstract Golay codes. The 192-element cut stabilizer has ten orbits on the 128 of sizes 4, seven times 12, 16 and 24. Only 32 completions per cut retain CSS distance four. The smallest orbit, size four, has distance four and two completions per B. This narrows the choice without selecting a unique code.

### Leech certificate

For a selected generator G of the Golay code the enumerator is 1 + 759 t⁸ + 2576 t¹² + 759 t¹⁶ + t²⁴. Each of the 42504 five-subsets lies in exactly one octad. The numerator lattice is generated by 4D₂₄, the rows of 2G and the all-ones vector minus four times the last unit vector. Divide by √8. We save a 24-row Hermite basis and verify that its Gram is even integral of determinant one.

The even numerator sector has minimum at least 32 by Golay distance and the even-sum condition on D₂₄. The odd numerator sector has squared length at least 24, and evenness after division excludes 24. The minimum four is attained in 1104 two-coordinate ways, 759×128 octad ways, and 4096×24 odd ways with one magnitude-three entry. Total 196560. This is the standard Golay realization of Leech, not a new uniqueness claim. See [Wilson's construction](https://webspace.maths.qmul.ac.uk/r.a.wilson/talks_files/Leech.pdf) and [Golay background](https://arxiv.org/abs/2102.08163).

## 4. Quantum consequence

logical.py chooses a member of the size-four orbit. Using B for both CSS checks encodes four qubits at distance four. The stored X representatives and dual Z representatives pair canonically. The two completions specify two logical binary planes. The inherited permutation stabilizer of B has order 96 with 12 logical actions. Selecting one completion leaves order 48 with six actions.

In the explicit basis of B-perp/B the quadratic form weight/2 mod 2 is x₁x₂+x₃x₄. The transversal physical phase diag(1,i) therefore implements logical CZ₁₂ CZ₃₄, verified on every word of every coset. For any tensor product of integer powers of T to preserve the code, the weighted phase polynomial mod eight must be constant on each B coset. Third finite differences in directions b ∈ B, u,v ∈ B-perp force the odd-exponent mask orthogonal to every componentwise triple product buv. Their binary span has rank 24. Hence every exponent is even. This excludes that diagonal transversal route to a non-Clifford gate, without addressing injection or code switching.

## 5. Parallel physics tests

**Weighted phases.** The desktop ran a compiled heat bath scan at ten couplings. phase_certificate.py checks every stored sign pattern by binary elimination in the server spin convention. The witness (U,H)=(1276,49) beats (1080,162) for λ>196/113, improving the earlier upper crossover bound 256/129. The rigorous interval for the first departure is now [4/143,196/113]. At four the best certified range remains 1160 to 1468. The scan is not an optimum proof.

**Hidden charge.** Pass 12981 independently reproduces the visible-sector obstruction and adds a curve consistency filter. hidden_cubic.py extends the previous 19440 ordered hidden-shift tests to one extra pure-rotation insertion. For each shift pair it sums the hidden mixed charges, then seeks a compensating weight projected onto the hidden E6 Cartan. The four entries in each record test the regular hidden shift on a curve (budget 12), regular hidden shift at a scalar visible point (6), and two scalar hidden shifts at regular visible points (10). Budgets are nine times allowed squared momentum. All 19440 give projected candidates. The curve options cost 6 or 12 and the scalar-visible point option costs 6. The regular-visible point options give either one weight at 4 or three at 10. Three patterns occur 6480 times each. Thus the bare-pair obstruction is removed at the level of hidden Cartan charge by a third insertion. These are necessary tests only. No simultaneous global spectrum, hidden bundle projection, worldsheet amplitude, flat direction or normalized Yukawa has been established here.

**Backreaction.** For a massless real scalar with time-symmetric initial data in units G=1, take spatial metric ψ⁴δ, zero extrinsic curvature and zero scalar momentum. The Einstein Hamiltonian constraint reduces to Δψ=−πψ|∇φ|². For φ=A exp(−r²) set u=rψ. Then u''=−π(φ')²u, with u(0)=0 and asymptotic slope one. backreaction.py solves it by independent shooting and tridiagonal finite differences, checking the ADM mass against the source integral. At A=0.65 the reference mass is 2.68698744 and the 1024-cell error is 0.00001891. The lapse-one initial walk uses q=ψ⁶ and D=ψ², so the coordinate propagation speed varies with the source. This is prescribed Einstein initial data, not emergent Einstein evolution.

A stationary areal radius u²/r occurs at 2ru'−u=0. marginal.py solves this simultaneously with its radial derivative, finding A≈0.690460715 at isotropic radius 1.58353468 with areal radius 7.12356181. This is a numerical candidate for appearance of a marginal surface in this family. No dynamical horizon or collapse threshold is inferred.

## Reproduction and limits

Use a disposable checkout with Python, NumPy, SymPy, SciPy, igraph and Numba. Keep assertions enabled. In analysis run the toe_20261218_ scripts in this order.

1. arithmetic.py and lattice_sym.py take the archived icosa.json.
2. golay_bridge.py, orbits.py, forty.py and logical.py build the two code paths. logical.json includes a maximum residual symmetry completion and the actual Leech basis. The earlier golay_bridge.json contains a second selection rule, first distance-four example in enumeration order.
3. phase_map.py and phase_certificate.py use the same square ordering as energy.py. The former is stochastic. Use the committed map for verification.
4. hidden_cubic.py, backreaction.py and marginal.py run independently of the code construction. Prior imports may regenerate adjacent JSON files.

Basis reduction and signs can change coordinate labels. Invariant counts and tests are the intended replication targets. The earlier toe_20261211_witt_golay_cubic.py constructs Golay data separately. Here the binary generator is derived from the vacuum dual, with the known Golay construction used only after the extension test. No priority claim is made.
