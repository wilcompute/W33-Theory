# Generic light-sector silence and missing flavor spurion

Pass 13199 (35dca1ef) found zero all-light fourth-order QQQL in all 1114 sampled aligned cases. Here we replace that sampling by rational-function identities on the generic aligned two-zero branch, not every rank-one model. We also test a Higgs-preserving modulus as a flavor source and soft dressing.

## 1. Generic algebraic certificate

Use sh=1,a=h=2 and slice variables a,b,c,d of weights 1,2,3,4. Drop A13[a²] and f0[a²d]. The five cubics are

    f1=Aab²+Bbd²+Cc²d
    f2=−Aa²b+Rad²+Ebcd+Fc³
    f3=Gacd+Hb²d−Fbc²
    f4=−(B+R)abd−(C+G)ac²−(E+H)b²c
    f0=Jabc+Kb³+Lcd².

The linear syzygy is built in. Assume the physical branch's one-dimensional Higgs outputs, absent triplets, nonzero pure quintic powers. Previous exact Higgs supports (moving_blank_20270101/proton.md) show that heavy Q=a³, u=a²d, e=a²c. Light basis representatives Q=(b²d,bc²), u=(b³,cd²), e=(bd²,c²d) follow by eliminating acd, abc, ab² with f3,f0,f1, respectively, on G,J,A≠0. Antisymmetry in outer arguments means only two polarized differences per all-light triple need checking.

Diagonal variable rescalings x_i→t_i x_i and generator rescalings f_i→h t_i f_i(tx), f0→j f0(tx) preserve syzygy and vanishing. The five exponent rows for A,B,C,E,J on (t_a,t_b,t_c,t_d,h,j) are (2,2,0,0,1,0),(1,1,0,2,1,0),(1,0,2,1,1,0),(0,2,1,1,1,0),(1,1,1,0,0,1), rank five. The torus map is surjective over C on nonzero coefficients (Smith form, roots exist), so normalize these five to one and compute over Q(R,F,G,H,K,L). This covers an open dense subset, not coefficient-degenerate cases.

Degree six weight-one pair matrix has 17 monomials, 20 cubic relation columns and exact rank16. The four-dimensional lift kernel is exactly two Koszul syzygies (f1,f0),(f2,f4) and g times ad and bc; direct checks establish independent kernel. Adding the quintic column gives rank17 by triplet absence, leaving the same four ambiguities. Their products with the third cubic are boundaries. Thus our particular lifts are legitimate.

For each of four outer/middle light pairs in each operator, solve f·β=ij using cubic columns alone. For QQQ and ueu use the 84-coordinate degree-six BCC quotient of 51 Koszul/g columns (no quintic needed). Directly multiply the resulting rational-function witnesses into the original matrix, checking every entry. Boundary ranks are 40 and 39 respectively. Both independent polarized expressions β(i,j)k−β(k,j)i reduce to zero in each case. This proves all-light QQQL and all-light uude vanish identically on the generic two-zero branch. Other aligned patterns and exceptional denominator-zero loci remain open. The generator does not sample a field: it operates in a rational function field and verifies the equations directly. Optional --full writes every exact witness.

Exactly ONE heavy outer Q is sufficient for a generically nonzero component. The earlier Φ detector (moving_blank_20270101/proton.md) annihilates terms with a light outer multiplier. For β(light,light) a³−β(a³,light) light, only the first term matters. Normalize U=L_detector=1, λ0(a⁴c²)=−(1+R)/(1+G), λ0(a³d³)=1/R. All four resulting Φ evaluations are nonzero rational functions. At R,F,G,H,K,L=(2,3,4,5,6,7) their values are −2/3403, −190/3403, −190/3403, 298/10209 (algebraic evaluation only, not a new spectrum assertion at this assignment). This sharpens the prior heavy witness to exactly one heavy outer factor. Still not a normalized physical proton operator or lifetime.

## 2. Missing soft trilinear directions

At the actual aligned rational seed from 02f92615 proton.json, differentiate both Higgs functional equations A_c λ_c=0 in all equivariant skew-quadratic, free cubic and invariant quintic coefficients, fixing each λ normalization. The two-zero tangent has 26 dimensions, released-zero Higgs-preserving tangent 27. For ALL 27 tangent directions the double-null projected derivative of each tree matrix is ZERO for up, down AND lepton. The joined up/down heavy alignment has zero rank-changing derivative as well. Neutrino derivative span dimension one if zeros released and zero if fixed. Double-null projection annihilates normalization and changing family basis terms proportional to Y. Ordinary F-term sources differentiating Y along Higgs-preserving moduli cannot supply arbitrary light-light A-matrices at this seed. Light-heavy derivatives are not generally zero. Additional SUSY breaking fields, normal directions off Higgs locus retaining massive modes, independent Kähler operators and higher orders remain open. This extends prior up-only audit to charged sectors.

## 3. Physical dressing bypasses holomorphic silence

CKM fixes only relative left rotation: Yu=U diag(mu,mc,mt), Yd=U C diag(md,ms,mb) reproduce exactly the same singular masses and CKM C for any common U, with varying absolute overlap to original heavy Q. Thus measured small Vcb by itself does not bound the heavy component relevant to the ultraviolet tensor.

Moreover a dimension-five superpotential operator has scalar lines which can carry the heavy index. In a real two-state soft mixing model with squared eigenmasses x,y and spectator/gaugino squared masses b,c, its heavy→light gaugino dressing kernel is sinθcosθ[I(x,b,c)−I(y,b,c)], I(a,b,c)=integral_0^∞ t dt/((t+a)(t+b)(t+c)). I is strictly decreasing in x; the kernel is nonzero for nondegenerate partners and nontrivial mixing even with fermionic CKM=I. This is an individual diagram kernel, not a proof against all contraction/phase cancellations. Twelve integrations confirm. It invalidates automatic CKM-only suppression, precisely when radiative flavor calls for soft flavor.

Near degenerate dimensionless masses 1±δ, spectator/gaugino=1, offdiagonal propagator expands as sin(2θ)δ/(t+1)^2+O(δ³). Thus dressing first order sin(2θ)δ/6, heavy-mediated radiative LR light mass kernel second order sin(2θ_L)sin(2θ_R)δ_Lδ_R/12 (before external coupling and mass prefactors). Numerical integrations confirm. Established literature: general sfermion mixings in proton decay https://arxiv.org/abs/hep-ph/0204311 ; radiative soft-threshold flavor https://arxiv.org/abs/hep-ph/0404068.

## 4. Alternative light chirality source, with vacuum caveat

Direct light-light nonholomorphic soft trilinear H_u† L e^c is SM and B−L allowed and could bypass heavy-light propagation (not derived from bundle). Using Pass13199 alpha conventions and degenerate small-insertion loop, m_f≈K_f (T/M) v_H/2. At tanβ50 the muon target .103 GeV requires holomorphic T/M≈70.9, but wrong-Higgs VEV only ≈1.42. This known class of soft mass mechanism (primary https://arxiv.org/abs/hep-ph/9902443) has a sharp vacuum requirement here: choose H_u=(0,r), L=(0,r), H_d=(√2r,0), e^c=r. Every SU2,Y,B−L D-term vanishes; the wrong-Higgs cubic nonzero. At tree neutrino-silent point and light lepton directions no tree Yukawa F quartic stabilizes it; μ only contributes quadratic. A standalone nonzero cubic is unbounded on this ray in the simple renormalizable comparator absent further interactions. Equal positive quadratic masses give V=5 M²r²−2Cr³+λr⁴, requiring λ≥C²/(5M²)≈.402 for absolute nonnegativity along the displayed ray. Other soft terms and metastability need actual calculation; no physical vacuum or coefficient source claimed.

Replay python light.py, python spurion.py, python soft.py (SymPy NumPy SciPy), all pass. Source_aligned.json snapshots only the prior rational polynomial for tangent audit, with provenance. No push or full repository CI, lifetime, physical mass fit or stabilized flavor prediction.
