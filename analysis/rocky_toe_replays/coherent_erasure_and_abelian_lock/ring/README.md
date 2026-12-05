# The virtual ring coefficient is an interval convolution, even with unequal gaps

The [parallel G2 recoupling study](https://github.com/wilcompute/W33-Theory/commit/d0eb252478ecc79d588fd8f7771b8927eb35e405) verified the distinct-edge virtual loop denominator through n=12. The same Catalan factor appeared in earlier repo high-field winding calculations. Here is an all-n transfer proof for this loop, and an exact inhomogeneous generalization.

Take an n-edge simple cycle. A proper nonempty subset of the edges already used decomposes into runs (nonempty contiguous edge intervals). Only the two endpoint vertices of each run are excited. Give each vertex v its own positive charge-blind excitation gap Delta_v, so the intermediate gap at S is the sum of its runs' two endpoint gaps. The contribution F(S) obeys
```
F(empty)=1,
F(S)=sum_(e in S) F(S minus e) / gap(S),
W(full)=sum_e F(full minus e).
```
For a single interval I define g(empty)=1 and
```
g(I) = [sum_(e in I) g(left of e) g(right of e)]
       / [Delta_left endpoint of I + Delta_right endpoint of I].
```
Then F(S)=product_(runs I in S) g(I). Proof: assume it for all smaller subsets; grouping removals by their containing run, the sum within one run is its pair of endpoint gaps times g(I), times all the other run factors. The grouped factors sum to gap(S), which cancels the denominator. The last-step numerator is the sum of the n length-(n-1) interval values. Thus a polynomial O(n³) interval dynamic program replaces an exponential subset census. All contractions agree with the common-gap scalar denominator assumption when the matter excitations at a vertex share one gap; different internal excited levels or extra intermediate interactions need not factor.

For unit gaps g(I)=C_length(I)/2^length(I), by the Catalan recursion. Therefore the parallel conjecture is exact at all n:
```
W_n = n C_(n-1) / 2^(n-1) = binomial(2n-2,n-1) / 2^(n-1).
```
At n=6 this is 63/8. With vertex gaps 1,2,3,4,5,6, the denominator coefficient is 4/165 instead. The complete linked operator also has its vertex contractions and coupling/geometric factors; this result covers the histories using each edge precisely once, not repeated-edge or folded Schrieffer–Wolff terms. It does not select which graph cycles are facial.

Replay: `python interval.py`. The interval formula is cross-checked against every proper-subset value on 30 random unequal-gap cycles, sizes 3 through 12, plus uniform exact coefficients.
