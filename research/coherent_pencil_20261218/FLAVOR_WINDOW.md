# A low-mass branch near 209 degrees and a shared-tensor test

Based on Passes 13005 and 13006 through c71c00af3. Two different models are tested here. All mass sums below are in meV. These calculations use the repository likelihood and running inputs. They do not update the experimental likelihood or include cosmology.

## A qualification to the proposed phase versus mass exclusion

Pass 13005 reported high mass sums at the best points around 180–210 degrees. Its caveat about other solutions matters. We found a different branch within the same two-phase model by starting from the light branch and continuing toward smaller phase. A mass ceiling of 90 does not by itself eliminate the model throughout that interval.

| Version 3 | Phase | Sum | Original joint χ² |
|---|---:|---:|---:|
| Starting unconstrained fit | 236.56 | 64.74 | about 9.5 |
| Target 209 | 209.023 | 67.616 | 12.168 |
| Target 205 | 205.033 | 68.117 | 13.061 |
| Target 200 | 200.035 | 68.774 | 14.399 |
| Target 190 | 190.039 | 70.240 | 17.365 |

These χ² values include the existing experimental phase cost and exclude the artificial targeting and ceiling penalties. They are attained costs, hence upper bounds on profile minima. The ceiling is inactive here. This establishes existence and leaves the statistical interpretation to a full analysis. The 209-degree point differs from the reported best fit by about 2.7 in χ². This does not make all angles equally plausible or establish compatibility with a tighter cosmological limit.

Checks from this directory, using separate Python processes and the repository's analysis dependencies:

1. Run export_frames.py. It initializes the same three charged-lepton frames as the existing pull scan. Run mass_window.py and interior.py with stdout redirected to the same-stem JSON files. The initial penalty scan can fall just outside the target interval. The constrained continuation fixes this. check_interior.py replays every interior point through the original observable routine. At 209 degrees the fixed-frame version 3 solution gives 67.94 and χ² 4.41 on the four neutrino observables.
2. Run joint_window.py with argument 3 and then 12. The script uses the Pass 13005 joint residual with quark and lepton parameters released and starts at the recorded two-phase solution. It records parameters, residuals, evaluations and realized phases. Version 12 is substantially costlier on this path. The existing local optimizer is used, without a global optimality claim.
3. Run ivp_window.py for both versions. The older event-based checker predates the nonzero GBL correction. The script inserts that term in memory, with opposite signs in Majorana and charged sectors, and leaves the repository checker unchanged. At the 209-degree point the independent integrator gives 67.95 and χ² 13.92 before refitting. The scale residual makes even sub-meV differences relevant.
4. Run direct_refit.py 3. Optimizing with the independent integrator itself yields (209.023°, 67.621, 12.1755) and (205.033°, 68.121, 13.0674). These two refits are the most useful reproducibility checks.

The replay scripts extract definitions from specific upstream scripts before their top-level scans. Recheck the source markers and conventions if those scripts change.

## A basis-independent quark criterion

Consider the common real symmetric S and imaginary antisymmetric iA ansatz for the two heavy Hermitian matrices, following the [Chang–Keung construction](https://arxiv.org/abs/hep-ph/0312139) used by Pass 13006. The following criterion applies to the continuous family with unrestricted real coefficients, at fixed signed spectra. Remove the traces and orthonormalize their real span in the trace metric to X,Y. For a two-dimensional span define

$$Z=X^2+Y^2,\quad r=\mathrm{tr}(XZ),\quad s=\mathrm{tr}(YZ),\qquad B=sX-rY.$$

When B is nonzero, the common form exists up to simultaneous unitary basis change exactly when **det B vanishes**. The zero test is invariant under a change of orthonormal frame. It also uses only cubic trace data, since the determinant of a traceless three-by-three matrix is a third of its cubic trace.

Necessity follows by choosing the normalized symmetric and imaginary axes. Their squares are real symmetric, so Z is trace-orthogonal to the imaginary direction. That direction has eigenvalues b,0,−b. Conversely normalize B and choose its orthogonal partner S in the plane. Then tr(BS)=tr(BS²)=0 by construction and det B=0. In a basis diagonalizing B in order +,0,−, S has equal endpoint diagonal entries and equal magnitudes of its two couplings to the middle. Complex conjugation followed by exchanging the endpoints and a suitable relative phase between endpoints and middle fixes S and reverses B. The endpoint phases are equal, so this antiunitary squares to one. In its real basis S is real and B purely imaginary. When r=s=0, a zero of the odd cubic on the unit circle always exists and the same proof applies. A one-dimensional traceless span is simultaneously diagonalizable.

inverse_tensor.py checks the actual fitted matrices, 80 common unitary changes of basis and 80 changes of the down matrix alone. The normalized determinant is about 5e-17 at the fit on Windows. This is a consistency check, not a new fit significance. The test has to be applied separately for allowed mass signs and heavy-to-light conversions.

## The suggested lepton extension works algebraically, with a cost

At the Pass 13006 best quark point define P=aaᵀ for normalized a. Use

$$M=bI+cS+dP+eS^2+f(SP+PS).$$

For each of the eight published charged-lepton frames solve for real orthogonal O reproducing the three target mixing angles. For fixed O the three off-diagonal entries of the rotated M give homogeneous linear equations in four coefficients. A null vector is guaranteed. Adding bI adjusts the signed eigenvalues without changing O. Solve the mass-squared splitting ratio for b by a linear equation in the direct model and a polynomial after clearing denominators in the inverse model. Rediagonalize every accepted matrix and reject incorrect ordering or splitting. Overall scale is fixed by the atmospheric splitting.

Run inverse_tensor.py and redirect stdout to inverse_tensor.json. Both machines found 112 parameter solutions across six frames using 100 rotation starts per frame. The other two yielded none in that search. Counts include discrete solutions and do not establish exhaustiveness or independent predictions. One direct example in zero-based frame 2 gives δ=207.720°, sum 65.594 and effective Majorana mass 1.312. Its signed masses are (5.137, −10.064, 50.392). The three angles and splitting ratio were used as inputs. The phase was not.

Every returned solution has a ratio above 5800 of summed individual Frobenius norms to the norm of their sum in the stated monomial basis. This is a basis-dependent cancellation diagnostic. The example is about 13100. Replacing S² by an orthogonalized polynomial changes this metric. The present result is an algebraic repair with an additional coefficient, not evidence of natural parameter sizes or an improved global likelihood.
