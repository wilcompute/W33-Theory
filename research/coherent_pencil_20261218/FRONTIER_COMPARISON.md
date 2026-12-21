# Which twelve modes survive the Frontier quotient?

21 December 2026. Independent follow-up to [Pass 13043](../../analysis/PASS13043_ROUND.md), [Pass 13042](../../analysis/PASS13042_ROUND.md) and [the history link](HISTORY_FLUX.md). Primary text [De Luca, Silverstein and Torroba, arXiv:2612.30255v1](https://arxiv.org/abs/2612.30255v1), submitted 18 December 2026, [supplement](https://github.com/gbdl/ds-frontier).

## Scope and priority

The authors construct a candidate four-dimensional metastable de Sitter vacuum within M theory. Their first balance involves negative OM5 tension, curvature and sourced flux. The residual then competes with additional fluxes, Casimir energy and wall gauge energy. The radial benchmark in (4.22-23) requires 1/4 < AC/B² < 49/192 for the stated positive-coefficient potential. Their full stability analysis includes other fields, warp constraints, a finite KK cutoff and assumptions about EFT and source matching. We did not reproduce those bounds or their Lean artifacts.

Their E6 flat bundle in section 2.4 uses three copies of a qutrit Weyl pair in a diagonal central quotient. The projective phase cancels there. This is a real algebraic overlap. Exceptional commuting triples and magnetic flavor groups have substantial prior literature, including [Keurentjes 1999](https://arxiv.org/abs/hep-th/9902186) and [Abe et al. 2009](https://arxiv.org/abs/0904.2631). A shared Weyl pair does not identify the physical representations. In particular the wall holonomies act in the u,v directions, while the nilmanifold magnetic degeneracy studied below is on x,y.

The discussion on printed pages 73–74 distinguishes exploratory particle examples from the main construction and identifies weak gauge couplings, unbroken electroweak symmetry and the cosmological constant tuning problem. We found no demonstration of our guarded histories, algebraic time quotient, or the K4 exchange construction there. Conversely our calculations do not establish their vacuum. The Dec 21 follow-ups postdate the preprint. No historical priority claim follows from these comparisons.

## Neutral test problem

Take one complex scalar with trivial intrinsic quotient character, no wall representation, periodic t, and an idealized unwarped, unsheared rectangular lowest Landau level. We use the geometric identifications of (2.13–2.18), not the full fluctuating spectrum. Take twist N=4 and fibre momentum n_t=±3, an analyst's choice. The cover has |N n_t|=12 guiding centers per sign. This is not a claim the authors selected this level for Standard Model matter. Their footnote 17 illustrates another momentum and a different field.

In the gauge f=dt+4x dy, sum Fourier modes with y indices j mod 12 and centers j/(4 n_t), with their periodic images. The scalar pullbacks on labels (n_t,n_u,n_v,n_s,j) give

* A reverses t,u,s momenta and multiplies by (-1)^(j+n_s). Here c_N=1.
* B reverses t,v,s momenta and sends j to 2 n_t - j mod 12.
* P is even on cos(4 pi z_index z). Omega then contributes (-1)^(n_t+n_u+n_v+n_s+z_index).

[frontier_glides.py](frontier_glides.py) checks commutation and squares before projection. The K convention of Pass 13037 uses -X^6 and -Z^6, with all three nonidentity translations added. Other choices of half-period character need not have this identification.

| Absolute spectator labels (u,v,s,z_index) | invariant dimension | K=3 | K=-1 |
|---|---:|---:|---:|
| 0,0,0,0 | 0 | 0 | 0 |
| 0,0,1,0 | 14 | 4 | 10 |
| 0,0,0,1 | 5 | 1 | 4 |
| 1,0,0,0 or 0,1,0,0 | 12 | 3 | 9 |
| 1,1,0,0 | 0 | 0 | 0 |

The bare odd fibre sector is killed by Omega. For one u momentum the four sign blocks form a free orbit, giving an isometry V=2 times the invariant projection on the (+3,+1) block. Extend any operator by conjugating its base block to the other three blocks. This restores the abstract Weyl pair, while applying the same undressed shift on all four blocks leaks entirely. This extension does not exhibit a local symmetry of the Hamiltonian.

## Can a local profile implement the odd link?

Use the u=1 case. Strip the nonzero Gaussian factor from each covering harmonic and work in the +3,+1 block. Define D(p,q)=exp(i pi pq/12) X^q Z^p for the x,y frequencies. Write J|j>=|-j> and Q=Z^6 X^6 J. With no momentum transfer in u the effective block is

    [D(p,q)+(-1)^q D(-p,q)+(-1)^p D(p,-q)+(-1)^(p+q)D(-p,-q)]/4.

The +2 transfer block is [D(p,q)+(-1)^p D(p,-q)]Q/4. Negative transfer follows by adjunction and reversed harmonics. [frontier_replay.py](frontier_replay.py) tests 288 cases directly on the 48 covering labels. In [frontier_link.py](frontier_link.py) the transfer generator is scaled by two for spanning. Its JSON coefficients are in that scaled, form-factor-stripped basis.

Target the particular normalized parity-odd map Y from [time_flux.py](time_flux.py) with squared Frobenius norm 3. This is a test against our hexagonal representation, not a symmetry assumed in the paper. Hermitian profiles span a real vector space. We minimize over the overall phase of Y by projecting Y and iY and taking the smaller eigenvalue of the resulting real residual Gram matrix. A shift of a frequency by 12 changes each generator at most by a sign, so the finite list exhausts these idealized spans.

| Frequencies in x,y | u transfer allowed | minimum real squared residual | complex squared residual |
|---|---|---:|---:|
| Multiples of three | no | 1 | 1 |
| Multiples of three | yes | 0.942902 | 0.888889 |
| Unrestricted | no | 1 | 1 |
| Unrestricted | yes | 0.381966 | below 1e-26 |

Only the relaxed complex span reproduces this target. This test allows the full operator to act arbitrarily on the orthogonal input sector. It does not establish a Hermitian scalar background, protect one-third translations outside the target block or bound all charged, derivative or matrix-valued couplings.

## Scale matters

At the reference lengths (4.25), X/Y is about 203.273. The rectangular harmonic overlap in this model is exp[-pi (p²Y/X + q²X/Y)/24], from the displaced Gaussian centers and their Fourier transform. Two thirds of the squared target norm on every unit input in the K=3 sector must reach the opposite Z^6 parity, requiring odd q. The projection has norm at most one. Thus [frontier_scale.py](frontier_scale.py) gives a necessary lower bound on the sum of absolute unprojected Fourier coefficients for a unit-strength link.

* Unrestricted odd q gives a ceiling 2.78e-12 per harmonic and a required coefficient sum at least 2.94e11.
* For odd q divisible by three the ceiling falls to 9.94e-105. In this restricted case the span obstruction already applies.

These statements concern a specified normalized link in a rectangular scalar approximation. Amplitude normalization, shears, warping, charged matter, higher levels and spectator mixing require separate analysis. The estimates cannot be interpreted as a correction to the authors' vacuum energy. The natural test is to compute the actual coupled eigenfunctions and the overlap at the same stabilized background before assigning a particle interpretation.
