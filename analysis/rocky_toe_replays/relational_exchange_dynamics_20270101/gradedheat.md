# Graded heat exchange: what may cancel vacuum energy while retaining Einstein response?

Reconciles incoming Pass 13178 (f13bab323): heat exchanges W=e^{-tL}
give log det'(1-W), whose scalar leading terms are -zeta(3)V/(16 pi^2 t^2)
and -integral R/(576t). Earlier repo
analysis/2026-12-10_toe_supertrace_defect_flux/README.md,
analysis/TOE_20261213_BALANCED_METRIC_INDUCED_CURVATURE.md and
analysis/explore_pass12821_sakharov.py already derive the standard
a0/a1 cancellation of free graded field content in the proper-time
regulator. The new calculation applies those field weights to the
specific heat-*exchange determinant*, explicitly evaluates its
sphere spectra, and derives its mass-splitting and residual log law.
Classical induced gravity is not a new theory; we use the identities
as tests of the native exchange proposal.

Use F_t(L)=Tr' log(1-e^{-tL}), with only exact zero eigenvalues removed.
For a positive Euclidean operator with heat coefficients a0,a1,
the corresponding leading terms are -zeta(3)a0/t^2-zeta(2)a1/t.
Use signed effective action one-half of the boson determinants minus
one-half of the Weyl squared determinant, the latter half the Dirac
squared trace in parity-even sector. Maxwell is the gauge-fixed
one-form determinant minus twice the scalar ghost trace. These are
supplied choices of measure and statistics.
The curvature heat coefficients in units R/(16 pi^2) are:
scalar 1/6-xi, Weyl -1/6 before the signed determinant weight,
Maxwell -2/3 (including ghosts). Thus:
* complex scalar + Weyl, minimal coupling: volume cancels, curvature
  action -integral R/(384t);
* Maxwell + Weyl: volume cancels, curvature action +integral R/(384t);
* conformal complex scalar + Weyl: -integral R/(1152t).
The same leading cancellation alone does not fix the sign of gravity.

On S^4 of unit radius, exact scalar, coexact one-form and squared
Weyl spectra are n(n+3) (n>=1), (n+1)(n+2) (n>=1), (n+2)^2 (n>=0),
with multiplicities (n+1)(n+2)(2n+3)/6, n(n+3)(2n+3)/2,
4(n+1)(n+2)(n+3)/6 respectively. Evaluate the eigenvalue sum
directly at ten times, not the expansion. With t=.0001 the
values t*action for minimal chiral, vector, conformal chiral are
approximately -.821748, +.821824, -.274101, limits -.822467,
+.822467, -.274156. Radius and operator spectra supplied.
The combined minimal chiral and vector content also cancels the
Einstein term but not the full curved energy. With the stated
zero-mode convention, the combined constant heat coefficient is
-1/12 (scalar prime -61/90, Maxwell 59/45, Weyl 11/180, weighted
1,1/2,-1 respectively), hence action = (1/12) log(1/t)+O(1).
Measured slope between t=.0002 and .0001 is close to 1/12.

## Mass mismatch reintroduces the cosmological term

Flat infinite-volume log determinant density for a real mode of
mass squared M is -Li_3(exp(-tM))/(16 pi^2 t^2). Equal boson and
fermion spectra cancel at every t (not merely leading divergence).
For a complex scalar/Weyl pair with the same flat kinetic operator
but squared masses M_S,M_F, the action density is
-[Li_3(e^{-tM_S})-Li_3(e^{-tM_F})]/(16 pi^2 t^2).
As t->0 this is (M_S-M_F)/(96t)+o(1/t). With the minimal
chiral Einstein coefficient 1/(384t), in the Euclidean convention
-c(R-2 Lambda) it gives Lambda -> 2(M_S-M_F).
Twelve direct polylog checks confirm. A unit imbalance in squared
mass still yields a quantity of the same order as that imbalance,
not a protected tiny cosmological scale. This is a free determinant
comparison, not observable cosmological Lambda; arbitrary bare
counterterms, full mass-generation dynamics, interactions and
the Wick rotation remain unspecified.

The heat semigroup itself is only defined here on positive elliptic
Euclidean operators; the signed Lorentzian kinetic operator is not
positive and its unrestricted heat trace does not converge.
Thus the parallel result does not directly define a real-time
exchange evolution. The spin-one/spinor common phases in clockcal
provide a new motivation to ask whether a *graded* clock rule enforces
matching; no physical supersymmetry or regulator is derived.

Sources: D. Vassilevich, heat kernel coefficients,
https://arxiv.org/abs/hep-th/0306138 ; Camporesi and Higuchi sphere
spinor spectrum, https://arxiv.org/abs/gr-qc/9505009 ; Ikeda and
Taniguchi sphere form spectra, https://doi.org/10.18910/6956 .
