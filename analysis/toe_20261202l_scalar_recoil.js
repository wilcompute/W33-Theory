"use strict";
const calc=function calc(){
 // Exact N=4 resonant quantum quartic matrix element, rational after oscillator factors.
 const N=4,m=1,c=2,omega2=m*m+2*c*c;
 // amplitudes for pair |2_+> -> |2_->: 6 permutations, 2 from ladder, N phases, 1/(24*4*N^2*omega^2).
 const num=6*2*N,den=24*4*N*N*omega2,gcd=(a,b)=>b?gcd(b,a%b):a,rat=(a,b)=>{let g=gcd(Math.abs(a),Math.abs(b));return [a/g,b/g]};
 let vertex=rat(num,den),comm=rat(num*4*c*c,den);
 // Rotor carries integer sin-weight at N4. Test every quartic momentum-conserving creation/annihilation monomial.
 const sin=[0,1,0,-1],rows=[];let max=0,trans=0,umklapp=0,normal=0;
 for(let mask=0;mask<16;mask++)for(let a=0;a<N;a++)for(let b=0;b<N;b++)for(let d=0;d<N;d++)for(let e=0;e<N;e++){
  let ks=[a,b,d,e].map(k=>k>2?k-4:k),sg=ks.map((_,i)=>mask>>i&1?1:-1),k=ks.reduce((s,k,i)=>s+sg[i]*k,0);if(k%N)continue;
  let q=ks.reduce((s,k,i)=>s+sg[i]*sin[(k+N)%N],0);max=Math.max(max,Math.abs(q));if(q)trans++;if(k)umklapp++;else if(q)normal++;
  
  rows.push([mask,a,b,d,e,q]);
 }
 // Select actual two-particle degenerate pair. Rotor shift by opposite charge makes integer total exact, but bare J not conserved.
 let jInitial=2,jFinal=-2,rotorInitial=0,rotorFinal=rotorInitial+jInitial-jFinal;
 let hard=0,cyclic=0,wrap=0;const R=4,M=2*R+1;
 for(let row of rows){let mask=row[0],ks=row.slice(1,5),transfer=row[5];for(let code=0;code<81;code++){let n=Array.from({length:4},(_,i)=>Math.floor(code/3**i)%3),before=n.reduce((s,x,i)=>s+sin[i]*x,0),ok=true;let nn=n.slice();for(let j=3;j>=0;j--){let k=ks[j];nn[k]+=mask>>j&1?1:-1;if(nn[k]<0||nn[k]>4){ok=false;break}}if(!ok)continue;let after=nn.reduce((s,x,i)=>s+sin[i]*x,0);if(after-before!==transfer)throw Error('matter charge');for(let r=-R;r<=R;r++){let s=r-transfer;if(s>=-R&&s<=R){hard++;if(after+s!==before+r)throw Error('integer conservation')}let w=((s+R)%M+M)%M-R;cyclic++;if((after+w-before-r)%M)throw Error('mod conservation');if(after+w!==before+r)wrap++}}}

 if(jInitial+rotorInitial!==jFinal+rotorFinal)throw Error("rotor");
 // Fourier flow of J0/c² implements e^{i t sin k}; exact Bessel tails on infinite lattice, finite N numerical not strict local.
 let tails=[];for(let t of [.1,.5,1,2]){let n=4096,coef=[];for(let r=0;r<=8;r++){let a=0,b=0;for(let j=0;j<n;j++){let k=2*Math.PI*j/n,p=t*Math.sin(k)-r*k;a+=Math.cos(p);b+=Math.sin(p)}coef.push(Math.hypot(a,b)/n)}tails.push({t,coefficients:coef})}
 return {N,m,c,omega2,vertex,commutatorMagnitude:comm,quarticMonomials:rows.length,nonzeroCurrentTransfer:trans,umklappMonomials:umklapp,normalNonzeroCurrentTransfer:normal,maxRotorTransfer:max,example:{jInitial,jFinal,rotorInitial,rotorFinal},flowTails:tails,hardRotorTransitions:hard,cyclicRotorTransitions:cyclic,integerBreakingCyclicTransitions:wrap,scope:"Exact first-order obstruction to analytic deformation of harmonic integrated energy current into conserved charge with onsite quartic, including nonlocal corrections, due degenerate pair. Supplied global rotor repair conserves extended charge for N4 but is not local or gravitational gauge algebra; energy resonance need not persist with rotor kinetic term."}
};
console.log(JSON.stringify(calc(),null,2));
