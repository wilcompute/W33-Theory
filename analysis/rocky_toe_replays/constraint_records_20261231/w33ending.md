# Finite symplectic geometry determines the smallest complete Gaussian witness loss

This connects the preceding ending theorem to W(3,q) as a candidate information geometry, without identifying its 40 point modes with physical photons. Earlier native [[130,52,8]] uses the 130 projective LINE coordinates, and its minimum code support is a separate statement. Here the Gaussian witness subspace comprises the least adjacency eigenspace of the POINT graph.

## Spectrum and projection
Vertices are the projective points in F_q^4 with adjacency when distinct and symplectically orthogonal. There are N=(q+1)(q²+1) points, degree q(q+1), and common-neighbor counts q−1/q+1 for adjacent/nonadjacent pairs. The SRG identity yields the three adjacency eigenvalues q(q+1), q−1, −(q+1). The last space has dimension q(q²+1)/2, and its orthogonal projector is

    P_- = [(q²−1)I − (q+1)A + J]/[2q(q+1)].

Every site has equal leverage q/[2(q+1)]. For real passive Gaussian mixing into this subspace, with witnesses entangled uniformly as in ending.md, the complete loss of any one witness normal mode by homodyne on a set J of sites occurs iff the negative adjacency eigenspace has a nonzero vector entirely supported on J. (The restricted projection has a unit principal-overlap eigenvalue precisely in that case.) Thus minimal support determines a geometry-controlled threshold for complete loss, independent of squeezing.

## Exact support theorem, all prime powers
Any real vector v in the negative eigenspace has Rayleigh quotient −(q+1). Write its support as p positive entries and m negative entries. Same-sign edge terms are nonnegative. Consequently

    −(q+1)||v||² = v^T A v
      ≥ −2 (sum v_+) (sum |v_-|)
      ≥ −sqrt(pm) ||v||²
      ≥ −(p+m)/2 ||v||².

It follows that every nonzero v has support at least 2(q+1). Equality forces p=m=q+1, equal amplitudes in magnitude, every cross edge present, and no same-sign edges. Thus the support is an induced K_(q+1,q+1).

Such a support always exists. Choose a nondegenerate symplectic two-plane W; its projective points form an independent set of q+1 points because every pair of distinct rays has nonzero symplectic pairing. The symplectic orthogonal W^perp is another nondegenerate 2-plane with independent projective points. All cross pairs are adjacent. The vector +1 on W and −1 on W^perp has Rayleigh quotient −(q+1), the exact minimum eigenvalue of A, and is therefore a genuine eigenvector on the whole graph, not merely the induced subgraph.

Conversely any equality support consists of these two planes: two rays in either independent side span a nondegenerate plane, and every point on the other side lies in its orthogonal complement, whose q+1 rays exhaust that side. The first side must then exhaust the perpendicular of the second. The two planes can only be interchanged, so the minimal support count is precisely half the number of nondegenerate projective lines. There are [4 choose 2]_q=(q²+1)(q²+q+1) total lines and (q+1)(q²+1) isotropic ones (each point lies on q+1 isotropic lines, each has q+1 points). Thus count q²(q²+1)/2.

For W33, 15 equally squeezed witness modes in 40 world modes can never lose one entire conditional witness normal mode through fewer than eight fixed coordinate endings. At eight sites, there are precisely 45 possible complete-loss supports, each the two sides of a K4,4. The overlapping eigenspace dimension of a minimal support is one, since equality forces the sign partition of the connected induced graph up to reversal and amplitude. Partial entropy loss still occurs from a single site; this is not quantum correction of arbitrary eight-site error, and not an identification with the distance-eight [[130,52,8]] line code. It gives a new direct bridge between projective point adjacency and conditional Gaussian record deletion.

## Replay
python w33ending.py. Exact integer projectors, SRG equations, and complete plane/complement enumeration for prime q=2,3,5,7, respectively 10,45,325,1225 minimal supports. The mathematical proof works over all finite field prime powers; the script implements prime fields only. The general spectral support inequality is elementary; no claim of historical priority is made.
