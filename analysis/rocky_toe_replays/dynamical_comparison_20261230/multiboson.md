# Multi-boson occupation sectors and a higher Pascal law

This is an independent extension of communication.md's binary occupied-arm theorem. Local receivers now see number-dephased occupations r_i >= 0 in m_i internal bosonic modes, with no live side channel reporting attempts. An r_i-photon Fock sector has finite dimension
\[
M_i(r_i)=\binom{m_i+r_i-1}{r_i}
\]
including M_i(0)=1. This incorporates arbitrary interference and entanglement within each fixed local number sector. Coherences **between** different local number patterns are erased. As before, fresh separate maximally entangled input/reference pairs have target dimensions d_i, D=product d_i, and arbitrary initial independent shared quantum reservoirs are allowed. A nonempty downward-closed family F of nonnegative occupation vectors gives feasible source transmissions; all coordinates are bounded by finite K_i.

For each actual number branch, apply the dimension domination inequality from communication.md to its whole joint transmitted system, of dimension product_i M_i(r_i), and replace that system by maximally mixed independently local signals. The cost in positive-test expectation is product_i M_i(r_i)^2. The sender-conditioned reference/remote marginal is no larger as a positive operator than its full no-signaling marginal, so after branch-specific decoders the Bell test probability is at most D^-2 times that cost. This yields the universal cap
\[
F_B\le \min\left(1,D^{-2}\sum_{r\in F}\prod_i M_i(r_i)^2\right).
\]
This bound is **sharp in the local no-saturation regime**
\[
\boxed{\sum_{r=0}^{K_i}M_i(r)^2\le d_i^2\quad\text{for every }i.}
\]
Indeed, teleportation produces one uniform Pauli correction label among d_i² per arm. Partition a subset of these labels into disjoint lists of sizes M_i(r)^2 for each available number, with zero correction assigned to the unique vacuum. Each nonzero occupation sector can report its own list by dense coding in dimension M_i(r), using its own shared reservoir. Transmit exactly when the correction word has assignments at all arms and the assigned occupation vector belongs to F. Otherwise send the all-vacuum vector and fail deterministically. This attains the sum. It requires arbitrary ideal control of Fock subspaces and prior entanglement; it is not a protocol implemented with passive linear optics alone. When local saturation occurs, the bound need not be sharp; the earlier binary-arm theorem covers that special case without assuming no saturation.

For identical modes m and a total number budget K, F={r:sum_i r_i<=K}, the numerator is the truncation through degree K of
\[
\left[\sum_{r\ge0}\binom{m+r-1}{r}^{2}z^r\right]^n
=\left[\frac{\sum_{j=0}^{m-1}\binom{m-1}{j}^2z^j}{(1-z)^{2m-1}}\right]^n.
\]
The equality is Euler's hypergeometric transformation with parameters a=b=m and c=1: the numerator terminates at m−1. At m=1, this gives the multiset Pascal count binom(n+K,K) (stars and bars) when K+1<=d²; at m=2 it is [(1+z)/(1−z)^3]^n. Here the square of the Fock dimension is not an arbitrary assigned weight: it is required by the entanglement-assisted dimension domination inequality and attained by dense coding. At n=2, m=2, d=4, K=2, the numerator is 1+8+34=43, giving exact fidelity 43/256. At n=3 and the same m,d,K it is 88/4096=11/512. At n=3,m=1,d=2,K=3 it is 20/64=5/16.

The standalone additional verifier multiboson.py checks 203 exact generating-function and stars-and-bars identities through m=8, r=20 and enumerates 4,816 correction words in four no-saturation cases. The result does not replace the main binary-arm communication theorem; it extends to several photons per arm under an explicit sufficient condition for sharpness. It supplies another direct operational relation between the generalized Pascal pattern and information capacity, but does not identify distinct physical occupation sectors with one photon.
