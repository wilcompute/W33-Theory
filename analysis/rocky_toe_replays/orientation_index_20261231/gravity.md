# Two independent gravity tests

## Overlapping nonlinear refinements

regge.py uses a Euclidean four-simplex with vertices 0 through 4. Insert vertex 5 and cone each facet to it. Refine the child 12345 again with vertex 6. Nine simplices share ten internal edges including 56. Vary independent squared lengths. The Regge action is sum of triangle area times deficit, using pi rather than 2 pi for the initial angle at boundary triangles. Inverse Gram matrices give the dihedral angles. The Schlaefli identity reduces the first variation to deficits times area derivatives.

Flat internal placements preserve the boundary action exactly by angle addition. Moving both centers yields eight tangent directions. The gradient vanishes along the entire embedded family, so its tangent space is in the Hessian kernel. Four samples have numerical rank two in the ten-dimensional internal length space. These two remaining singular directions do not establish two propagating graviton polarizations.

Move the independent squared length 56 by .0002 with the others fixed. The new deficits and gradient are nonzero. Then make the coarse complex curved by shifting squared length 15 by .002. Reinsert 6 at the metric barycenter of simplex 12345 using distances computed from that simplex alone. This preserves the coarse action and gradient even at nonzero coarse deficit. New internal triangles are flat inside the refined simplex, and old dihedral contributions add to their old values. This is a nonlinear local refinement identity with external curvature. It does not prove independent shifts of a vertex carrying curvature.

Regge rows give boundary action, flat maximum internal deficit, first three Hessian singular values, norm of Hessian times the embedding Jacobian, perturbed 56 maximum deficit, action change, gradient norm, curved coarse maximum deficit, fine minus coarse action and gradient error norm. Hessians use Richardson extrapolation of central differences. Compare [Bahr and Dittrich on broken discrete symmetries](https://arxiv.org/abs/0909.5688). The Regge action is supplied here. A derivation of its dynamics from exchanges remains open.

## Relative action from positive probabilities

The earlier [one-form test](../action_response_20261231/gravity.md) posited a determinant ratio. Here is a finite local realization. Let a substochastic walk P of spectral radius below one carry one of two sets of real d-dimensional contraction matrices A_ij,B_ij. Write K_L for the block matrix P_ij L_ij. Use a Poisson stream of rooted length-k attempts of intensity d/k per starting vertex, truncated first at finite k. Keep closed paths. For holonomy U_L, mark a return with probability

    p_L=(1+tr(U_L)/d)/2.

This lies in [0,1] even when the trace is negative. It is obtained by selecting a uniform coordinate and using its diagonal matrix element as a binary interference contrast. Contractions can be embedded in larger unitary evolutions with fresh loss registers. A classical simulation can also compute this bounded mark directly.

Thinning gives mean marked counts mu_L. In the difference, the common baseline cancels. The k-th contribution to mu_B-mu_A is tr(K_B^k-K_A^k)/(2k). Consequently

    Gamma = mu_B-mu_A = (log det(I-K_A)-log det(I-K_B))/2
    Prob(no B marks)/Prob(no A marks) = exp(-Gamma).

The factor one half is the binary readout normalization with d attempts and the 1/k loop weight. A finite experiment requires a cutoff or summable proposal for attempts. For a strict row contraction, the accepted closed rates converge. The graph example explicitly enumerates every rooted loop through length eight on three sites, including negative traces and noncommuting rotations. The two determinant traces and path sums agree at each tested order. The final truncation difference is about 0.0002155.

This converts a signed relative determinant into a ratio of positive event probabilities. Swapping which outcome is regarded as the vacuum inverts the ratio. Nothing here forces the choice of numerator, attempt intensity, Ricci potential or a gravitational ultraviolet scale. Applying the earlier curvature coefficient requires the actual heat kernels to admit the stated walk and contraction realization. No continuum convergence is claimed. For background on transport and loops see [Kassel and Levy](https://arxiv.org/abs/1607.05201).
