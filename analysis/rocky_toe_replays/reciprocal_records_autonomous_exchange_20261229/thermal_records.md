# Reversible thermal records: recovering dissipation from two contrast-only histories

Intake 634e8babb (Pass 13123 reservation); actual predecessor e38e07b5 Pass 13122, Life v0.9 reconciles earlier v0.7/v0.8. Previous Rocky spectroscopy used complex phase or lower-half-plane zeros to quantify the information lost from one visibility curve. This independent extension asks whether a *reverse* protocol supplies the missing information without phase measurement. Targeted searches of repository for Crooks visibility/thermal Loschmidt work/two-circle phase retrieval found no matched report. Primary antecedents: Crooks work relation in optical spectra https://arxiv.org/abs/1006.3522 ; quantum field work distributions https://arxiv.org/abs/1902.03258 ; general two-line entire-function phase retrieval and Hadamard factorization https://arxiv.org/abs/2202.03733 . We do not claim general phase-retrieval or Crooks novelty.

## The finite-work thermal record theorem

Consider a forward microscopic reversible protocol and its microreversed counterpart, each prepared in its respective equilibrium Gibbs state at fixed known finite inverse temperature β>0. Assume the two energy measurement (or equivalent work characteristic) distributions satisfy Crooks:
p_R(−w)=p_F(w) exp[−β(w−ΔF)].
Let p=p_F, q(w)=p_R(−w); F(z)=Σ p_j exp(iw_j z), Zβ=F(iβ)>0. Then the two visibility curves available to a Ramsey observer are |F(t)| and |F(t+iβ)|/Zβ. The sign reversal of the reverse-protocol time makes no difference to its modulus. The finite support w_j need not be commensurate, nor known.

**Theorem:** for finite work distributions with nonnegative weights, the ordered pair of complete visibility curves at a given β>0 uniquely determines the work distribution up to translation in energy. In particular the dissipated work D=E_p W−ΔF=β^−1 KL(p||q) is uniquely determined, without a phase reference.

Proof. If F and G are a pair of competing finite exponential sums with both visibility curves equal, their meromorphic ratio R=F/G obeys R(z) conjugate(R(bar z))=1 by analytic continuation from the real axis. Reflection about the line Im z=β gives R(z) conjugate(R(bar z+2iβ))=c², c=F(iβ)/G(iβ)>0. Dividing and conjugating gives R(z+2iβ)=c²R(z). If R has a zero or pole, infinitely many translates at imaginary heights separated by 2β have the same multiplicity. But a nonzero finite sum with positive coefficients and real exponents is zero-free for all sufficiently large positive or negative imaginary arguments, uniformly over the real part: its unique extreme-frequency term dominates the sum of the others (group exact repeated work values first). Therefore R has neither zeros nor poles. The entire functions F,G are exponential type, order ≤1, with identical zeros including multiplicities. Hadamard factorization implies R=e^(az+b). Real-line moduli impose pure imaginary a,b, F(0)=G(0)=1 removes the constant, hence F=e^(iδz)G. This is a translation. It leaves both normalized modulus traces invariant, shifts mean work and ΔF by the same δ, and preserves dissipation. β=0 fails (two curves coincide); absolute energy or source-dependent scalar counterterms remain inaccessible. Finite support is essential to the argument, so an infinite-field extension needs new hypotheses.

For equally spaced work distributions a finite polynomial variant uses two concentric circles r=e^(−βε) and 1. A ratio preserving two circles is forced by reflections to R(r²z)=constant·R(z), so all offzero finite zeros/poles would have infinite geometric orbits. The ratio must be a monomial. The result complements the previous exact visibility deficit: one trace leaves invisible inner factors; a thermally reversed trace resolves them under Crooks assumptions.

## Direct reconstruction of dissipated work from ideal contrast spectra

Let f(s)=log F(is), a(s)=log A(is)=f(s)+f(−s), b(s)=log B(is)=f(β+s)+f(β−s)−2f(β), where A(z)=F(z)F(−z) is the analytic continuation of the **squared forward contrast**, and B similarly for the reflected reverse distribution. A and B have Fourier coefficients given by work-difference autocorrelations, obtainable in principle from the full real contrast data. Then
  f(s+2β)−f(s)=b(s+β)−a(s)+2f(β).
Let w_min be the minimum occupied work. As s→∞, f'(s)→−w_min and b(s+β)−a(s)→−2β w_min−2f(β)=2β(ΔF−w_min). Differentiating and telescoping from s=0 yields
  E_p W−w_min = Σ_{j≥0}[b'((2j+1)β)−a'(2jβ)].
Subtract the high-imaginary-time limit of b−a divided by 2β to obtain D, with no phase data. This algorithm is **not a stable noise inversion** in general: analytic continuation strongly amplifies tiny omitted spectral weights. Use known support or measured Fourier error controls for a realistic experiment. The exact uniqueness theorem does not establish a universal finite-sample guarantee.

## Executed tests

1. Three independent binary factors with weights [.2,.35,.6] generate eight distinct work spectra by factor reflection. All have identical forward real contrast (max difference 3.33e−16). Their reverse contrasts are distinguishable. An 80-point β scan from .02 to 10 finds best sampled worst-pair RMS separation .021133995 at β=2.243265266. This is a fitted *measurement temperature for these candidates*, not a universal constant. At 129 sample times and independent Gaussian RMS contrast error .05, nearest-candidate classification of the known eight reverse curves succeeds on 799/800 seeded trials; at .001,.005,.02 all 800 succeed. Different candidates have different dissipated work despite matching forward traces.
2. Real noncommuting sudden quenches of the Life spin ring H0=−Σ(X+.4 ZZ+.15Z) and H1=H0−fZ0. Prepare Gibbs states of H0/H1 independently; calculate forward/reverse work transition weights from both eigensystems and verify Crooks numerically. Tiny numerical symmetry leakage below 1e−24 is removed. Construct ideal autocorrelation Fourier weights; evaluate the recurrence using stable logsumexp of the two contrast spectra and truncate at 600 positive steps. Results:
| n | f | β | exact D | two-contrast estimate |
|---|---|---|---|---|
| 3 | 1 | .8 | .282086154851408 | .282086154850736 |
| 4 | 2 | 1 | .934842374932183 | .934842374932934 |
| 4 | −4 | 1.4 | 3.860428619225737 | 3.860428619226221 |
The maximum reconstruction error is 7.52e−13 in these ideal noiseless spectral controls. Adding 2π to every work value changes neither measured contrast nor dissipated work (residual 5.55e−16).
3. This supplies an operational bridge to Life's arrow of time: forward and reverse reversible histories can have different records because of their conditional thermal preparation, and their two contrast curves encode average dissipated work and relative entropy of the reflected distributions. No macroscopic irreversible law or spontaneous Gibbs preparation is derived. It neither determines Newton coupling nor removes absolute source-dependent contact ambiguity.

Replay OPENBLAS_NUM_THREADS=1 python thermal_records.py > thermal_records.json (NumPy/SciPy). All assertions ran. No experiment on hardware.
