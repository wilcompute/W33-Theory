# Shared Gaussian auxiliary cannot select the hexagonal odd condensate

Checked current W33 master e74c01dda and pinned Pass 13042 profiles. Consider canonical real scalar pair Δ,D on the same flat torus, requiring Δ even and D odd under inversion, identical tachyonic term −μ²/2, shared Gaussian auxiliary σ with energy σ(-∇²+M²)σ/2 + λ σ R where R=Δ²+D². Elimination is exact at tree-level/stationary energy (also the Gaussian determinant is field-independent): contributes −λ²<R,(-∇²+M²)^−1 R>/2. This is an explicit microscopic scalar exchange comparator, not a field spectrum derived from F1.

With O(2)-symmetric bare quartic gR²/4, set c=2λ²/(gM²). For c<1 the energy is bounded below by the positive gradient term plus the local potential −μ²R/2+g(1−c)R²/4 because (-∇²+M²)^−1 ≤ M^−2 I. This lower bound is attained by uniform Δ and D=0, including the optimal constant σ. Equality forces both fields spatially constant (zero gradient on connected torus). Odd parity therefore rules out every nonzero D in every global minimum, even allowing all Fourier harmonics. If c≥1 the spatially constant Δ direction yields unbounded energy since the quartic is nonpositive and μ²>0. This is about global ground-state alignment, not possible metastable states, and applies only to the given mass/gradient and auxiliary coupling.

A weaker microscopic assumption imposes only species exchange, taking equal separate quartics g(Δ⁴+D⁴)/4. In the two-mode truncation Δ=x, D=y fhat, fhat the normalized Pass 13042 first odd shell, the entries of the quartic matrix (units g) are a=1−c,t=−c,b=5/2−c(1+ρ), with ρ an auxiliary mass filter. The Fourier weights |(fhat²)_p|² in reciprocal shells Q=0,1,3,4 are exactly 1,2/3,2/3,1/6. For m=M²/λ1, ρ=(2/3)m/(m+1)+(2/3)m/(m+3)+(1/6)m/(m+4). Thus 0<ρ<1.5 and ρ(1)=8/15. Stable coexistence demands det=2.5−(3.5+ρ)c+ρc²>0 and 0≤c<1. For r=1−λ1/μ²≤1 with positive amplitudes, y²/x²=(ar−t)/(b−tr) increases in r at derivative det/(b−rt)² and in c at r=1, so lies below 1/(2.5−ρ c*) where c*=5/[(3.5+ρ)+sqrt((3.5+ρ)²−10ρ)]. Increasing ρ increases ρ c*: implicitly det=0 gives d(ρ c*)/dρ positive since 3.5>ρ c*. Largest possible bound is at ρ→1.5, giving y²/x²<√(2/5) and inverse-seesaw ratio <.249802. Finite-m limits are stricter; stability, not numerical tuning, drives the bound. No inference about full multi-mode species-exchange theory.

Replay exact Fourier convolution, then finite auxiliary estimates:
```js
const O=[[1,0,1],[0,-1,1],[-1,1,1],[-1,0,-1],[0,1,-1],[1,-1,-1]],F=new Map();
for(const [a,b,x] of O)for(const [c,d,y] of O){const p=[a+c,b+d].join(',');F.set(p,(F.get(p)??0)-x*y);}
const shell={};for(const [p,n] of F){const [a,b]=p.split(',').map(Number),q=a*a+a*b+b*b;shell[q]=(shell[q]??0)+n*n;}
if(JSON.stringify(shell)!=='{"0":36,"1":24,"3":24,"4":6}')throw Error('shell');
const rho=m=>Object.entries(shell).filter(([q])=>+q).reduce((z,[q,n])=>z+n*m/(m+Number(q))/36,0);
if(Math.abs(rho(1)-8/15)>1e-15)throw Error('mass matching');
const w=.8887883055798841**2/6;
const out=[.01,.1,1,10,100].map(m=>{
 const p=rho(m),A=3.5+p;const cap=5/(A+Math.sqrt(A*A-10*p));
 return {m,rho:p,cStability:cap,schurSup:3*w/(2.5-cap*p)};
});
return {shellNorms:shell,denominator:36,out,limitingSchurSup:3*w*Math.sqrt(2/5)};
```
