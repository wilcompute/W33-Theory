# Exchange count is not fixed by a fully observed reduced causal comb

This is a distinct outside-the-box test of the hypothesis that time is the count of exchanges. We do not use a zero-effect identity jump to inflate a count, nor merely compare two different Hamiltonians. We use the *same* microscopic Stinespring isometry and change only the instrument that records its environment. Nonuniqueness of quantum unravelings is well-established; see Wiseman and Diósi, https://arxiv.org/abs/quant-ph/0012016 and Brun, https://arxiv.org/abs/quant-ph/0302080. The project-specific comparator is exact for the native partial-SWAP family and for independent temporal interventions.

Let S exchange two d-level registers and define

    Φ_q(ρ)=(1−q)ρ+q SρS, 0<q<1.
    V=√(1−q)|0>⊗I+√q|1>⊗S.

V is a fixed system-to-environment isometry. Choose a kick strength t in [q,1] with p=q/t. Define U±=√(1−t)I±i√t S. A distinct monitored realization has Kraus operators

    M0=√(1−p)I, M±=√(p/2)U±.

The two nontrivial outcomes are actual partial-SWAP unitary kicks. Their sum is Φ_q, because the opposite commutator terms cancel and p t=q. No identity kick is included in the count. Moreover this is a measurement of the *same* V: its three-by-two detector isometry has columns
    (√[(1−p)/(1−q)], √[p(1−t)/(2(1−q))], √[p(1−t)/(2(1−q))])
and
    (0, i√[pt/(2q)], −i√[pt/(2q)]).
They are exactly orthonormal. This is a valid three-outcome POVM on the two-dimensional environment, physically realizable by extending it to a larger detector. Thus the underlying reduced process, and even its chosen premeasurement isometry, can be identical despite different monitored nonidentity unitary-kick counts.

With fresh independent environments, the total N over n elementary intervals is Binomial(n,p), independent of input state. Every system-only experiment with arbitrary adaptive instruments and independent entangled reference registers has the same comb, since each reduced channel is identical including its reference extension. The recorded count statistic nevertheless changes. For q=.02 and n=19, the event count mean ranges from .38 (t=1) to 19 (t=q), a factor fifty. At native order-three t=.75 the mean is .5066667. The all-system process cannot identify which count is used. This does not eliminate an ontology with a privileged microscopic interaction definition. It shows that identifying time with *recorded* effective unitary kicks requires defining the record instrument, not just the reduced causal evolution.

The full count-conditioned generating superoperator is G(z)=(1−p)I+p z[(1−t)I+t Ad_S], where I denotes identity map. Its eigenvalue on operators even under swap conjugation is 1−p+p z; on odd operators it is 1−p+p z(1−2t). Conditional on N=m the odd coherence contrast is exactly (1−2t)^m. Summing the count restores (1−2q)^n. Conversely a calibrated independent counter and parity-sensitive probe identify p and t jointly; the count mean identifies p and the coherence identifies q. Neither can be inferred from the reduced comb alone.

In the continuous-time Markov version, nonidentity signed kicks occur in a Poisson process of rate γ=D/t, with random signs equally likely. All choices have the identical generator D(Ad_S−I), hence unobserved odd coherence exp(−2DT) at horizon T. At D=.4,T=3, t=.001 produces mean 1200 kicks, t=.75 mean1.6, t=1 mean1.2, identical system coherence .09071795. The count divergence as weak kicks shrink is exact, not an assumption about the Planck scale or physical photon rates. Fixing the actual microscopic native t=.75 and privileged independent counting law removes this particular rate ambiguity; adding physical conditions is essential.

Verifier: 36 fixed-isometry cases across d=2,3,4, explicit detector isometry and complete superoperator, six retained-reference trace-nonincreasing instrument steps per case, count PGF, Poisson statistics. Maximum dilation residual below 1e−12; all checks passed. No unique unravelling or origin of time claim. Run python count.py.
