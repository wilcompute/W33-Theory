// One clean mediator repair and fully transversal comparator.
const A=(x,s='assert')=>{if(!x)throw Error(s)},M=x=>(x%3+3)%3;
const dot=(a,b)=>M(a.reduce((s,x,i)=>s+x*b[i],0)),mul=(a,b)=>a.flatMap(x=>b.map(y=>M(x*y)));
function build(l){if(l===1)return {u:[1,2,0],L:[[1,1,1]],f:[2,1,0]};let c=build(l-1),n=c.u.length;return {u:mul([1,2,0],c.u),f:mul([2,1,0],c.f),L:[[...c.u,...c.u,...c.u],...[0,1,2].flatMap(i=>c.L.map(r=>Array.from({length:3*n},(_,j)=>Math.floor(j/n)===i?r[j%n]:0)))]}}
function rank(rows,n){let a=rows.map(r=>r.map(M)),k=0;for(let j=0;j<n&&k<a.length;j++){let i=k;while(i<a.length&&!a[i][j])i++;if(i===a.length)continue;[a[k],a[i]]=[a[i],a[k]];let z=a[k][j];for(let l=j;l<n;l++)a[k][l]=M(a[k][l]*z);for(i=k+1;i<a.length;i++)if(a[i][j]){let z=a[i][j];for(let l=j;l<n;l++)a[i][l]=M(a[i][l]-z*a[k][l])}k++;}return k}
function correct(L,U,E,S){let P=(v,I)=>v.map(x=>I.map(i=>x[i]));let LE=P(L,E),LS=P(L,S);return rank([...LE,...P(U,E)],E.length)===rank(LE,E.length)&&rank([...LS,...P(U,S)],S.length)===rank(LS,S.length)+U.length}
function subset(n,m){let E=[],S=[];for(let i=0;i<n;i++)((m>>i&1)?E:S).push(i);return {E,S}}
function orders(c){let d=[1,2].map(q=>c.f.map((x,i)=>x===q?i:-1).filter(i=>i>=0));return d[0].flatMap((x,i)=>[x,d[1][i]])}
function prefixes(c){let f=Array(c.u.length).fill(0),F=[f],order=orders(c);for(let i of order){f=f.map(x=>M(-x));f[i]=M(f[i]+2);F.push(f)}A(f.every((x,i)=>x===c.f[i]));return {order,F}}
function words(c,e){let v=c.u.map(x=>M(x*e)),W=[v];for(let r of c.L)W=W.flatMap(w=>[0,1,2].map(t=>w.map((x,i)=>M(x+t*r[i]))));return W}
function marg(W,f,E,S){let G=new Map(),out=new Map();for(let v of W){let g=S.map(i=>v[i]).join('')+':'+dot(f,v),k=E.map(i=>v[i]).join('');if(!G.has(g))G.set(g,[]);G.get(g).push(k)}
for(let q of G.values())for(let a of q)for(let b of q){let k=a+':'+b;out.set(k,(out.get(k)||0)+1)}return out}
function same(a,b){return a.size===b.size&&[...a].every(([k,v])=>b.get(k)===v)}
let mediator=[],marginalChecks=0,logicalChecks=0,crossChecks=0;
for(let l=1;l<=2;l++){let c=build(l),n=c.u.length,{order,F}=prefixes(c),W=[0,1,2].map(e=>words(c,e)),masks=0,checks=0;
for(let mask=0;mask<2**n;mask++){let {E,S}=subset(n,mask);if(!correct(c.L,[c.u],E,S))continue;masks++;
let support=S.map(i=>W.map(L=>new Set(L.map(v=>v[i])))); // explicit cross-e surviving words disjoint
let T=W.map(v=>new Set(v.map(w=>S.map(i=>w[i]).join(''))));for(let e=0;e<3;e++)for(let ep=e+1;ep<3;ep++){A([...T[e]].every(x=>!T[ep].has(x)));crossChecks++}
for(let f of [...F,...F.slice(0,-1).reverse()]){let d=W.map(w=>marg(w,f,E,S));A(same(d[0],d[1])&&same(d[0],d[2]),'repaired marginal');marginalChecks+=2;checks+=2;
// Constructive split: cancel all surviving controls leaves only erased mask shift.
for(let e=0;e<3;e++)for(let v of W[e]){A(M(dot(f,v)-S.reduce((s,i)=>s+f[i]*v[i],0))===M(E.reduce((s,i)=>s+f[i]*v[i],0)));logicalChecks++}}
}
let fullChecks=0;for(let e=0;e<3;e++)for(let v of W[e])for(let x=0;x<3;x++){let a=0;for(let i of order)a=M(2*v[i]-a);A(a===e);let y=M(2*a-x);for(let i of [...order].reverse())a=M(2*v[i]-a);A(a===0&&y===M(2*e-x));fullChecks++}mediator.push({l,n,masks,stages:2*order.length+1,checks,fullChecks,reflections:2*order.length+1})}
// Fully transversal R between same-depth payload and clock blocks.
function transformed(c,k){let n=c.u.length,zero=Array(n).fill(0);let T=v=>v.map((x,i)=>i<k?M(2*v[i+n]-x):x);let transform=v=>[...T(v).slice(0,n),...v.slice(n)]; // clock unchanged
let L=[...c.L.map(w=>[...w,...zero]),...c.L.map(w=>[...zero,...w])].map(transform),U=[[...c.u,...zero],[...zero,...c.u]].map(transform);return {L,U}}
function choose(n,k,i=0,p=[]){if(!k)return [p];let out=[];for(let j=i;j<=n-k;j++)out.push(...choose(n,k-1,j+1,[...p,j]));return out}
let trans=[];
for(let l=1;l<=2;l++){let c=build(l),n=c.u.length,d=2**l,all=Array.from({length:2*n},(_,i)=>i),byW=Array.from({length:d+1},(_,w)=>choose(2*n,w));let out=[];
for(let k=0;k<=n;k++){let {L,U}=transformed(c,k),rows=[];for(let w=0;w<=d;w++){let good=0,bad=0;for(let E of byW[w]){let S=all.filter(i=>!E.includes(i));if(correct(L,U,E,S))good++;else bad++;}A(w>=d||bad===0);if(w===d)A(bad>0);rows.push({w,good,bad})}out.push({k,rows})}
trans.push({l,n,d,stages:out})}
// Mediator phase fault at compute/uncompute midpoint propagates exact logical Z into clock.
let phaseWitness=[];for(let l=1;l<=5;l++){let c=build(l),n=c.u.length;A(dot(c.f,c.u)===1&&c.L.every(w=>dot(c.f,w)===0));phaseWitness.push({l,n,logicalZWeight:c.f.filter(x=>x).length,reason:'Z on computed mediator produces omega^e and is invisible when it returns blank'})}
// Mixed erasure danger: each block separately has a correctable shape, but joint prefix may couple them.
const mask=v=>v.reduce((m,x,i)=>x?m|(1<<i):m,0),weight=v=>v.filter(x=>x!==0).length;
let mixed=[];
for(let l=1;l<=2;l++){let c=build(l),n=c.u.length,good=new Set();for(let m=0;m<2**n;m++){let {E,S}=subset(n,m);if(correct(c.L,[c.u],E,S))good.add(m)}let W=words(c,0),U=words(c,1).concat(words(c,2)),out=[];
for(let k=0;k<=n;k++){let min=Infinity,witness=null,malignant=0,checked=0;for(let w of W){if(!good.has(mask(w)))continue;for(let u of U){let v=u.map((x,i)=>i<k?M(2*w[i]-x):x);checked++;if(!good.has(mask(v)))continue;let cost=weight(v)+weight(w);malignant++;if(cost<min){min=cost;witness={payloadBefore:u,clockGauge:w,payloadAfter:v,erasedPayload:subset(n,mask(v)).E,erasedClock:subset(n,mask(w)).E}}}}
if(witness){let {L,U}=transformed(c,k),E=witness.erasedPayload.concat(witness.erasedClock.map(i=>i+n)),S=Array.from({length:2*n},(_,i)=>i).filter(i=>!E.includes(i));A(!correct(L,U,E,S),'witness verified')}
out.push({k,min:Number.isFinite(min)?min:null,witness,malignant,checked})}
mixed.push({l,n,stages:out})}
// Exact energy-conserving work register and shared-versus-fresh overlap certificate.
let energyPermChecks=0;
for(let N=1;N<=32;N++){let seen=new Set();function gate(x,c,n){let y=M(2*c-x),m=n+x-y;if(m<0||m>=N)return [x,c,n];return [y,c,m]}
for(let x=0;x<3;x++)for(let c=0;c<3;c++)for(let n=0;n<N;n++){let [y,d,m]=gate(x,c,n);A(y+m===x+n&&d===c);A(gate(y,d,m).join()=== [x,c,n].join());seen.add([y,d,m].join());energyPermChecks++}A(seen.size===9*N)}
let energy=[],energyPathChecks=0;
for(let l=1;l<=2;l++){let c=build(l),order=orders(c),hist=[],min=Infinity,max=-Infinity,counts={};for(let e=0;e<3;e++)for(let v of words(c,e))for(let x0=0;x0<3;x0++){
let a=0,x=x0,n=0,ws=[];function reflect(control,target){let z=target?a:x,y=M(2*control-z),w=z-y;ws.push(w);n+=w;if(target)a=y;else x=y;A(n===x0-x-a);min=Math.min(min,n);max=Math.max(max,n);energyPathChecks++}
for(let i of order)reflect(v[i],true);A(a===e);reflect(a,false);for(let i of [...order].reverse())reflect(v[i],true);A(a===0&&x===M(2*e-x0));A(n===x0-x&&n>=-2&&n<=2);hist.push({n,ws});counts[n]=(counts[n]||0)+1;
}
let comparisons=[];for(let W of [8,16,32,64]){let shared=0,fresh=0;for(let h of hist)for(let k of hist){shared+=1-Math.abs(h.n-k.n)/W;let p=1;for(let i=0;i<h.ws.length;i++)p*=1-Math.abs(h.ws[i]-k.ws[i])/W;fresh+=p}shared/=hist.length**2;fresh/=hist.length**2;let dif=0;for(let i=-2;i<=2;i++)for(let j=-2;j<=2;j++)dif+=(3-Math.abs(i))*(3-Math.abs(j))*Math.abs(i-j)/81;A(Math.abs(shared-(1-dif/W))<1e-10);comparisons.push({W,shared,fresh,meanAbsWorkDifference:dif})}
energy.push({l,min,max,paths:hist.length,counts,comparisons})}
console.log(JSON.stringify({mediator,marginalChecks,crossChecks,logicalChecks,trans,phaseWitness,mixed,energy,energyPermChecks,energyPathChecks},null,2));
