# Replace the marginal family-loss proxy by a minimal exact quantum code

Incoming Pass13178 uses a marginal eigenvalue cap of 1/2 as a
variational proxy for retaining a family record. A cap is not
Knill-Laflamme recovery. On a single direct-sum family register,
the two orthogonal states (|00>±|11>)/sqrt2 have identical family
marginal eigenvalues (0,1/2,1/2). Erasing family zero makes the
remaining density matrices identical, including the loss flag;
the phase is lost. More generally a single-excitation encoding
with arbitrary internal family dimensions cannot correct erasure
of every family for logical dimension >1: when the erased family
was occupied the other families are vacuum. Its rank-one
occupation/internal error compressions would have to be scalar
on the code by Knill-Laflamme, hence zero for code dimension >1.
All occupied family weights would vanish. A flagged survival
filter can be reversible conditionally (V†P_j V scalar), but a
half-loss flag gives unconditional entanglement fidelity at most
1/2+(1/2)/4=5/8 for a logical qubit, not 1.

## Exact two-particle repair

Take three family sites, each a vacuum symbol 0 and two occupied
internal symbols 1,2, with at most one particle per site. Use the
nonzero logical labels of the known three-qutrit erasure code:

    |j_L> = sum_a |a,a+j,a+2j>/sqrt3, j=1,2, a in F3.

These six words are precisely the permutations of (0,1,2), split
into two cyclic orientation classes. Every codeword has exactly
two particles. In each family the compressed matrix units are
delta_ab I/3; all 27 Knill-Laflamme conditions pass. If site i
is lost, the two surviving symbols x,y at sites k,l give
j=(y-x)/(l-k) and erased syndrome z=x+(i-k)j in F3. This is
an explicit permutation decoder on the two survivors, with
unit entanglement fidelity for all three erasures. Decode/reset
may use an occupation reservoir; no number-conserving hardware
recovery circuit is asserted.

This is optimal in the stated local alphabet and fixed occupation.
One-particle no-go above; two particles achieve a qubit. Suppose
a 3-dimensional code corrects any of three qutrit erasures.
For maximally entangled reference R with ABC, I(R:A)=I(R:B)=0;
subadditivity implies S(R)<=S(C), and analogously every site.
At logical dimension 3 all site marginals are maximally mixed.
Condition on either of the two occupied symbols of one erased
site: the remaining two sites have one particle, a four-dimensional
space. KL demands 2*3=6 mutually orthogonal residual vectors
there, contradiction. Thus logical dimension at most 2. The same
entropy inequality excludes dimension greater than 3.

## Protected orientation and minimum interaction order

Even family permutations act trivially and odd permutations
exchange the two logical orientation states; all six verified.
The orientation is globally quantum recoverable, unlike the prior
SU(d)-multiplicity chirality comparator in
analysis/rocky_toe_replays/invariant_events_signed_geometry_20261231/secret.py,
whose erasure channel retains only one Bloch axis.

A simple positive parent uses the label-count penalty
sum_r (N_r-1)^2 and cyclic exchange C of the three sites:
H=sum_r (N_r-1)^2+(2I-C-C†)/3. The 27-state spectrum is
0^2,1^4,2^6,3^12,6^3. The two codewords span the entire
ground space. Furthermore any at-most-two-site Hamiltonian
containing these exact cats in its ground space must also have
all six computational-basis permutations in its ground space,
even without frustration freeness: the three words of each cat
differ in every site, so the cat energy equals the average of
their individual energies, each at least the ground energy.
An exact two-body isolated doublet is impossible. Third-order
ring exchange or a virtual construction is required.

This is an operational family-loss model in a supplied
three-site architecture, not a proof that the physical E6
family tensor is this code. The local basis, parent and exact
family erasure assumption are inputs. Background: Cleve,
Gottesman and Lo, *How to share a quantum secret*,
https://arxiv.org/abs/quant-ph/9901025; Knill and Laflamme,
https://arxiv.org/abs/quant-ph/9604034.
