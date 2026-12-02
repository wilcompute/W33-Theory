Latest exact constants audit

Let D=Σ_i T_i, T_i Hermitian, T_i=Q_i T_i Q_i with Q_i the projector onto any excited matter in Y_i, and T_i matter-supported on Y_i (arbitrary attached link support). Define d_i=||T_i||, m=max_v Σ_{i:v∈Y_i}d_i, a=max_iΣ_{j:Y_i∩Y_j≠∅}d_j. On disjoint matter supports T_i commutes with Q_j even when link supports overlap, so |<T_i T_j>|<= d_i d_j <Q_iQ_j>. For overlapping supports Cauchy–Schwarz bounds by d_i d_j<Q_i+Q_j>/2. Thus D²≤(Σ_i d_i Q_i)²+Σ_{i<j:overlap}d_i d_j(Q_i+Q_j−2Q_iQ_j) in quadratic form. In particular ||Dψ||≤sqrt(m²+am)||N_mψ||. Any local subcollection qualifies, and gauge-only rotations don't change norms or matter supports of exact terms. For size-q squares m≤q²d_q, a≤(2q−1)²d_q, explicit bound factor≤sqrt(5)q²d_q. For nearest-neighbor edges, occupied vertices produce ≤12 overlap XOR witnesses each, so D²≤d²(16N_m²+12N_m)≤28d²N_m². This is entirely independent of state dimension and electric motion.
Gauge first step: off-block pair creation in link flip has 4J denominator, S_e norm |ρ|/4 (normalized). Diagonal term −ρ X_e(1−B_pB_q)/2 conserves magnetic defect count N and hops along a graph of degree 4; magnitude at most 4|ρ|N in fixed N by row-sum, hence relative coefficient 2|ρ| against H_mag=2N. Full numerical threshold still requires higher gauge- and weighted-flow Neumann/locality bounds.
Finite massive SW explicit code: anchored norm max_x Σ_{X∋x}||Φ_X||; supports of terms of order k at most 2k+1 counting site and edge factors. Each commutator costs ≤2(s+t) product norm for support maxima s,t. Local S_k inverse norm bound v_k/Δ; the diagonal order-k coefficient is pinched, so retains v_k. Code majorizes coefficients by exact rational arithmetic, uses support exponential 2^|X|, and finds dyadic analytic radius r. Nested commutator sequence length m bounded by C^m m! product (support growth), ordered BCH factors then sum by multinomial. Cauchy bounds tail raw R(g) by A(g/r)^(N+1)/(1−g/r). Heavy graph bound output B(g) uses sqrt(m²+am)≤m+a and H_m≥Δ N_m. Sample inputs are conditional norm upper bounds v0=1,v1=6,v4=5/64,Δ=1, N=16, not verified microscopic norms. At g=2^−60, r=2^−14, B≤4.16334e−17 and R/J³≤7.27863e−15, exact comparison R/J³<10^−6. This demonstrates computable massive SW constants, not a threshold for the full theorem or a useful physical ratio. For larger local norms substitute the measured v0,v1,Δ.
 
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
let z=exactSW(Q(1),Q(6),Q(5,64));
let g=Q(1n,2n**60n), j=mul(Q(5,64),pow(g,4));
let ratio=mul(z.R(g),inv(pow(j,3)));
if(!gt(Q(1,1000000),ratio)) throw Error("target missed");
console.log({rExponent:z.l, remainderOverJ3:f(ratio), heavy:f(z.B(g))});
```

