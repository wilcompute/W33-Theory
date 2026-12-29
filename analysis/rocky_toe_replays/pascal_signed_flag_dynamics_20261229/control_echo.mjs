// Work-register common-mode phase echo on mediated clock reflection.
const A=x=>{if(!x)throw Error('assert')},M=x=>(x%3+3)%3;
function mul(a,b){return a.flatMap(x=>b.map(y=>M(x*y)))}
function build(l){if(l===1)return {u:[1,2,0],L:[[1,1,1]],f:[2,1,0]};let c=build(l-1),n=c.u.length;return {u:mul([1,2,0],c.u),f:mul([2,1,0],c.f),L:[[...c.u,...c.u,...c.u],...[0,1,2].flatMap(i=>c.L.map(r=>Array.from({length:3*n},(_,j)=>Math.floor(j/n)===i?r[j%n]:0)))]}}
function words(c,e){let W=[c.u.map(x=>M(e*x))];for(let r of c.L)W=W.flatMap(w=>[0,1,2].map(t=>w.map((x,i)=>M(x+t*r[i]))));return W}
let result=[],checks=0,phaseIdentity=0;
for(let l=1;l<=2;l++){let c=build(l),A1=[1,2].map(q=>c.f.map((v,i)=>v===q?i:-1).filter(i=>i>=0)),order=A1[0].flatMap((x,i)=>[x,A1[1][i]]);let paths=0,echoMax=0,rawPhases=new Set();
for(let e=0;e<3;e++)for(let v of words(c,e))for(let x=0;x<3;x++){let a=0,ak=[],pre=[],post=[],n0=7,y=M(2*e-x),w=x-y;
for(let i of order){a=M(2*v[i]-a);ak.push(a);pre.push(n0-a)}A(a===e);post.push(n0+w-a);
for(let i of [...order].reverse().slice(0,-1)){a=M(2*v[i]-a);post.push(n0+w-a)}post.reverse();
for(let k=0;k<order.length;k++){A(post[k]-pre[k]===w);checks++}
let R=0,U=0;for(let k=0;k<order.length;k++){let sign=k%2?1:-1;R+=sign*(pre[k]-post[k]);U+=pre[k]+post[k]}A(R===0);echoMax=Math.max(echoMax,Math.abs(R));rawPhases.add(U-2*n0*order.length);
let alpha=ak.map((_,k)=>k+2),beta=ak.map((_,k)=>3-k),lhs=0,rhs=0;
for(let k=0;k<order.length;k++){lhs+=alpha[k]*pre[k]+beta[k]*post[k];rhs+=(alpha[k]+beta[k])*n0+beta[k]*w-(alpha[k]+beta[k])*ak[k]}
A(lhs===rhs);phaseIdentity++;paths++;
}
result.push({l,paths,echoMax,rawPathPhaseValues:[...rawPhases].sort((a,b)=>a-b)})}
console.log(JSON.stringify({result,checks,phaseIdentity},null,2))
