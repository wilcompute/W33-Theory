# Microscopic normalization and explicit dyadic gate
Read the native two-block source pinned at https://github.com/wilcompute/W33-Theory/blob/6a6162bdbc74fce8a879c213f10c8f2563b886c1/analysis/toe_20261201_virtual_exchange_entangler.py . Its local matter Casimir is H_m=C2(SU3)/3, since the two-block total singlet penalty is 2(p²+q²+pq+3p+3q)/9. For each site restrict the four spectator slots to Young shape [2,2], SU3 Dynkin (0,2)=bar6, and fix a *single multiplicity line* (e.g. + parity for a specified spectator transposition). Keep the full active 3⊗3=6_even⊕bar3_odd. Then 6⊗bar6=1+8+27 and bar3⊗bar6=8+bar10. The 54 states have Casimir energies/multiplicities 0×1, 1×16, 2×10, (8/3)×27. Hence exact v0=8/3 and gap Δ=1. The physical Gauss swaps active slots and its matter part is + on the unique vacuum. The shape [2,2] alone does NOT fix a line: its Specht multiplicity is two. Indeed S4 permutes the three pair partitions, its nonconstant augmentation is Specht [2,2], and a transposition fixes one and swaps two, so the + and − eigenspaces there each have dimension one. Without a spectator-line selection, the Hamiltonian acts as identity on 2^(L²) spectator copies and the isolated four-state claim is false. Imposing active-even instead is not a valid substitute (active parity not globally conserved by V on one site; its Gauss-dressed combination is).
Both straight/crossed V are two commuting disjoint cross-site physical transpositions, eigenvalues {-2,0,2}, exact norm2 also on the fixed spectator block since V acts only active factors. Thus anchored interaction v1≤4·2=8. Its vacuum scalar per edge is 2/3 because each active fundamental is maximally mixed and independent across distinct sites; avoid centering when estimating initial norm, subtract scalar afterwards. If centered first, norm8/3 and v1≤32/3. This choice does not change any linked plaquette coupling.

## Independent normalization of the plaquette coefficient
For generators t with Tr(t^a t^b)=δ_ab/2, permutation-centered exchange is 2 sum_a t^a⊗t^a. The two-slot singlet-vacuum local correlator is δ_ab times T_st, T=(diag 1/6, offdiag 1/24), because the active reduced state is maximally mixed on Sym²3 and the cross pair Casimir is 1/3. Eigenvalues in slot-even/slot-odd basis are 5/24 and 1/8. For a four-distinct-edge plaquette word, traced color numerator is 2^4·8·[(5/24)^4+B_p(1/8)^4], where B_p is the product of link swaps. Every once-touched site is in an adjoint with gap 1; every twice-touched site must be back in the vacuum to survive final projection since no later operator touches it. Thus resolvent denominators for a proper chosen edge subset are twice its number of connected runs. Sum of inverse run-factor products over all 24 permutations is 20 (16 with adjacent first-two and 8 with opposite first-two). The denominator factor 2^3 gives total 20/8. Multiplying B coefficient 1/32 gives J=5g^4/64, with negative energy shift -J B. Folded subtraction terms involve fewer-edge vacuum excursions and cannot see the plaquette twist; any other connected four-edge support is a tree, hence pure gauge. This verifies native exchange normalization: if g instead multiplies the generator-dot-product sum directly, J would be 5g^4/1024. That is not the convention in the bound below.

## Evaluated non-optimized simultaneous gate
Exact anchored inputs: v0=8/3, v1=8, v4=5/64 as a conservative bound for h=ρJ, Δ=1. Weighted-support SW16 majorant (see prior note) gives r=2^-14, A=42.6744791666...<2^6, max v_j<2^171 by exact rational comparisons; raw tail ≤2^245 |g|^17 for |g|≤r/2. Pre-gauge-dress heavy support-exponential norm ≤2^211 |g|: sum 2^{2j+2}v_j|g|^j plus the Gauss-minus-link-star heavy term ≤2^10 J. At μ=1/2, convert higher gauge-only SW terms to β=16 padded box norm by factor ≤2^140 (box side ≤37, at most 3r² factor to regroup anchored terms, and r^16 e^{r/2}). After J division and geometric sum their initial norm ≤2^316 |g|; add leading 2^45|ρ| and use pure M=2^30.
Take |h|/J=|ρ|≤2^-66000 and 0<|g|≤2^(-2^20). Write G=-log2|g|≥2^20, k=ceil(log2(G/2^20))≥0. Then G≤2^{20+k}, and for k≥1 G>2^{19+k}. Pure gauge y0≤2^-65894, so n_g=14+2k yields normalized residual δ_g≤g^15, since 65536(3/2)^14>15·2^20 and (3/2)^2>2. Retained μ_g≥2^{-(16+2k)}, second μ0≥μ_g/4. Link flow dressing conversion ≤2^250 μ_g^-32≤2^(762+64k), so heavy relative envelope B_m≤2^(973+64k−G); pure gauge generated envelope B_g≤2^-60000. Full normalized absolute M≤2^(40+4G). The second stage y≤2^(1093+64k−5G), using residual δ_g≤g^15, dressed massive remainder and factor 1/J. All required gates y≤2^-65536, B≤2^-114, 8 y^(1/512)≤μ0 hold uniformly as verified below by dyadic inequalities. Thus this is an *explicit sufficient* g and ρ pair on the microscopic, spectator-line-restricted model under the now audited local weighted-flow argument. It is not the physical threshold, not finite-L exact degeneracy, and not a claim for the unprojected five-dimensional local singlet vacuum. Gauge physical restriction preserves rank four; if a global SU3 singlet restriction is also imposed, symmetry and continuity preserve the vacuum's trivial representation. Need final independent review on solver/check constants before formal publication.

## Exact portable JavaScript
```javascript
const abs=n=>n<0n?-n:n;function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);let t=gcd(n,d);return [n/t,d/t]};
const add=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const mul=(x,y)=>Q(x[0]*y[0],x[1]*y[1]);
const inv=x=>Q(x[1],x[0]);const gt=(x,y)=>x[0]*y[1]>x[1]*y[0];
const pow=(x,n)=>Q(x[0]**BigInt(n),x[1]**BigInt(n));
const f=x=>Number(x[0])/Number(x[1]);
function exactSW(v0,v1,v4,Delta=Q(1),N=16){
 let v=Array(N+1).fill(Q(0)), S=[Q(0)]; v[0]=v0;v[1]=v1;v[4]=v4;
 for(let k=1;k<=N;k++){
  let s=mul(v[k],inv(Delta));S[k]=s;let vv=[...v];
  for(let j=k+1;j<=N;j++){
   let fac=1n, p=Q(1);
   for(let n=1;n*k<=j;n++){
    fac*=BigInt(n);p=mul(p,mul(Q(4*(j-(n-1)*k+1)),s));
    vv[j]=add(vv[j],mul(v[j-n*k],mul(p,Q(1n,fac))));
   }
  }
  v=vv;
 }
 const C=2*(2*N+4);let r=Q(1),l=0;
 const activity=x=>S.reduce((a,s,k)=>add(a,mul(mul(s,pow(x,k)),Q(2n**BigInt(2*k+1)))),Q(0));
 while(gt(mul(Q(2*C),activity(r)),Q(1))){r=mul(r,Q(1,2));l++;}
 const A=mul(Q(16),add(add(v0,mul(r,v1)),mul(pow(r,4),v4)));
 const R=g=>mul(A,mul(pow(mul(g,inv(r)),N+1),inv(add(Q(1),mul(Q(-1),mul(g,inv(r)))))));
 const B=g=>mul(inv(Delta),v.reduce((a,x,k)=>k?add(a,mul(mul(x,pow(g,k)),Q(4*(k+1)))):a,Q(0)));
 return {v, l, A, R, B};
}
const z=exactSW(Q(8,3),Q(8),Q(5,64)); 
if(z.l!==14 || gt(z.A,Q(64)) || z.v.some(x=>gt(x,Q(2n**171n))))throw Error("SW coefficient gate");
if(3n**14n <240n*2n**14n)throw Error("preflow stop at endpoint");
function exponentGate(k) {
 const K=BigInt(k),G=(k===0)?2n**20n:2n**(19n+K); // actual G >= lower dyadic
 const mu=18n+2n*K;
 const gaugeCorr=140n+171n+5n-G; // geometric sum, division by J
 const gaugeY=60n+(gaugeCorr> -65955n?gaugeCorr:-65955n)+1n;
 const heavy=973n+64n*K-G;
 const y2=1093n+64n*K-5n*G;
 if(gaugeY > -65536n || heavy > -120n || y2 > -65536n || 3n*512n+y2> -512n*mu)throw Error("gate at k="+k);
 return [gaugeY,heavy,y2,mu].map(String);
}
console.log({vmaxExponent:171, radiusExponent:z.l,A:f(z.A), gates:[0,1,2,8,64].map(exponentGate)});
```
Example output: vmaxExponent=171, radiusExponent=14, A=42.674479166666664. At k=0, log2 upper exponents [gauge y, heavy envelope, second y, minus μ0 exponent] = [-65894,-1047603,-5241787,18]. For all k≥1, replace G in upper-bound expressions by 2^(19+k); this more than outruns each linear function in k.

