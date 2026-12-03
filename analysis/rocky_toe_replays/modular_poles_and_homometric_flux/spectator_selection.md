# Quadratic spectator-defect cut, sign-sensitive and volume uniform

For H = sum_v(H_m+H_sel) + g sum_e V_e(Z_e) − h sum_e X_e, set W_e=V_e−2I/3. This certificate concerns the selector without spectator-Casimir-mixing perturbation. Link W has min −8/3 and max 4/3. Accordingly the lower-energy cost bound for +gW uses b=(8/3)max(g,0)+(4/3)max(−g,0), NOT the reverse (which applies to −gW). Let H_m=C2/3 and P project to all its SU3 singlets in the chosen conserved block, including P=0 if absent. Triality zero ensures H_m≥I−P.

At either endpoint and either link orientation, PWP=0 and ||(I−P)WP||² ≤20/9. To derive this, write W=2Σ_{a,s}t_{v,s}^a t_{w,s}^a up to controlled permutation of neighbor slots. On the central singlet space Pt_s^a t_t^bP=δ_ab T_st where T_ss=1/6, while T_01=(t0·t1)/8 has eigenvalues 1/24 and −1/12 in active 6 and anti-3. Thus PW²P=16/9+(t0·t1)_v(t0·t1)_w, with both factors in {1/3,−2/3}, giving ≤20/9. This also works with spectator multiplicities, since the local invariant bilinear is operator-valued only on the singlet multiplicity space.

Consequently (H_m)_v/4+gW_e≥−λ(g)I, via the 2×2 lower scalar quadratic form with diagonal 0 and d=1/4−b, off-diagonal −|g|√(20/9). Here
λ(g)=(sqrt(d²+(80/9)g²)−d)/2.
If P=0 only the lower right entry is needed and gives the same bound.

Cut every bond incident to wrong sites S and every penalty Γ(1−G_v)/2 centered in S, retaining electric flips on all links; assign each cut bond to one wrong endpoint. At most four copies of (H_m)_v/4 are charged at a site. A missing assigned bond consumes no budget; unused H_m is nonnegative. Bad-sector energy at least E_core+(Δ_sel−4λ)|S|. Appending product selected onsite singlets to a core ground gives a trial in the all-good spectator sector, with every restored centered bond expectation zero (even with core/link entanglement and controlled W), and restored Gauss penalties ≤Γ|S|. Hence for the unrestricted Gauss-penalized Hamiltonian
E_bad−E_good ≥ (Δ_sel−4λ−Γ)|S|,
uniform in h and volume. For κ=K=1, Δ_sel=1, Γ=J=5g⁴/64, first zero positive g≈.1306224728441 and negative magnitude ≈.173738515672. Exact certified window: −1/6≤g≤1/8. Use target λ*=6/25; d and g² bound on each sign interval by endpoint. Verify (20/9)g²≤λ*(λ*+d), with λ*+d>0, at each endpoint. Γ≤5/(64·6⁴), gives margin ≥1/25−5/82944>.0399 per defect.

Important scope: this compares global minima of spectator blocks in the Gauss-penalized Hilbert space. It excludes wrong spectators from global ground and low states of that Hamiltonian in the enlarged interval; by itself it does NOT prove that its ground is Gauss physical at these larger g or a four-state band remains there. The previous full stability gate guarantees Gauss physical and four-state only in its own much smaller g, h/J window. Independent matter mixing ηg(P02+P12) destroys exact spectator blocks, so the cut proof does not apply to it; retain previous perturbative forest argument there.

Minimal floating replay:
const margin=(g,h=0)=>{const b=(8/3)*Math.max(g,0)+(4/3)*Math.max(-g,0),d=.25-b;return 1-2*(Math.sqrt(d*d+80*g*g/9)-d)-5*g**4/64;};
for(const sign of [1,-1]){let a=0,b=.25;for(let i=0;i<60;i++){const m=(a+b)/2;if(margin(sign*m)>0)a=m;else b=m;}console.log(sign,a,margin(sign*a));}

