
const assert=(x,msg='assertion')=>{if(!x)throw Error(msg)};
const mod=(x,d)=>(x%d+d)%d;
const S=(p,q,h,d)=>[mod(p+h,d),mod(q-h,d),q];
function shells(A,B){let m=new Map();for(let p=0;p<A.length;p++)for(let q=0;q<B.length;q++){const e=A[p]+B[q];if(!m.has(e))m.set(e,[]);m.get(e).push([p,q])}return m}
function compare(A,B,doProject=false){
 let d=A.length,m=shells(A,B),n=[...m.values()].map(l=>l.length).sort((a,b)=>b-a);
 let triangle=Array.from({length:2*d-1},(_,i)=>d-Math.abs(i-d+1)).sort((a,b)=>b-a);
 let s=0,t=0;for(let i=0;i<n.length;i++){s+=n[i];t+=triangle[i]||0;assert(s<=t,'shell majorization')}
 let su=n.reduce((s,r)=>s+r*r,0),sf=n.reduce((s,r)=>s+r**1.5,0),full=n.filter(r=>r===d).length;
 assert(su<=(2*d**3+d)/3);assert(full<=1);
 let tests=0;if(doProject)for(let [e,pairs] of m){
  let seen=new Set();
  for(let [p,q] of pairs){
   let count=0;
   for(let h=0;h<d;h++){
    let [P,Q,H]=S(p,q,h,d);if(A[P]+B[Q]!==e)continue;
    let key=[P,Q,H].join(',');assert(!seen.has(key));seen.add(key);count++;
   }
   assert(count===pairs.length,'projected norm');tests++;
  }
 }
 return {P:su/d**3,Fe:(sf/d**2.5)**2,herald:full/d,tests}
}
function liftlist(d){let out=[];function rec(a){if(a.length===d){out.push(a);return}let i=a.length;for(let r=-1;r<=1;r++)rec([...a,i+d*r])}rec([]);return out}
let branchTests=0,projectionTests=0,phaseTests=0,driftTests=0,fourierResidual=0,rows=[];
for(let d of [2,3,4]){
 let ls=liftlist(d);
 for(let A of ls)for(let B of ls){compare(A,B);branchTests++}
}
for(let d of [2,3,4,5,8,16]){
 let A=Array.from({length:d},(_,i)=>i),B=A.map(q=>(d+1)*q);
 let hi=compare(A,A,true),lo=compare(A,B,true);projectionTests+=hi.tests+lo.tests;
 let m=shells(A,A);
 for(let list of m.values())for(let i=0;i<list.length;i++)for(let j=0;j<list.length;j++){
  let re=0,im=0;for(let delta=0;delta<d;delta++){let theta=2*Math.PI*delta*(list[i][1]-list[j][1])/d;re+=Math.cos(theta)/d;im+=Math.sin(theta)/d}
  fourierResidual=Math.max(fourierResidual,Math.hypot(re-Number(i===j),im));
 }
 for(let a=0;a<d;a++)for(let b=0;b<d;b++){
  let delta=mod(a-b,d);
  for(let P=0;P<d;P++)for(let Q=0;Q<d;Q++)for(let H=0;H<d;H++){
   let h=mod(H-Q,d),p=mod(P-h,d),q=H;
   assert(mod(a*p+b*q-a*P-b*Q-delta*(Q-H),d)===0,'program phase');phaseTests++
  }
  for(let eta=0;eta<d;eta++){
   assert(mod(b+delta,d)===a && mod(-delta,d)===mod(b-a,d));
   let next=mod(delta+eta,d),newB=mod(a-next,d);
   assert(mod(newB+next,d)===a);driftTests++
  }
 }
 rows.push({d,principal:hi,nondegenerate:lo})
}
assert(fourierResidual<1e-12);
console.log(JSON.stringify({branchTests,projectionTests,phaseTests,driftTests,fourierResidual,rows},null,2))
