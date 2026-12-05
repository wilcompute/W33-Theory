# Common-clock falsifier: two Bell coherences and one calibrated local coherence

Compare elementary phase ticks on two probes with equal gap phase θ per tick, inside a window. At each site the integer tick count has the same Poisson mean μ. Model a partly shared clock by N_A=C+L_A, N_B=C+L_B, independent Poisson C of mean fμ and L_A,L_B of mean (1−f)μ. This spans the completely independent and completely shared limits. Neither an individual interrogation nor its full local phase channel distinguishes f; all population and single-probe Ramsey observables agree. The joint Fourier multiplier is exp[fμ(e^{i(s+t)}−1)+(1−f)μ(e^{is}+e^{it}−2)]. If the tick counts are measured as records, the conditional phases are known and can be undone; the decoherence here is from discarding the record, not nonunitary elementary evolution.

Let g be the magnitude of one local coherence, g_- the magnitude between |01> and |10>, and g_+ the magnitude between |00> and |11>. Exact tests for equal gaps, where g≠1:
- log g= μ(cos θ−1).
- log g_- / log g = 2(1−f).
- log g_+ / log g = 2+2 f cos θ.

The second relation identifies the shared fraction and the third is a parameter-free held-out check given the calibrated θ. For θ=0.25 and μ=20, every single-probe coherence is about 0.537, but the relative-mode Bell coherence ranges from about 0.288 (independent) to 1 (shared). Direct Poisson summation confirms the analytic formula for equal and unequal gap probes. Near θ=0 the model becomes Gaussian to leading order; its finite-phase cosine dependence tests the proposed Poisson tick statistics, not merely the existence of dephasing.

[Bonifacio](https://arxiv.org/abs/quant-ph/9901063) discusses fluctuating time as a decoherence model, and [Boter et al.](https://arxiv.org/abs/1906.02731) use Bell coherences to probe common noise. Our contribution here is the joint finite-tick consistency test and independent replay for the candidate exchange-clock models. A positive clock-like signal could be ordinary correlated noise; without cross-gap/channel controls it is not evidence for fundamental discreteness. This is distinct from the coherent clock transport construction.

Replay: python noise/replay.py.
