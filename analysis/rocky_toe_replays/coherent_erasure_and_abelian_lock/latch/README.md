# A coherent mode eraser for the record-sensitive carrier latch

The [preceding latch](../../robust_clock_and_guard/clock/README.md) captures with probability one even when its output-port detuning depends on the record b, but tracing the outgoing quantum leaks coherence. Merely observing raw arrival is not the fix. This pass constructs an environment-assisted receiver for this specific detuning model. The use of a detector basis to erase which-path information is established (see [Kwiat, Steinberg and Chiao](https://doi.org/10.1103/PhysRevA.45.7729) for a quantum-eraser experiment). The results here concern the exact clock waveforms and a finite receiver, not experimental hardware.

## The outgoing modes have a universal equivalent

Let e_b be the normalized single-emission temporal mode for record eigenstate b. Its Gram matrix in the convention G_ij=<e_i|e_j> is exactly

```
G_ij = kappa / (kappa + i (delta_j-delta_i)).
```

As before this follows from the cross-record Lyapunov/Sylvester equation for scalar capture on a static connected path. The same Gram matrix is realized by the simpler waveforms

```
f_b(u) = sqrt(kappa) exp(-kappa u/2) exp(-i delta_b u),  u>=0.
```

Equal Gram matrices give a linear isometry e_b→f_b on the span of the emitted modes; one can implement it abstractly by a coherent unitary mode converter with unused ports, calibrated to the temporal modes. This works on superpositions and on data entangled with a reference. After conversion, measuring u has density kappa exp(-kappa u), *independent of b*. The conditional work operator is a common scalar times diag(exp(-i delta_b u)); a known diagonal phase correction restores the state for every outcome. Thus this is a deterministic coherent recovery with access to and control of the emitted mode and a classical feed-forward, not postselection or a raw-timing correction. Without access to the reservoir or feed-forward, a unitary acting only on the unobserved modes preserves the Gram matrix and does not repair the original reduced channel.

## Exactly three discrete readout ports for an equally spaced qutrit

For delta_b=delta_0+b Delta and Delta nonzero, G is positive-definite Toeplitz. Shift e_0→e_1 and e_1→e_2. Equal pair inner products make this an isometry on the two-dimensional domain. Complete it to a unitary S on the three-dimensional mode span by mapping the one-dimensional orthogonal complements. In an eigenbasis |r> of S with eigenvalue lambda_r,

```
<r|e_b> = lambda_r^b <r|e_0>.
```

A measurement of that output port has probability |<r|e_0>|² independent of the record, and diag(lambda_r^-b) corrects it. No continuous arrival-time monitor is required in this case. With three distinct nonzero-overlap modes a complete rank-one projective read on their span uses three ports; this construction gives such a read, not a design for their physical coupler bandwidth. The passive transform needs coherent access to the emitted *mode*, not just a timestamp.

## Single-mode herald independent of distinct detunings

Even one matched mode can recover all three record amplitudes, probabilistically. For n distinct detunings take f proportional to E G^-1 1, where columns of E are the emitted modes. Then <f|e_b> is the same real amplitude and the success probability is 1/(1^dagger G^-1 1). For this Cauchy kernel the denominator is exactly n. To see it, write z_i=i delta_i and v=G^-1 1. The rational function R(z)=1−kappa sum_j v_j/(kappa+z_j−z) has zeros at every z_i, poles at kappa+z_j, and tends to one. Hence R(z)=prod_i(z−z_i)/prod_j(z−z_j−kappa). Comparing the coefficient of 1/z gives sum_j v_j=n. Thus the fixed equal-complex-amplitude herald succeeds with probability 1/3 for three distinct detunings. Repeated values count as one distinct waveform. This is not an upper bound when different herald phases and their feed-forward are permitted, or when approximate equality suffices.

## Numerical replay and limitations

`OPENBLAS_NUM_THREADS=1 python eraser.py` computes actual temporal overlaps from 48 disordered eight-position clock Hamiltonians, verifies the isometry/one-mode amplitudes and tests all conditional rephasings of the three-port decoder. The largest residual was 2.1e-12. An independent example with delta/kappa=0,1,2 has raw time-three detection densities .48021, .35992, .13778; hence raw arrival timing can leak the record. The coherently converted three-port probabilities in that same example are .15657, .64249, .20094 for *every* input record, with exact phase corrections in the model. This corrects the earlier terminal bias, not arbitrary distributed logical noise, lost photons, unknown drifts of the mode basis, or preparation/feedback faults.
