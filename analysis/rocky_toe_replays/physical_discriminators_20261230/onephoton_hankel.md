# Singer phase combs as sharp, robust memory-dimension falsifiers

## 1. An operational bottleneck, independent of the exchange Hamiltonian

At the initial event, choose one of two independently randomized write
preparations, producing hidden memory states rho_0 or rho_1. Destroy/
replace the outgoing optical system. Subsequent m identical fresh
spacer preparations are absorbed/discarded without observation.
Finally apply one fixed readout and record a binary outcome probability.
If **all retained memory** fits in a D-dimensional quantum system M,
with one time-homogeneous CPTP transfer T on M per spacer, and no
additional hidden persistent degrees of freedom, then

    h_m = p(outcome | write 0,m) - p(outcome | write 1,m)
        = Tr[O T^m(delta)], delta=rho_0-rho_1, Tr(delta)=0.

The fixed readout on a fresh system induces an effect O on M. The
write and read operations may each be arbitrary channels but are fixed
independently of m, with no classical feedforward or additional clock
record supplied to the reader. The intervening actions and spacers
must also be fixed; an arbitrary programmed externally timed controller
can generate long histories with very small physical memories.
A channel with no surviving memory predicts h_m=0.

The real linear space of traceless Hermitian D x D matrices has
dimension D^2-1 and is preserved by any CPTP map. Therefore the
n x n Hankel matrix
    H_ij = h_(i+j), 0<=i,j<n,
is a product of an n x (D^2-1) observability matrix and a
(D^2-1) x n reachable-state matrix, so rank(H)<=D^2-1.
In a homogeneous classical C-state memory the same proof on
zero-sum probability vectors gives rank<=C-1. If there are C classical
labels together with a D-dimensional quantum state per label the
bound becomes C D^2-1. An unconstrained external controller or
unbounded environment is not covered. For a qutrit-only memory,
the ninth singular value of H must vanish irrespective of the
underlying CPTP collision rule.

This is the established Hankel/system-identification idea of
[Wolf and Perez-Garcia, Assessing Quantum Dimensionality from
Observable Dynamics](https://doi.org/10.1103/PhysRevLett.102.190504).
The present increment is a geometric construction of explicit
well-conditioned target spectra with both the lower *and* upper
memory bounds attained, and a robust operational test.

## 2. A finite geometry produces a flat, nearly maximal rank spectrum

For a prime power q take d=q+1 and N=q^2+q+1=d(d-1)+1. The Singer
difference set D in Z_N has d residues and each nonzero residue appears
once among ordered differences a-b. This follows from the usual
trace-zero projective line in F_(q^3) modulo F_q^*: distinct line
translates intersect in exactly one projective point.
[Singer's original 1938 theorem](https://doi.org/10.1090/S0002-9947-1938-1501951-4).

Use a d-level memory with U=diag(exp(2pi i a/N)) for a in D,
write rho_0=|+><+| and rho_1=I/d, where |+> is uniform in the d
levels. Spacer transfer is the supplied U rotation, read O=|+><+|.
The readout probabilities are p_0(m)=|sum_a exp(2pi i a m/N)|^2/d^2
and p_1(m)=1/d. By the complete difference-cover identity,

    h_m = (N-1)/d^2    when m=0 mod N,
         -1/d^2         otherwise.

Equivalently, the N x N Hankel matrix is exactly (N P-J)/d^2,
where P_ij=1 if i+j=0 mod N and J is all ones. P is an involutive
permutation fixing the uniform vector. On its orthogonal complement
H=(N/d^2)P. Thus

    singular spectrum: N/d^2 repeated N-1 times, zero once;
    rank = d(d-1);
    minimum homogeneous quantum memory dimension = d.

The lower bound ceil(sqrt(rank+1))=d matches the explicit d-level
realization. This is not claiming that the target state is entangled:
it is a certified dynamic dimension based on time-homogeneous
interventions. The numerical gap is exceptionally well conditioned,
rather than a tiny-determinant rank test.

The exact minimum homogeneous classical memory is N, i.e. d^2-d+1
states. A classical cycle with N states attains it: write 0 initializes
phase zero, write 1 initializes uniformly, move one step per spacer,
read probability one at state zero and (d-1)/d^2 elsewhere. Its p_1
averages to 1/d and p_0 matches exactly. This is a dimension resource
comparison; it is NOT a witness against unbounded classical memory.
The geometry makes the lower and upper bounds both sharp.

## 3. A concrete qutrit falsifier and uncertainty accounting

At q=3 the 4-level difference set {0,1,3,9} modulo 13 realizes the
lag sequence .75 at m divisible by 13 and -.0625 otherwise.
The 13 x 13 matrix has exactly 12 singular values 13/16=.8125.
For a qutrit-only model, rank<=8, so this excludes the model.

If all estimates of h_m for m=0,...,2n-2 obey a simultaneous error
bound epsilon, each matrix entry is uncertain by at most epsilon.
Its operator and Frobenius norm uncertainty is at most n epsilon.
The robust condition sigma_9(H_est)>n epsilon suffices to exclude a
qutrit memory. More strongly, the root-sum-square of all singular values
from index 9 onward must be <= n epsilon for compatibility with rank<=8
(Eckart-Young theorem). The exact four-level ideal target is separated
from every rank<=8 candidate by Frobenius norm >=2*(13/16)=1.625,
so no such candidate can be within entrywise 1/8 of the exact target.
The usual singular-value-only margin is 1/16. For empirical data apply
the tail test to the actual estimated matrix, not an imposed perfect
periodic matrix. More generally the separation from any model with
at most d-1 quantum levels is >=sqrt(d)/d^2 entrywise in this ideal
target, since d(d-1)-[(d-1)^2-1]=d.

Sample example: for the 4-level ideal experiment, measure both write
preparations independently at all 25 lags (not just a period followed
by assumed repetitions). Using IID Bernoulli outcome samples and a
union Hoeffding bound, 20,468 samples for each of the 50 settings give
simultaneous lag error <=.03 at confidence at least .99. This is a
conservative model-independent ideal shot count (total 1,023,400).
It is not a photon-loss, correlation, state-preparation or calibration
budget. The significant feature is that the rank certificate itself
does not rely on a growingly small spectral singular value.

## 4. Execution and limits

onephoton_hankel.py actually constructs irreducible cubics, primitive
generators and trace-zero coset sets for q=2,3,5,7,11; exact integer
ordered difference counts cover all nonzero residues once. Numerical
state rotation, Hankel spectrum and classical N-cycle comparator
agree in each case, including d=2 direct, d=4 alternative explicit
control, through N=133, with maximum numerical residual 3.66e-14.
The code prints JSON. The algebraic spectrum is independently exact.

The project has prior temporal/Hankel work on depth statistics, but
targeted repo search found no Singer/Hankel intersection. The present
application responds directly to the one-photon question: one
fully counted qutrit-only homogeneous carrier cannot generate
this definite transfer history. It must possess additional memory or
violate the model's assumptions. Independent QED channels have no
such history after a causal break if all common channels are absent;
ordinary optics plus a quantum memory can generate the entire
demonstrator. Readout carries information only forward. No actual
QED violation, spacelike transfer or cosmological experiment is
claimed. This is a quantitative design criterion for candidate
underlying exchange laws, not evidence of a uniquely universal photon.
