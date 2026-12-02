# Microscopic FCC energy current and exact normal hard-scattering obstruction

This is the fixed FCC oscillator/link control, not W33-derived propagating matter or a computation of its full emergent metric response. Use H=Σ_x(π_x²+m²φ_x²)/2+κ/2 Σ_{x,a}(φ_{x+a}−φ_x)²+λ Σ_x φ_x⁴/4!, with six positive bond directions (1,±1,0),(1,0,±1),(0,1,±1). Fourier gives E²=m²+4κ(3−c_x c_y−c_x c_z−c_y c_z), c_i=cos p_i. Direct Hamilton equations with half bond energy assigned to each endpoint give outgoing energy current j_(x→y)=−κ(π_x+π_y)(φ_y−φ_x)/2 (use symmetric operator product in quantum theory). The onsite force cancels in the local energy continuity equation, so it adds no contribution to this bond operator. This yields an explicit mixed stress three-point vertex for the geometric hypothesis that a shift couples to energy transport. A free dispersion at one background by itself does not specify all spatial stress or spatial metric derivatives.

Finite momentum form factor between one-particle p and p': E=E(p), E'=E(p'), q=p−p', s_a=sin(p·a/2), t_a=sin(p'·a/2), c_a=cos(p·a/2), c'_a=cos(p'·a/2). Density ε=[EE'+m²+4κΣ_a cos(q·a/2)s_a t_a]/[2√EE']; midpoint current j_a=κ[E'c'_a s_a+E c_a t_a]/√EE'. This satisfies the lattice energy identity (E−E') ε=Σ_a 2sin(q·a/2)j_a. In the forward limit integrated vector Q_i=Σ_a a_i j_a=E∂_i E. Standard stress improvements that are spatial divergences or time derivatives of local operators do not change the forward one-particle form factor at q=0, E=E'.

Exact normal hard witness: incoming ((a,0,z),(0,a,0)); outgoing ((0,a,z),(a,0,0)). Same pairwise energies by x↔y symmetry and exactly equal total momentum (no reciprocal transfer). Yet Q_out−Q_in=2κ sin(a)(1−cos z)(1,−1,0); at a=z=π/3 each nonzero component is ±κ√3/2. At arbitrarily small a,z it is κaz²+O((|a|+|z|)^5). Nonzero onsite λφ⁴ Born amplitude. For candidate standard leading helicity-two factorization with hard conserved charge Q, take soft direction z and transverse shift parameter ξ∝x−y; longitudinal replacement divided by the external soft scalar pole yields a nonzero O(q⁰) defect. Analytic contact insertions or gapped corrections contract to O(q), not a repair. A lattice reciprocal-momentum modulo class is conserved but is not the same as a local additive energy-current charge. This result is scoped to the fixed FCC band and stated coupling, not all modifications of hard interactions, stress, or additional gapless modes.

No refit; the 96 samples below test the exact finite-momentum lattice *energy* Ward identity, not the 96 prior continuum nonlinear Compton cases. The latter cannot simply be copied, as scalar momenta on that continuum mass shell generally fail FCC on-shellness, and changing kinematics cannot cure the exact lower Ward failure.

```js
const B=[[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1]];
const dot=(p,q)=>p.reduce((s,x,i)=>s+x*q[i],0);
const sub=(p,q)=>p.map((x,i)=>x-q[i]);
const E=(p,k,m)=>Math.sqrt(m*m+2*k*B.reduce((x,a)=>x+1-Math.cos(dot(p,a)),0));
const Q=(p,k)=>[0,1,2].map(i=>k*B.reduce((x,a)=>x+a[i]*Math.sin(dot(p,a)),0));
function vertex(p,r,k,m) {
 const e=E(p,k,m),f=E(r,k,m),den=Math.sqrt(e*f),q=sub(p,r);
 const s=B.map(a=>Math.sin(dot(p,a)/2)),t=B.map(a=>Math.sin(dot(r,a)/2));
 const c=B.map(a=>Math.cos(dot(p,a)/2)),d=B.map(a=>Math.cos(dot(r,a)/2));
 const h=(e*f+m*m+4*k*B.reduce((x,a,i)=>x+Math.cos(dot(q,a)/2)*s[i]*t[i],0))/(2*den);
 const j=B.map((a,i)=>k/den*(f*d[i]*s[i]+e*c[i]*t[i]));
 return {h,j,err:(e-f)*h-B.reduce((x,a,i)=>x+2*Math.sin(dot(q,a)/2)*j[i],0)};
}
const samples=[];
for(const a of [.14,.35,.64,1.01])for(const z of [.18,.44,.77])for(const h of [.23,.47])for(const sign of [-1,1])for(const m of [0.8,1.2]){
 const k=.71, p=[a,sign*h,z],r=[-sign*h,a-z,.35]; samples.push(vertex(p,r,k,m).err);
}
const quartet=(a,z,k,m)=>{const p=[a,0,z],q=[0,a,0],r=[0,a,z],s=[a,0,0];
const actual=Q(r,k).map((v,i)=>v+Q(s,k)[i]-Q(p,k)[i]-Q(q,k)[i]);
return {a,z,k,m,shells:[E(p,k,m)-E(r,k,m),E(q,k,m)-E(s,k,m)],actual,target:2*k*Math.sin(a)*(1-Math.cos(z))};};
console.log({samples:samples.length,energyWardMax:Math.max(...samples.map(Math.abs)),quartets:[quartet(Math.PI/3,Math.PI/3,1,1),quartet(.001,.001,1,1)]});
```

## Continuum-scaling scope

Restore link-coordinate spacing ℓ and continuum speed one by setting κ=1/(4ℓ²). Since Q physical is half the derivative of E² with respect to physical wavevector, ΔQ_x=2κℓ sin(ℓk_x)[1−cos(ℓk_z)]=ℓ² k_x k_z²/4+O(ℓ⁴). Finite-spacing obstruction is therefore an O(ℓ²) irrelevant-looking effect in this tree control, not proof against a suitable continuum RG limit.

A positive radius-two comparison uses the parameter-free replacement f(θ)=2δ+δ²/3, δ=1−cos θ, on each bond term; f=θ²−θ⁶/90+O(θ⁸). On the same normal quartet the exact defect is κ[2f'(a)−f'(a+z)−f'(a−z)]/2. At a=z=π/3 it is 5κ√3/12. At fixed physical momenta and unit continuum speed it starts at ℓ⁴(k_x³k_z²/6+k_xk_z⁴/12)+O(ℓ⁶). Therefore a short deterministic band improvement reduces the IR defect order, but not exact conservation.

