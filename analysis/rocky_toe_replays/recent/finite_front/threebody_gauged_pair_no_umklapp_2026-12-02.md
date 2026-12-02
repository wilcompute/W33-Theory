# Gauging pair interactions: a normal-process obstruction and its Hamiltonian completion

Primary analogue: Kvinikhidze and Blankleider, Gauging of equations I, https://arxiv.org/abs/nucl-th/9901001 . For a spatially uniform temporal source of nonzero frequency ω=z'-z define ωV_i^0=[Q,V_i], and G0^0=G0(z') Q G0(z), so ωG0^0=QG0(z)-G0(z')Q, since [Q,H0]=0. Insert at every factor, with argument z' on its left and z on its right. Adjacent endpoint terms telescope: ωT^0=Q T(z)-T(z')Q, including every sequence V_i G0 V_j, where both pair currents and the internal-line current are necessary in general. Formula supplies a formal temporal vertex, not a regular gauging when a hard on-shell commutator is nonzero.

Exact local benchmark: three distinguishable particles on N=12 ring, E(p)=3-cos(p), Q=sum E(p)sin(p), H0=sum E(p). C12,C23 are onsite coincidence projectors and V1=[H0,[H0,C12+C23]]. V=λV1. Every equal-energy pair Born vertex vanishes identically, because each V coefficient is its contact coefficient times the energy transfer squared. For input (1,2,-3), output (-1,-2,3) in units 2π/12, no spectator matches. Both have energy 17/2−sqrt(3)/2, Q_in=sqrt(3)-3/2 and Q_out=-Q_in. Intermediate states (1,-4,3),(-1,4,-3) each have energy higher by 1, and both vertices equal λ/12. All sums zero exactly, nowhere near wrapping. Connected second Born amplitude is -λ²/72, endpoint commutator +λ²(sqrt(3)-3/2)/36. These are finite-volume normalized amplitudes; volume dependence is contact normalization, not disappearing scattering kernel.

The finite-ring obstruction also rules out analytic charge repair on this Hamiltonian, not merely pair-local repair. A=[H0,C12+C23] is anti-Hermitian and V1=[H0,A]. Q1=-[A,Q] solves first order; any ambiguity B commutes with H0. Projecting second order onto an energy shell P, P[V1,B]P=0 because P V1 P=0; P[V1,Q1]P=[P V1 (E-H0)^(-1)(1-P) V1 P,Q] is nonzero by witness. Cannot add a Q2 since P[H0,Q2]P=0. However H'=exp(-λA)H0 exp(λA) contains mandatory second-order term λ²[[H0,A],A]/2; its energy-shell block cancels the second-order virtual kernel exactly, and Q'=exp(-λA)Q exp(λA) is conserved. In the distinct-spectator witness the term is genuinely three-body at this order (+λ²/72), beyond any sum of two-body kernels. This completion is unitarily free-equivalent, not an interacting gravity model.

Replay (JavaScript; N=8 gives larger same-class comparison; pass N=12 and the supplied signed triples for normal-process witness):
```js
function run(N, inSigned, outSigned) {
const mod=i=>((i%N)+N)%N;
const es=Array.from({length:N},(_,i)=>3-Math.cos(2*Math.PI*i/N));
const qs=es.map((x,i)=>x*Math.sin(2*Math.PI*i/N));
const E=a=>a.reduce((x,i)=>x+es[i],0), Q=a=>a.reduce((x,i)=>x+qs[i],0);
const I=inSigned.map(mod), F=outSigned.map(mod), z=E(I);
const states=Array.from({length:N*N},(_,k)=>[Math.floor(k/N),k%N,mod(-Math.floor(k/N)-k%N)]);
const V=(a,b,p)=>a[2-2*p]===b[2-2*p] ? (E(a)-E(b))**2/N : 0;
const wedges=[];
for(const a of states)for(const p of [0,1])for(const r of [0,1])if(p!==r){
 const w=V(F,a,p)*V(a,I,r); if(w>1e-25)wedges.push([a,w]);
}
let bornMax=0, shellPairs=0;
for(const a of states)for(const b of states)if(Math.abs(E(a)-E(b))<1e-12) {
 shellPairs++; for(const p of [0,1])bornMax=Math.max(bornMax,V(a,b,p));
}
const gauged=[.37,.1,1e-5].map(omega=>{
 const terms=[0,0,0]; let rhs=0;
 for(const [a,w] of wedges) {
 const x=w/(z-E(a)), y=w/(z+omega-E(a));
 terms[0]+=(Q(F)-Q(a))*x;
 terms[1]+=omega*Q(a)*x/(z+omega-E(a));
 terms[2]+=(Q(a)-Q(I))*y; rhs+=Q(F)*x-y*Q(I);
 }
 return {omega,terms,rhs,error:terms.reduce((a,b)=>a+b,0)-rhs};
});
const T=wedges.reduce((v,[a,w])=>v+w/(z-E(a)),0);
return {N, T, residual:(Q(F)-Q(I))*T, shellPairs, bornMax, wedges, gauged};
}
console.log(JSON.stringify([run(8,[1,2,-3],[-1,-2,3]),run(12,[1,2,-3],[-1,-2,3])],null,2));
```

## Prior mixed R=2 model replay

Append the following code to the prior `irreducible_three_body_replay_2026-12-02.md` JS prefix before `const Om=`. The sum of all three terms on each sequence equals the endpoint identity. Nonzero soft limits at eta .001,.003,.01 are 22.73609911777, 7.50298054398, 2.38561131233, respectively, in units λ². The earlier exact hard numerator subtraction question was independent of this soft-current result.

```js
for(const eta of [.001,.003,.01])for(const omega of [.001,.00001,1e-9]){
const f=out(C(eta));const {rs,dq}=all(C(eta));const qI=Q(ini)[0],qF=Q(f)[0];let lhs=[0,0,0],rhs=0;
for(const {s,t,w,d} of rs){const x=ini[s], y=f[t],z=others(x,y),qM=Q([x,y,z])[0], wm=w[0], dm=d[0];lhs[0]+=(qF-qM)*wm/dm;lhs[1]+=omega*qM*wm/(dm*(dm+omega));lhs[2]+=(qM-qI)*wm/(dm+omega);rhs+=wm*(qF/dm-qI/(dm+omega));}
console.log({eta,omega,dq:dq[0],lhs,rhs,err:lhs.reduce((a,b)=>a+b,0)-rhs,soft:dq[0]*rs.reduce((a,r)=>a+r.w[0]/r.d[0],0)});
}
```

