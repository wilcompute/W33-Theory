# Pairwise-identical loss can hide a factor of three in logical distinguishability

Use the three-share H27 stationary qutrit from [the previous packet](https://github.com/wilcompute/W33-Theory/blob/f1ca66f12360e1a60555bd9dea3840c584a99819/analysis/rocky_toe_replays/magnetic_ladders_and_h27_erasure/reference/README.md), which corrects any one known erasure. With exact classical mask flags, output relative entropy between any two logical inputs (finite D) is the input D multiplied by F = P(at least two shares survive). The input-independent mask flag makes the entropy split into conditional terms; two or more shares recover exactly, fewer are input-independent. The underlying erasure code is the known [Cleve–Gottesman–Lo three-qutrit scheme](https://arxiv.org/abs/quant-ph/9901025).

Let each single share have survival p, each pair joint survival q, and all three joint survival t. Inclusion–exclusion gives exactly F=3q−2t. Nonnegativity of the probabilities for live counts 0/1/2/3,
    (1−3p+3q−t, 3p−6q+3t, 3q−3t, t),
gives sharp bounds max(0,2q−p)≤t≤min(q,1−3p+3q); uniform sampling within each count shell achieves both endpoints. For p=1/2, q=1/4, consider the two uniform ensembles of masks with even or odd parity. They have **identical one- and two-share joint distributions**, but achieve the extremal F=3/4 and 1/4 respectively. One can distribute the three masks on three sites at any separation; this is not a model of a measured hardware noise process or a declaration that either law is generic. Pairwise independence is not enough even for exact calibration of labelled loss.

## Imperfect flags with no local vacuum marker

Replace each failed qutrit by I/3 so its state has no separately orthogonal erasure symbol. The receiver gets the three quantum systems and the three readout flag bits; each bit independently flips with probability ε after the correlated mask is drawn. Take commuting logical inputs diagonal in the logical computational basis: ρ=(1/2,1/3,1/6), σ=(1/3,1/3,1/3). We calculate relative entropy of the complete available output including the noisy flag. No decoder or flag guess is imposed.

The density matrices commute. Resolve each orbit of simultaneous translation by differences (u,v)=(x₁−x₀,x₂−x₀), Fourier-transform its three x₀ positions to modes k=0,1,2, and condition on the observed flag. With no loss only v=2u,k=0 contributes eigenvalue ρ_u. With exactly two live positions i,j the state is diagonal and constant within each orbit, giving eigenvalue ρ_[(x_j−x_i)/(j−i)]/9. With zero or one it gives 1/27. Mixtures over actual masks retain that same eigenbasis. The replay sums the exact rational eigenvalues and applies ordinary logarithms to the relative entropy.

| Flag flip probability | Even-parity D_out/D_in | Odd-parity D_out/D_in |
|---|---:|---:|
| 0 | .750000 | .250000 |
| .10 | .584942 | .230929 |
| .25 | .341811 | .201559 |
| .50 | .183624 | .183624 |

The last equality holds in this diagonal-input family, not because the unflagged output states are the same. When flags are wholly random, even-mask output on a code orbit has eigenvalue 1/108+ρ_u/12 at each of its three momenta; off-code orbits have input-independent eigenvalues. Odd-mask output has exactly triple this eigenvalue in the single code-orbit k=0 mode and input-independent values elsewhere. Hence the relative-entropy contributions agree, although the spectral weights differ. Partial flags reveal the higher-order correlation that single and pair mask calibration misses. This is an exact noise-model counterexample, not a link to physical stress or a claim for generic noncommuting logical states without flags.

Replay: `python replay.py`; numeric last digits in logarithmic quantities are not interval-certified.
