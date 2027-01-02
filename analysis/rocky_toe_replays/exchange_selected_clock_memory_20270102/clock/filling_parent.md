# A local autonomous half-filling obstruction
The exchange-selected five-branch result uses two half-filled independent Dicke clock layers. Why is half filling selected in the first place? A positive spatial SWAP Laplacian annihilates every fixed-count symmetric Dicke state, not just the center.

The exact reduced state of the n-qubit Dicke state |D(n,k)> on a region of m qubits is diagonal in its local Dicke vectors |D(m,j)>, with probabilities

    w_j = C(m,j) C(n-m,k-j) / C(n,k)

for j between max(0,k-(n-m)) and min(k,m). If m<=min(k,n-k), every local Dicke vector occurs with strictly positive weight. For any positive local operator h with <D(n,k)|h⊗I|D(n,k)>=0, positivity then forces h to annihilate the entire local symmetric subspace. In particular it annihilates the all-zero and all-one local records and, indeed, every local reduced state of every global Dicke vector. Consequently **any positive frustration-free sum of terms each supported on at most n/2 sites that has the exact half-filled Dicke target as a zero-energy ground state must also annihilate the complete (n+1)-dimensional globally symmetric subspace.** This remains true when adding an independent selector ancilla in a fixed pure ground state: condition each local term on that ancilla; its positive compression obeys the same support result, and positivity extends the zero expectation to annihilation.

The bound is sharp. On one region of m=n/2+1 sites choose h to penalize the two fully polarized records, and combine it with a connected positive nearest-neighbor SWAP Laplacian. The uniform half-filled state has zero expectation of h since neither extreme local count is possible. For every other global Dicke count at least one extreme local count has positive probability, so within the symmetric kernel of the swap Laplacian only the half-filled state remains. Full ED at n=2,4,6,8,10 and rational support verification through n=128 confirm the construction. Its selection term is macroscopic, not a local solution in growing volume.

Quantitatively: if a target's positive local energy is e_X instead of zero and its support size is m<=n/2, the expectation of the same positive term on the all-zero state and on the all-one state is individually bounded by e_X / w_0 (w_0=w_m at half filling). Thus for a fixed support cap m0, the polarized trial energy is at most target total positive energy times C(n,m0)/C(n/2,m0), tending to 2^m0 in the thermodynamic limit. This is a comparison bound, not a no-go for generic non-frustration-free Hamiltonians or correlated vacua.

The exchange law can preserve an initially fixed half-filled sector but cannot select this exact individual vacuum using only frustration-free strictly local positive terms. The acoustic antialigned variant changes the ground-state class, so the theorem does not exclude it. It sharpens which missing microscopic assumptions the two-clock model actually needs.

Replay filling_parent.py (NumPy, Python fractions). This supplement is separate from the Life 0.221 manuscript to preserve the concurrent build.
