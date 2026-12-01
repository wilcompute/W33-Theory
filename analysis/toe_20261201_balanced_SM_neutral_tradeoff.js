const D=require('../data/explore_pass12763_round.json');
function run(c){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),mod=x=>(x%3+3)%3,dot=(a,b)=>mod(sum(a.map((v,i)=>v*b[i]))),wt=a=>a.filter(Boolean).length,ok=(x,m)=>{if(!x)throw Error(m)},comb=(a,k)=>k===0?[[]]:a.length<k?[]:comb(a.slice(1),k-1).map(x=>[a[0],...x]).concat(comb(a.slice(1),k)),W=I(32).map(i=>I(5).map(j=>(i>>(4-j))&1?-1:1)).filter(w=>w.filter(x=>x<0).length%2===0).slice(1),G=I(4).map(j=>W.map((w,i)=>c[i]*(1-w[j])/2));
function span(A){let R=[I(15).map(()=>0)];for(let a of A)R=R.flatMap(r=>I(3).map(k=>r.map((v,i)=>mod(v+k*a[i]))));return R}
let old=span(G),low=[];for(let k of [1,2,3])for(let sp of comb(I(15),k))for(let mask of I(2**k)){let a=I(15).map(()=>0);sp.forEach((v,j)=>a[v]=1+((mask>>j)&1));low.push(a)}
let logs=low.filter(a=>G.every(r=>dot(r,a)===0)&&dot(c,a)===1),hol=logs.filter(a=>wt(a)===3&&a.every(x=>x!==2)&&I(5).every(j=>sum(a.map((v,i)=>v*W[i][j]))===-1));
ok(logs.length===25&&hol.length===4,"old logical census "+logs.length+" "+hol.length);
const charges=w=>[w[0]-w[1],w[0]+w[1]-2*w[2],w[3]-w[4],2*(w[0]+w[1]+w[2])-3*(w[3]+w[4])];
let neutral=logs.filter(a=>I(4).every(j=>sum(a.map((v,i)=>(v===2?-1:v)*charges(W[i])[j]))===0));ok(neutral.length===7,"neutral "+neutral.length);
let rows=[],census={};for(let a of low.filter(a=>wt(a)===3&&hol.every(v=>dot(a,v)===1))){let r=c.map((v,i)=>mod(v-a[i]));let test=logs.filter(v=>dot(r,v)===0);let d=Math.min(...old.flatMap(b=>I(3).map(k=>wt(c.map((z,i)=>mod(z+b[i]+k*r[i]))))));if(d!==3)continue;let X=[...G,r,c],unweighted=X.map(r=>r.map((v,i)=>mod(v*c[i]))),tri=0;for(let i=0;i<6;i++)for(let j=i;j<6;j++)for(let k=j;k<6;k++)if(i!==5&&mod(sum(c.map((v,l)=>v*unweighted[i][l]*unweighted[j][l]*unweighted[k][l]))))tri++;
let n=neutral.filter(v=>dot(r,v)===0).length,key=n+","+tri;census[key]=(census[key]||0)+1;rows.push({a,r,preserved:test.length,neutral:n,tri})}
rows.sort((a,b)=>b.neutral-a.neutral||b.preserved-a.preserved||a.tri-b.tri);let best=rows[0];return {neutral,counts:census,best,allSeven:rows.filter(r=>r.neutral===7).length,triorthogonal:rows.filter(r=>r.tri===0).length,scope:"Exhaustive weight-three conjugate representatives for one added CSS check, four holomorphic classes preserved. Neutrality uses the original SM Cartan charges, not full non-Abelian gauge intertwining. No claim of optimality among all CSS codes."}}

console.log(JSON.stringify(run(D.sm_code.coefficients),null,2));
