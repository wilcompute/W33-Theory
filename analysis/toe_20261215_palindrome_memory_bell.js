// Palindromic causal clock, invisible nonunital memory, error-detecting Bell readout.
const assert=(b,m)=>{if(!b)throw Error(m)},mod=x=>(x%3+3)%3;
function clock(){
 let checks=0,max=0;
 const sample=[];
 for(let i=0;i<=40;i++)for(let j=0;j<=40;j++)for(let l=0;l<=40;l++){
  const k=[i,j,l].map(n=>Math.PI*n/40),x=k.map(t=>Math.sin(t/2)**2),P=x.reduce((p,t)=>p*(1-t),1),one=x.reduce((s,t,a)=>s+t*x.reduce((p,u,b)=>p*(a===b?1:1-u),1),0);
  if(1-P<1e-13)continue;
  const ratio=one/(1-P);assert(ratio<=1+1e-12,'palindrome velocity');max=Math.max(max,ratio);checks++;
  if(i===j&&j===l&&[10,20,30,40].includes(i))sample.push({k:k[0],theta:2*Math.acos(Math.sqrt(P)),speedRatio:Math.sqrt(ratio)});
 }
 return {checks,maxSquaredRatio:max,sample,formula:'w=prod cos(k_i/2); theta=2 arccos(w)',scope:'half-shifts require finer lattice; group velocity bound not exact signal cone; integer implementation has doublers'};
}
function memory(){
 const rows=[];
 for(const t of [0,.01,.05,.1,.2,.25,.3,.5,1]){
  const N=Math.max(0,(4*t-1)/3),pure=t/3+(Math.hypot(1-t,2*t)-(1-t))/3;
  assert(pure>=N-1e-12,'negativity');rows.push({t,unitalNegativity:N,pureResetNegativity:pure,identityCliffordFidelity:t+(1-t)/9,orthogonalCliffordFidelity:(1-t)/9});
 }
 return {rows,frame:{unitaryChoiStates:216,correlationDimension:64,centeredFrameEigenvalue:3,normalizedSecondMoment:1/72},scope:'all unitary fidelity tests insensitive to output translation; negativity not universal quantum capacity'};
}
function bell(){
 const words=[];for(let i=0;i<243;i++){let x=Array.from({length:5},(_,j)=>Math.floor(i/3**j)%3);for(let a=0;a<3;a++){let z=x.map((_,j)=>mod(a+x[(j+1)%5]+x[(j+4)%5]));words.push({v:x.map((t,j)=>3*t+z[j]),logical:a||mod(x.reduce((s,u)=>s+u,0))})}}
 const masks=[];
 for(let mask=0;mask<32;mask++){
  const idx=[0,1,2,3,4].filter(i=>!(mask>>i&1)),n=idx.length;if(n<3)continue;
  const all=Array(n+1).fill(0),good=all.slice();
  for(const w of words){let k=idx.filter(i=>w.v[i]).length;all[k]++;if(!w.logical)good[k]++}
  assert(all.reduce((a,b)=>a+b,0)===729&&good.reduce((a,b)=>a+b,0)===81,'hist');
  // If no erasures, decode nearest codeword at radius one. Disjoint balls;
  // exact Hamming-shell counts around a word of weight k.
  function expand(h){if(n!==5)return h;let a=Array(n+1).fill(0);for(let k=0;k<=n;k++){a[k]+=h[k]*(1+7*k);if(k)a[k-1]+=h[k]*k;if(k<n)a[k+1]+=h[k]*8*(n-k)}return a}
  masks.push({mask,n,all,good,accept:expand(all),correct:expand(good)});
 }
 const rows=[];
 for(const p of [.8,.9,.95,.99])for(const q of [0,.001,.01,.05]){
  let A=0,C=0;
  for(const m of masks){let weight=p**m.n*(1-p)**(5-m.n);const prob=h=>h.reduce((s,a,k)=>s+a*(q/8)**k*(1-q)**(m.n-k),0);
   A+=weight*prob(m.accept);C+=weight*prob(m.correct)}
  assert(C<=A+1e-12&&A<=1+1e-12,'probability');
  rows.push({pairSurvival:p,pairSubstitution:q,accept:A,correct:C,conditionalLogicalError:1-C/A,twoBlockAccept:A*A,twoBlockCorrect:C*C,commonCatastrophe02Accept:.98*A*A,commonCatastrophe02Correct:.98*C*C});
 }
 return {masks,rows,scope:'uniform wrong complete pair label, independent conditional on no common catastrophe; exact classical label decoder, no physical optical analyzer'};
}
function main(){return {clock:clock(),memory:memory(),bell:bell()}}

console.log(JSON.stringify(main(),null,2));
