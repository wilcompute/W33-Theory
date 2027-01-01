# From exchange labels to a wave cone, spectral volume and curvature

Run python -B verify.py with NumPy, SciPy and SymPy. Thirteen tests write JSON. See [spectral.md](spectral.md) for the curved test and [matter.md](matter.md) for the Life 0.191 three-term bundle. Reviewed the parallel changes through 61fda34cd including Life 0.193 and Pass 13196. See [shapes.md](shapes.md) for the rank-nine cone construction and its relation to the parallel spin-two work.

## What we assume

An ordered sequence of reversible exchanges, an odd prime central phase, a pair of operations with the Weyl commutation relation, one distinguished zero-character channel per commuting class, coherent addition of amplitudes with the same label counts and the reflection update below. No graph of positions, length, preferred axes, embedding, metric or speed is needed as input. The address rule identifies words with the same histogram. This is a strong dynamical choice. Remembering the full word gives exponential branching. Keeping just the finite Weyl product gives bounded memory. Neither produces the following extended space. Count time still assumes successive updates. This construction cannot infer succession from a static algebra.

The earlier [null walk](../null_exchange_fields_20261231/nullwalk.md) and [clock calibration](../relational_exchange_dynamics_20270101/clockcal.md) already contain the tetrahedral spinor dispersion, speed bound and common spin-one comparator. The earlier [spatial cover](../exchange_charge_and_spatial_cover_20261231/space.md) constructs a diamond cover. Here we ask when exchange labels themselves are complete measurements, derive the principal symbol before choosing axes, and cross-check geometry with classical statistics and a spectral response of the same walk.

## 1. Why four channels in one operational class?

Let ZX=wXZ with w a primitive p-th root. Modulo central phase there are p+1 maximal commuting lines in the two-generator plane. Use their eigenvalue-one rays. In the Z basis these are delta at zero and p normalized chirps w^(m x^2/2) with modular division by two. Summing the ray projectors gives I plus parity by the finite geometric sum over m. Thus they all live in the parity-even sector of dimension d=(p+1)/2. The half-projectors E_a sum to the identity there. The Hilbert-Schmidt Gram of E has diagonal 1/4 and off-diagonal 1/(4p) by quadratic Gauss sums. It is invertible.

**Selection criterion.** Require the one-step label probabilities to distinguish arbitrary mixed states of the participating complex sector. Since the effects are independent, completeness requires p+1=d^2. Hence p=3 is the only odd prime in this class. Equivalently, more labels than four leave internal coherences hidden from this measurement. reconstruct.py constructs hidden traceless perturbations through p=31. The criterion is extra physics. Allowing additional settings, a different sector, nonprime clocks or a different count rule changes the problem. The Weyl ray construction is standard finite quantum measurement theory.

Let V have rows the conjugate rays divided by sqrt(2), restricted to the even sector. P=VV* is a projection and C=2P-I is a unitary involution. Its diagonal vanishes and every other transition has probability 1/p. This reflection is the unique involution with prescribed positive subspace. Choosing an involution and that subspace remains an assumption.

## 2. Wave geometry without placing the labels

One tick applies C and increments only the output counter. The Fourier symbol on counts is diag(exp(-i k_a)) C. Equivalently propagate amplitudes between count layers, labelling paths by the current output channel. A coherent count register allows histories to interfere. Copying every intermediate output would define another experiment. For a translation-invariant unitary extension allow signed counter offsets, or use a sufficiently large periodic register. Positive count histories from the origin form the forward sector.

Near the positive eigenphase the first-order two-by-two symbol is sum k_a E_a. For p=3 its determinant is

    Q(k) = [(sum k_a)^2 - sum k_a^2]/12.

Thus the coefficient matrix on covectors is (J-I)/12, with J all ones. Each single-label covector is null. The inverse on count displacements is 4J-12I. Confusing the covectors with the primitive displacement vectors would turn this into a false microscopic light-speed claim.

The total count T=sum n_a is distinguished by permutation symmetry. Every increment advances T by one. The three unordered 2+2 partitions furnish all balanced binary contrasts up to sign. Choose representatives X_i, with rows (+++),(+--),(-+-),(--+). In the corresponding covector basis k_a=omega+X_a dot k the symbol becomes

    omega^2 - (k1^2+k2^2+k3^2)/3.

This is Lorentzian signature in an infrared wave equation. The quadratic form was obtained before introducing spatial coordinates. It does not imply exact Lorentz symmetry of the discrete substrate. Since consecutive equal labels are forbidden, after two ticks the available paired increments are the six signed coordinate steps of size two. At T=2m the number of kinematically reachable addresses is binomial(2m+3,3)-4 binomial(m+2,3) by excluding any count above m. This grows as (2/3)m^3. The script checks reachable sets through tick 17. Destructive interference can still remove individual amplitudes.

## 3. A second observer can infer the cone from a different experiment

Rephase the ternary C into an imaginary quaternion matrix (the script checks the orientation). Deform its three matching amplitudes to sqrt(p_i) where p_i>0 sum to one. Both orientations remain Hermitian involutions. This is a family of dynamics, not a derivation of why the rates vary. Principal minors give the exact characteristic polynomial

    lambda^4 - 2 sum_i p_i cos(2 k_i) lambda^2 + 1.

The constant term follows from determinant one. The odd terms vanish by the diagonals of C and its inverse. The second minors are minus the corresponding matching probabilities before multiplying the phases. Thus sin^2 omega=sum p_i sin^2 k_i. Where differentiable, the exact group velocity satisfies sum v_i^2/p_i <= 1 by the nonnegative variance of cos(2 k_i). A microscopic path can lie outside that ellipsoid. The bound concerns propagating wave packets, not strict support.

Now fully dephase after every step. A label transition preserves one contrast and reverses the other two. The i-th contrast has autocorrelation (2p_i-1)^m at lag m under the uniform stationary measure. Summing the autocorrelations gives the asymptotic variance per count D_i=p_i/(1-p_i). Therefore

    v_i^2 = p_i = D_i/(1+D_i)

for the principal axis wave speeds. The classical experiment infers the coherent cone only inside this family. cone.py compares 250000-step traces and independent diagonalizations at 1200 momenta. The orientation cannot be inferred this way.

## 4. What fails to select a time arrow

orientation.py factors the coin and sign matrices into two commuting Pauli triples. The positive and negative eigenspaces give opposite signs of Im tr(V1 V2 V3)/2 in the projected velocity matrices. Their product magnitude is sqrt(p1 p2 p3). A blank phase-sensitive qubit can record the sector by a reversible controlled operation. Applying it twice erases the record. The two sectors have equal population on a single-label input. Conjugating the imaginary step changes it by a global minus, even for inhomogeneous real amplitudes. Label probabilities cannot select a sign. A complex three-projector loop can distinguish an orientation relative to a phase reference. It is not a CKM invariant. A causal update order, helicity sign and irreversible macroscopic record are distinct observables. No spontaneous CP or thermodynamic arrow follows here.

Context on [mutually unbiased Weyl bases](https://arxiv.org/abs/2011.15078), [curved quantum walks](https://arxiv.org/abs/1505.07023) and [split-step Dirac simulation](https://arxiv.org/abs/1712.03911). No priority claim for these general mechanisms.

## 5. Can an isotropic background be selected by the records?

For the flat matching family the heat return at fixed positive spectral time is a product of three exponentially scaled Bessel I0 functions, as derived in spectral.md. Its logarithm is strictly convex in the matching probabilities. The second derivative of log I0 is a variance of cosine in a tilted circle ensemble. With their sum fixed, equal probabilities uniquely minimize the return at every positive time. They also maximize the entropy per classical transition. These are selection criteria, not compulsory dynamics.

A local memory control uses only the history of which contrast was preserved at each scattering. With counts n_i give choice i probability proportional to 1/(1+n_i). Write d_i=n_i?n/3. The conditional change in sum d_i^2 is 2 sum p_i d_i + 2/3, at most 2/3 by opposite ordering. Consequently the expected squared distance of empirical frequencies from the uniform point is at most 2/(3n). Frequencies and then the next-step probabilities converge in probability. This gives a uniform local cone in the limit when the resulting probabilities are used in the coherent walk. It is a classical feedback experiment with a separate coherent probe, not a simultaneous measurement of unobserved paths.

Across 24 reproducible histories the mean probability-vector distance was .04217, .01387 and .00386 at 100, 1000 and 10000 ticks. Reversing the feedback to probabilities proportional to 1+n_i leaves .34219 at 10000 ticks. Both laws are label-symmetric. The reinforcement control is the ordinary Polya urn. Permutation symmetry alone does not guarantee a unique macroscopic cone.
