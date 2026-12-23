# Regular-family mass and mixing: exact two-parameter normal form, CP and intrinsic F-flat alignment (dec23ak)

Latest independent Pass13112 reports that its fibre-theta construction cannot reproduce both large hierarchy steps (0/50,400 sampled Weyl-propagator Higgs directions near required pair), finds a conditional light Higgs pair at 3-torsion, but still has down partners and selection-rule obstructions. Here extends the actual mirror-free quintic C5 monad from dec23aj, not the alternative parity surface. Previous pass proves a regular bundle point t=lambda=0, cubic rank-one Higgs contraction, physical mass hierarchy (1,|t|,|t|²) without knowing kinetic entries. We now solve independent up/down alignments exactly at the algebraic level and derive analytic physical mixing diagnostics.

## 1. Exact normal form from three residue terms

For small nonzero t, let l_a,l_b,l_c denote the previous normalized evaluation covectors on the regular family basis q0,q1,q3. l_a,b converge to same l; their difference is simple in t; l_c independent. Cubic is sum c_i l_i³, with c_a=κ/t+O(1), c_b=-κ/t+O(1), c_c=γ+O(t), κγ nonzero. Define analytic independent covectors
 L=(l_a+l_b)/2, D=(l_a-l_b)/(2t), Y=l_c.
For any independent finite complex alignment parameters A,B, select unique Higgs direction H(t;A,B) by
 c_a l_a(H)=A+1, c_b l_b(H)=1-A, c_c l_c(H)=t B.
This solves an invertible 3x3 system for t≠0. Its inverse in L,D,Y is analytic at zero since individual l_a(H),l_b(H)=O(t), and their difference is O(t). More explicitly L(H)=t A/κ+O(t²), D(H)=1/κ+O(t), Y(H)=t B/γ+O(t²). Thus all these Higgs directions converge to same nonzero intrinsic nilpotent line (up to scale), not different order-one family displacements. Independent A_u,B_u and A_d,B_d are precisely O(t) differences in family alignment.

The resulting mass matrix is exactly
 M(A,B)=2LL^T +2t A(LD^T+DL^T)+2t² DD^T+t B YY^T.
No approximation or arbitrary change of cubic: this is reparametrization of actual monad residue contractions. Determinant exactly 4 t³ B (1-A²) det[L D Y]^2. Hence rank defects A=±1 or B=0 are exact for all nonzero regular t. The two A branches respectively eliminate one of the two split exceptional residue directions. A fixed natural Higgs from dec23aj is a particular analytic A(t),B(t).

## 2. Physical normalization and simultaneous leading mixing laws

At t=0 the compact HYM metric is smooth positive; moreover real monad and Fermat coefficients imply conjugation symmetry and a real Gram matrix in real holomorphic basis by uniqueness of determinant-normalized HYM and harmonic projection. For small real or complex t, choose a common smooth physical frame, and adapt it at each t to L and Y_perp (common across sectors under the unbroken E6 kinetic metric). At t=0 write in ordered light,middle,heavy real orthonormal coordinates
 L=l e3, Y=y2 e2+y3 e3, D=d1 e1+d2 e2+d3 e3
with l,y2,d1 nonzero, choose signs positive. All these constants are actual but not calculated HYM quantities. Smooth common changes away from zero do not change leading sector-difference formulas. Physical Higgs unit normalization and VEV scales multiply each matrix by a finite positive overall factor, irrelevant to intra-sector ratios and mixing. Gauge-breaking effects which yield different left or right field metrics are not included in this common E6 control.

Set B nonzero and A not ±1. Heavy singular value tends 2l². Removing heavy Takagi block via unitary congruence gives light symmetric block at leading orders
 S = t B Y_perp Y_perp^T
 + t² [2 D_perp D_perp^T -
 (2 A l D_perp+B y3 Y_perp)(2 A l D_perp+B y3 Y_perp)^T/(2l²)]
 + common smooth-frame corrections.
Thus masses (light to heavy) in each sector satisfy
 m1=2|t|² |1-A²| d1²+O(|t|³),
 m2=|t| |B| y2²+O(|t|²),
 m3=2l²+O(|t|).
The m1 expression can alternatively be derived from exact determinant and m2,m3. Normalized masses include the overall VEV factor noted above. At t=0 both light singular vectors have same limiting canonical frame for both sectors (assuming fixed nonzero B), so no forced large mixing.

Define Δ as down minus up and f=(1-A²)/B. With standard harmless phases chosen so left singular eigenvectors approach real coordinate axes, the leading CKM off-diagonal amplitudes, V=U_u^†U_d, are
 V13=t C13+O(|t|²), C13=(d1/l)ΔA;
 V23=t C23+O(|t|²), C23=(d2/l)ΔA+(y2 y3/(2l²))ΔB;
 V12=t C12+O(|t|²), C12=(2d1d2/y2²)Δf-(y3 d1/(l y2))ΔA.
Equivalently C12+(y3/y2)C13=(2d1d2/y2²)Δf and C23-(d2/d1)C13=(y2 y3/(2l²))ΔB. Heavy-left rotation follows from M M^† off-diagonal element divided by heavy eigenvalue squared. Light-left rotation follows from S12/S22 after removing heavy. Shared analytic frame corrections cancel in the difference. All are physically meaningful conditional mixing coefficients, not claims of known actual HYM numbers. For complex t the leading formulas still hold in a smooth common physical frame; limiting HYM constants real, common-frame variation cancels at first order.

Jarlskog rephasing invariant J=Im(V12 V23 V13* V22*) therefore is
 J=|t|² Im[t C12 C23 C13*]+O(|t|⁴).
If A_f,B_f,t all real, exact CP is zero by complex conjugation symmetry. If complex alignments generic, J is nonzero of cubic degree. Even with *real* alignments, a single complex regular modulus supplies CP: J/|t|³ -> C12 C23 C13 sin(arg t), assuming the product nonzero. No geometric CP-breaking vacuum selection is shown.

## 3. Alignment is intrinsic at the regular nilpotent point, but not fully dynamical

At t=0, cubic in independent coordinates l=L(0), d=2D(0), y=Y(0) is β l³+3κ l² d+γ y³. Its family gradient is zero iff l=y=0; differentiate in d, then y; both coefficients nonzero. Therefore its unique nonzero projective family F-flat direction is the radical/nilpotent rank-one Higgs line found previously. This is native algebraic alignment, not fitting a generic cubic direction. If all E6 matter VEVs share that family line, the full family cubic F-terms vanish at tree level even for gauge VEVs with nontrivial cubic derivative. However D-flatness is independent; previous exact restriction to only standard SM singlets in the three 27s gave positive U1_psi charges and no nonzero D-flat direction. Also if the supplied gauge VEV by itself has zero gradient of the E6 cubic (rank-one Jordan element), family alignment is not uniquely forced by F-flatness. Mixed gauge directions, higher operators and supersymmetry breaking can change the selection.

For t≠0 all three evaluation covectors independent, c_i nonzero; family gradient C(H,H,.)=0 iff H=0. For the analytic selected neighborhood H(A,B), the residue expressions give
 C(H,H,.)=(4A/κ)t l+O(t²).
This follows by plugging c_a l_a(H)=A+1 and c_b l_b(H)=1-A; leading contributions t[(A+1)²-(1-A)²]/κ l. Thus minimizing just this family gradient energy in a fixed nonzero amplitude family would favor A→0 to leading order, in both independent sectors. That would suppress leading Vub, rather than generate distinct A_u,A_d automatically. The positive outcome is unique intrinsic alignment at zero; the obstruction is that its minimal F-term continuation cannot itself explain flavor-dependent splitting/CP. Need solve coupled gauge D/F system or supply additional physical interactions.

Exact rank-deficient branches A=±1 offer another diagnostic: if both sectors choose identical branch, ΔA=0 and Δf=0, so leading V13 and V12 vanish together, while V23 can survive ΔB. If both lie near same branch, |ΔA| bounded by sum |1-A_f²|/|A_f+s| for sign s=±1; hence approximate strong suppression of both light masses via same exact branch also suppresses Vub relative to t. Opposite branches yield nonzero order-t Vub even when both light masses vanish, but J is then not a physically meaningful CKM CP observable if degeneracies beyond these assumptions occur. More generally m1 m3/m2² -> (4 l² d1²/y2^4)|1-A²|/|B|², distinguishing a further light mass tuning from hierarchy due t itself. No numerical fit, common-Higgs dynamical theorem, or realistic quark contribution is claimed.

## 4. Executed complex spectral verification

Standalone Node replay tests exact normal-form matrices in a supplied real orthonormal comparator L=(0,0,1.2), D=(.65,.37,-.19), Y=(0,.83,.43), A_u=.2+.4i, A_d=-.65+.15i, B_u=.7-.25i, B_d=.28+.66i. Uses full mass matrices, left singular vectors from Hermitian power/deflated eigenproblem, light mass via determinant, CKM and J. No compact HYM solve is implied.

At t=3e-5, scaled mass triplets [m1/t²,m2/t,m3] converge to [0.956008368,0.512061738,2.88] up; [0.533103930,0.493898542,2.88] down. Predicted leading (C12,C23,C13) = (-.399754-.605908i,-.314131+.035687i,-.460417-.135417i); maximum scaled mixing error 2.39183e-5 at smallest tested t. J/t³ -> -0.0611317443, direct -0.0611317530. Separate complex-modulus run with real A,B and phase t=.7 radians at |t|=3e-5 yields J/|t|³=0.0671754002 against analytic 0.067182682. Both controls establish algebraic possibility, not physical fit or actual HYM metric value.

## Literature and scope

Known Yukawa rank-changing textures: https://arxiv.org/abs/1512.05322. Exact monad polynomial method: https://arxiv.org/abs/0904.2186. Actual physical Yukawa numerical metric and mixing benchmark: https://arxiv.org/abs/2402.01615. Rephasing invariant CP: https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.55.1039. Independent Pass13112's theta/parity mechanism and conditional light Higgs remain relevant but distinct.

No push. Results derive a regular native family singular-value hierarchy and explicit mixing identities with unknown but finite HYM constants. Need actual HYM prefactors, physical Higgs doublets and symmetry breaking, coupled F/D stabilization, CKM fit at same renormalization scale, renormalization group and loop corrections, and CP selection. Not a complete TOE.