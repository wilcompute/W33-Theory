# Complete motion records need not be isotropic: exact ten-outcome covariance, multipole granularity and indistinguishable but differently reversible dynamics

Baseline master 576e50615abb55e0022539b199220321f10a6fc2. Latest substantive parallel Pass13136 reports a 1+1 spin-wave limit (not light-cone support) and spin-turn estimates from synthetic counts; Pass13137 reserved hiding the floor from two rates, spin step and charge phase. The previous single-carrier spin-j spherical-design theorem in this repository required N=d−1 designs for exact trace-preserving positive-boost measurement. The new question is independent of completeness: when does that measurement's **actual carrier channel** hide its orientation at finite update size? This leads to a stricter design theorem, an explicit minimum 10-outcome rule, a finite-rate empirical comparator, and a sharp obstruction to inferring microscopic records even from complete rotationally invariant process tomography. Repository search for spherical 4-design/ten points/cubature/spin channel covariance returned no matching packet, not an exhaustive audit.

Established context: [Delsarte, Goethals and Seidel, Spherical codes and designs](https://doi.org/10.1007/BF03187604); [SU(2)-equivariant quantum channels, Aschieri et al.](https://arxiv.org/abs/2404.04133) (general covariant channels and coherent states); [weighted sphere cubature data](https://www-user.tu-chemnitz.de/~potts/workgroup/graef/quadrature/index.php.en) and [symmetric sphere cubature](https://www.ams.org/mcom/2001-70-233/S0025-5718-00-01198-4/S0025-5718-00-01198-4.pdf) (established area; no claim first discovery of a sphere quadrature). The update-law iff, ten-node application, regular finite-strength multipoles and recovery inequivalence are derived below.

## 1. Doubling of the required design order: completeness is not covariance

Use irreducible spin-j carrier (N=2j=d−1), boost B_n=exp(η J_n) with η>0, J_n spin-j generators and common λ_N=(N+1)^(-1) Σ_{k=0}^N e^{η(N−2k)}. Let fixed positive weighted directions (n_i,w_i), Σw_i=1, K_i=√(w_i/λ_N)B_n. Prior theorem: complete if and only if weighted spherical N-design. The unconditioned quantum channel after ignoring outcome is
  Φ(ρ)=Σ_i K_i ρ K_i†.
Theorem: Φ is SU(2)-covariant, Φ(UρU†)=UΦ(ρ)U† for irreducible spin rotations U, if and only if the direction set is a weighted spherical 2N-design.

Sufficiency: B_n is the symmetric power of cosh(η/2)I+sinh(η/2)n·σ, hence a degree-N matrix polynomial on the direction sphere. The normalized Choi operator J_Φ=(1/d)Σ |K_i〉〉〈〈K_i| has degree ≤2N matrix entries. A 2N-design equals the Haar sphere average, which is explicitly rotation covariant. The construction actually gives the *same channel* for every 2N-design, not just one invariant family.

Necessity: use a spin coherent tester |u〉^{⊗N} (one encoded carrier). For any u∈S²,
  S(u)=〈u_N|Φ(|u_N〉〈u_N|)|u_N〉
      =(1/λ_N) Σ_i w_i [a+b n_i·u]^{2N},
where a=cosh(η/2), b=sinh(η/2)>0. Rotational covariance requires S(u) constant. Expand f(x)=(a+b x)^{2N} into Legendre polynomials. For every l≤2N the coefficient is positive by Rodrigues identity:
  ∫_{−1}^1 f(x)P_l(x)dx = (1/(2^l l!))∫ f^{(l)}(x)(1−x²)^l dx>0.
The addition theorem therefore forces every nonconstant spherical moment through 2N to vanish. This is exactly the weighted 2N-design condition. Only a measured scalar survival function is needed to witness noncovariance in this particular family; proof uses all coherent directions, not a finite sample. Covariance here is ordinary internal SU(2) rotation covariance, not Lorentz covariance of a physical space-time field.

Consequences: antipodal qubit instrument complete but not isotropic; tetra qutrit complete but not isotropic; even cube (3-design) spin1 channel still misses rank4. A qutrit rotationally invariant instrument requires a weighted spherical 4-design. An irreducible ququart covariance needs degree6, so icosa is insufficient despite carrying exact complete filters through d=6. More generally the requirement scales with actual operator degree, not graph counting.

## 2. The exact minimum weighted 4-design is ten outcomes: constructive solution

A weighted degree-four design needs at least nine points since the evaluation Gram of degree≤2 spherical polynomials (dimension 9) is exact. Nine would make the evaluation matrix square orthogonal, with equal weights1/9 from constant diagonal reproducing kernel K2(1)=9 and zero off-diagonal kernel. Here K2(x)=1+3x+5P2(x)=(15x²+6x−3)/2, whose roots are a,b=(-1±√6)/5. The first moment at every vertex requires 1+n_a a+(8−n_a)b=0, i.e. n_a=4+3/(2√6), impossible integer. Thus at least ten.

Ten is attained by a completely explicit unequal-weight rule. Take the two poles (0,0,±1), each weight 1/12. At latitude z=+1/√5 and radius 2/√5 put four square directions at azimuth kπ/2. At z=−1/√5 put four square directions at azimuth π/4+kπ/2. Each of eight ring points weight5/48. Both ring total weights5/12, poles total1/6. Normalization and odd z moments immediate. E z²=(5/6)/5+1/6=1/3 and E z⁴=(5/6)/25+1/6=1/5, correct normalized sphere zonal moments through4. Azimuthal m=1,2,3 components vanish by quarter-turn sums on each ring; the only possible nonzonal m=4 contribution through degree4 is proportional to (1−z²)^2 exp(±4iφ), which cancels between rings because equal radii/weights and π/4 relative twist. Thus all spherical harmonics through4 exact; this proves degree4 for every polynomial, not just Cartesian moment checks. The odd degree5 component z exp(4iφ)(1−z²)^2 does not cancel, so it is not a 5-design.

Therefore the prior d=5 trace-preserving minimum is **exactly 10** positive directional outcomes, and d=3 fully rotation-covariant carrier channel also requires exactly10 in this class. Shape is two offset square rings and two poles, weighted and not assumed regular-faced; no uniqueness claim for the 10-point rule. An icosahedral 12-outcome rule is valid but not minimal for covariance of a qutrit. Prior exact minima d2 complete2, d3 complete4, d4 complete6, d6 complete12 stay valid. Here an actual covariance constraint changes the required number of elementary outcomes.

## 3. Exact rotated survival witnesses and resource cost

For tetra directions (signs with product positive)/√3, choose u along one tetra vertex and −u opposite it. For spin1, expansion of [a+b n·u]^4 gives second moment 1/3, third moment ±2/9, fourth moment 7/27 (same signs). Hence
  Δ_tet=S(u)−S(−u)=16 a b³/(9λ_2)≈(2/9)η³
for small η. No scalar normalizing trick removes this finite directed orientation signal. Replacing tetra by cube (equal mixture tetra+inversion) erases the cubic moment but rank4 remains: survival along body diagonal minus along coordinate axis is 4 b⁴/(27λ_2)≈η⁴/108. The ten-point and icosa designs have zero such signal exactly. At η=.5, tetra contrast .021700984 and cube .000442915, demonstrating two orders of distinct finite orientation visibility. This concerns a supplied ideal spin carrier and tester, not a realized physical ether.

General covariant spin-j channel in this family has full Choi rank d² at any finite η>0: the matrix-space conjugation representation decomposes into irreducible tensor ranks l=0..N exactly once. Each B_z component is nonzero, because its expectation in rotated spin coherent states is (a+b x)^N and the positive Legendre coefficients require all ranks. Uniform orientation Choi average projects each component's nonzero squared norm evenly over that irrep and annihilates cross terms. Thus all d² eigenvalues positive. Directional outcome count differs from minimal pure-environment Stinespring dimension. For spin1 tetra completeness, Choi rank4 established previously; covariance requires ten such outcome directions but Choi rank9. A generic 9-Kraus representation of that covariant channel need not consist of these prescribed normalized boosts.

For spin1 write c=coshη, s=sinhη, A=c−1, a0=(1+2c)/3, Q_n=J_n²−2I/3. Then B_n=a0 I+sJ_n+A Q_n. Hilbert-Schmidt norms squared per component: 3a0²,2s²,2A²/3. Twirled normalized Choi eigenvalues are
  p0=a0²/λ_2 (mult1), p1=2s²/(9λ_2) (mult3), p2=2A²/(45λ_2) (mult5).
These are positive and sum with multiplicities to one, independent of which 4-design generates the channel. At η=.5 p0=.864435219, p1=.0443024311, p2=.000531497606. Covariance thus requires actual rank-2 Kraus sector with nonzero probability, not merely orientation-averaged rank-1 measurements.

## 4. Two spin multipoles reveal finite measurement granularity without rotational anisotropy

Compute exact spin1 operator action using Cartesian vector representation J_n²=I−nn^T, J_n imaginary antisymmetric, B_n=cI−A nn^T+sJ_n. In a 4-design, cross odd terms vanish and E n_i n_j n_k n_l=(δijδkl+δikδjl+δilδjk)/15. Also Σ J_i ρ J_i = tr(ρ) I−ρ^T. Therefore the actual channel, before scalar normalization λ=λ_2=(4c²−1)/3, is
  α ρ+β ρ^T+γ trρ I,
where α=c²−2cA/3+A²/15, β=A²/15−s²/3, γ=A²/15+s²/3. On spin-vector (imaginary antisymmetric) l=1 and quadrupole (symmetric tracefree) l=2 operators, normalized damping eigenvalues are
  λ1=(2c²+2c−1)/(4c²−1),
  λ2=(2c²+6c+7)/[5(4c²−1)].
Here λ1,λ2 denote damping, not λ_N normalization.

General weak design channel, expanding B_n and λ_N, gives
  Φ_η=I−(η²/6)Σ_i [J_i,[J_i,·]]+O(η³),
using zero first and uniform second moment. For finite-dimensional carrier, at fixed quadratic budget T and mesh δ→0, telescoping against exp of generator gives continuous channel exp[−T C_adj/6], since per-step O(η³) sums ≤δT and products contract (any fixed matrix norm can use Hilbert-Schmidt or bounded CPTP norms). Multipole rank l decays exp[−l(l+1)T/6] by angular-momentum Casimir. For exactly covariant 4-design spin1 every finite step has odd terms zero and next correction O(η⁴).

Now exact finite-step inequality: λ1³−λ2 has numerator
  5(2c²+2c−1)³−(2c²+6c+7)(4c²−1)²
   =(c−1)²(8c⁴+40c³+36c²−12)>0 for c>1,
over common denominator 5(4c²−1)³. Thus after any nonzero finite sequence of such covariant strengths, product mode dampings D2<D1³ strictly. Pure continuous spin diffusion gives equality D2=D1³. This is a dimensionless falsifier of the supplied finite update family versus its weak continuum, independent of overall time count. For weak strengths,
  log λ1=−η²/3+7η⁴/36+O(η⁶),
  log λ2=−η²+9η⁴/20+O(η⁶),
so
  log D2−3log D1=−(2/15)Σ_j η_j⁴+O(Σ η_j⁶).
The two damping modes measure a fourth-moment exposure/granularity not visible in just total quadratic budget. At fixed T, equal m strengths, leading difference −2T²/(15m). This is an operational comparator to the parallel two-rate floor issue, not a physical measured intrinsic clock.

One must not infer a unique tick size from these two rates globally. For equal-strength updates, R(η)=log λ2/log λ1=3+(2/5)η²+O(η⁴) near zero, and R(∞)=log(10)/log(2)≈3.321928. At η=2, R≈3.354216>R(∞), so by continuity the ratio is not injective on all strengths. The replay finds η=1.65 and η=4.170663597476981 with matching ratio 3.33459634831372. This is a negative result for clock inference based on the ratio alone, not an exact all-integer step count alias (additional absolute damping may constrain those counts).

## 5. Complete carrier dynamics still cannot identify microscopic record geometry

This is the most direct non-uniqueness result. The weighted ten-point, icosahedral 12-point and dodecahedral 20-point qutrit instruments are all weighted 4-designs (last two 5-designs). Their unconditioned carrier channel Φ is exactly identical at every η; all carrier-only uses or same-memoryless concatenations are therefore operationally indistinguishable. Yet if outcome histories are retained, actual optimal exact reversal differs, even after just two prescribed equal-strength rounds and no adaptive axes. The prior record theorem gives
  P_rec=λ_2^{-2} Σ_ij w_i w_j exp[−2 arcosh x_ij],
  x_ij=cosh²η+sinh²η n_i·n_j=1+sinh²η(1+n_i·n_j).
This follows from spinor g=B_j^spinor B_i^spinor and Tr(g†g)/2; it is the smallest-singular-value recovery sum for all unknown inputs. Mean G-concurrence λ_2^{-2} remains identical. Because reversal payoff is nonpolynomial in pair angle, a low-degree exact design average does not fix it.

In strong limit η→∞, scaled reversal λ_2² P_rec→fair probability of an antipodal outcome pair. On ten-point design only poles are antipodal (each weight1/12), hence 2(1/12)²=1/72. On equal-weight icosa every direction has one opposite: 1/12. Dodeca counterpart 1/20. Therefore icosa/ten optimum reversal ratio tends exactly six even though their full carrier channels coincide at every strength. Finite example η=1: P_rec ten .01153893323, icosa .01702066596, dodeca .01451607584; η=2 ratio 4.71978686; η=5 ratio 5.99998506. Absolute recovery is small at very strong measurement; strong-limit ratio is about an operational distinction, not a high-throughput device. Classical outcome records and postselected inverse Kraus filters are supplied. If records are discarded, no intervention on identical carrier channel reveals which geometry occurred. This makes a precise counterexample to uniqueness of primitive information-update law inferred even from full rotationally invariant reduced dynamics. It does not contradict process tomography with access to the whole record/environment.

## 6. Executed verification and limitations

Standalone novel.mjs dependency-free. Main V8 verifier and two-step continuation separately executed; integrated wrapper saved and frozen JSON stores all parts. 
- 35 Cartesian monomials through4 for the ten-node rule residual 1.11e−16, max degree5 failure .02981424.
- 69 complete complex matrix channels through d=6 for antipodal, tetra, octa, cube, ten, icosa and dodeca, each tested against three rotated full normalized Choi matrices (207 comparisons). TP max1.33e−15, predicted-covariance residual2.22e−16, predicted anisotropic min audited residual 2.075e−8.
- Seven strengths with actual coherent-state/Kraus survival contrasts, matching analytic tetra cubic/cube quartic/ten zero. 
- 11 strengths and two covariant designs, all vector/quadrupole eigenoperator and Choi tensor-sector identities residual ≤8.9e−16 and5.6e−16. 24 finite-budget sequences through4096 steps; at T=1,m4096 logcontrast −.00003254192869 vs leading −.00003255208333. Retained ratio ambiguity numerical comparator.
- 8 strengths, three equivalent instruments, all weighted two-step pair angles (100+144+400 per strength = 5,152 pair cases). Full complex Choi equality independently tested for η≤8 residual≤2.8e−16; actual spinor product trace check for η≤5 relative residual≤1.51e−14 (large-η arcosh uses stable identity x=1+sinh²η(1+dot)), antipodal counts exact. At η=8 reversal ratio5.999999999908. 
- This is restricted to supplied irreducible spin carrier and efficient common-strength positive-boost instrument, not arbitrary channels, dynamical space-time, lab confirmation, or a TOE solution. The exact mathematical advance separates three resource requirements (complete records, rotationally invariant reduced evolution, and retained reversible information), closes a minimum quadrature gap, and shows which finite observable can distinguish the comparator's clock granularity. No repository-wide CI/hardware tested.
