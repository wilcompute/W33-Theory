# Four matching flux moments and identical elementary Wilson loops can miss topology

On the same native W33 80-site Wilson kernel on the 4×4 transverse torus, start at one unit of background xy flux. For x,y∈Z4 define the two added flux profiles
`a [A cos(π (x+3y)/2+φ)+B cos(π (2x+y)/2+ψ) ± C (-1)^x]`.
Use a=.06, A=B=.6, C=.75, φ=π/12, ψ=π/18; Wilson parameters r=4,m=1.5. The standalone replay builds the local connection from the zero-mean curl inverse and keeps canonical transverse flat holonomies fixed. The largest principal charged plaquette angle is about 3.047553 < π.

## Exact part independent of Wilson diagonalization

The Fourier supports are ±k1, ±k2 and k3, where k1=(1,3), k2=(2,1), k3=(2,0). The first two are a basis of Z4², and k3=2k1+2k2. Every noncancelling term of a translation-averaged oriented signed moment must sum to zero in the Fourier group. If its k3 multiplicity is odd, k1 and k2 each require net count 2 modulo 4, thus at least two of each plus k3: total order at least five. Hence through order four every such moment is exactly identical for the two profiles, at any choice of (not necessarily distinct) offsets. These are *moments*, not equality of every multi-value marginal for real fluxes. The proof does not rely on numerical tolerances. The profiles are not translated copies because k1 and k2 span and both of their coefficients are held fixed. A square sum of the sign-flipped k3 terms is zero, so even the complete elementary 2×2 Wilson loops agree pointwise at all charges and amplitudes. The ordinary one-site fifth-moment difference in flux deviations is `15 a^5 A²B²C cos(2φ)cos(2ψ)` (positive here, approximately 9.22636e−7); this is a discriminator for this pair, not a sufficiency theorem for general topology.

## Numerical-spectral part with between-grid analytic bounds

The two profiles give windings by q=(1,−4,2,−3,6) of (1,−4,2,−3,5) and (1,−4,2,−3,6), respectively. In the stated sign convention the associated family Chern numbers are +36 and 0. The endpoint gap bounds exceed .003998 and .003780 approximately (see exact replay output for computed bounds). These are gapped endpoints, not a claim based on resolving a crossing by plotting. The all-angle winding proof uses a 192-dimensional chiral Schur block, singular-value Lipschitz margins, and bounds on phase changes between samples. Matrix singular values are computed in floating point, not directed-rounded. No general 4D or non-Abelian measure is proved.

As a separate exact enumeration, balanced binary 4×4 masks have 822 translation classes. All oriented four-point statistics distinguish those classes. The full three-point statistics leave 15 doublets; adding the full 2×2 block-sum histogram leaves 13 doublets. The standalone replay also checks the unbalanced classes; no four-matched nontranslated binary example on this torus is needed for the real-flux counterexample. Gauge-fixed link holonomies must be specified when moving a flux profile: translating plaquettes alone at fixed flat transverse Wilson data need not translate the physical connection.

Replay the exact Fourier argument with `python wilson_fourth_combinatorics.py` (standard library), and the winding numerics with `OPENBLAS_NUM_THREADS=2 python wilson_fourth_order.py` (NumPy/SciPy).
