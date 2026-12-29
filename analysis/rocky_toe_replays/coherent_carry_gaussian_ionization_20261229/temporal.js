const A=x=>{if(!x)throw Error("assert")},pop=x=>{let n=0;for(;x;x&=x-1)n++;return n};
function graph(m,mode,weights,cap=Infinity){let n=2*m,pred=Array(n).fill(0);for(let i=0;i<m;i++)pred[2*i+1]|=1<<(2*i);
if(mode==="barrier")for(let i=0;i<m;i++)for(let j=0;j<m;j++)pred[2*i+1]|=1<<(2*j);
if(mode==="serial")for(let i=1;i<m;i++)pred[2*i]|=1<<(2*i-1);
let succ=Array(n).fill(0);for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(pred[i]&(1<<j))succ[j]|=1<<i;
const load=s=>weights.reduce((w,a,i)=>w+(((s>>(2*i))&3)===1?a:0),0),F=(1<<n)-1;
let seen=new Set([0]),edges=new Map,dp=new Map([[0,0]]),queue=[0];for(let k=0;k<queue.length;k++){let s=queue[k],E=[];
for(let i=0;i<n;i++){let bit=1<<i;if(s&bit||((s&pred[i])!==pred[i])||(s&succ[i]))continue;let t=s|bit;if(load(t)>cap)continue;E.push(t);let c=Math.max(dp.get(s),load(t));if(!dp.has(t)||c<dp.get(t))dp.set(t,c);if(!seen.has(t)){seen.add(t);queue.push(t)}}edges.set(s,E)}
// queue sorted by rank, forward monotone; backward removal obeys neighbor predicate
for(let [s,E]of edges)for(let t of E){let i=Math.log2(s^t);A((t&pred[i])===pred[i]&&!(t&succ[i]));}
return {seen,edges,load,opt:dp.get(F),worst:Math.max(...[...seen].map(load)),F}}
let cases=[];
for(let m=1;m<=6;m++){let w=Array.from({length:m},(_,i)=>i%2+1);
for(let mode of ["free","barrier","serial"]){let g=graph(m,mode,w);A(g.seen.size===(mode==="free"?3**m:mode==="barrier"?2**(m+1)-1:2*m+1));A(g.opt===(mode==="barrier"?w.reduce((a,b)=>a+b):Math.max(...w)));A(g.worst===(mode==="serial"?Math.max(...w):w.reduce((a,b)=>a+b)));cases.push({m,mode,states:g.seen.size,opt:g.opt,worst:g.worst})}
let u=graph(m,"free",Array(m).fill(1),1);A(u.seen.size===2**m+m*2**(m-1));A(u.opt===1&&u.worst===1);
// verify symmetric quotient edge counts in both directions.
const cls=s=>{let d=0,a=0;for(let i=0;i<m;i++){let p=(s>>(2*i))&3;if(p===3)d++;if(p===1)a++;}return 2*d+a};
let sizes=Array(2*m+1).fill(0),up=Array(2*m).fill(0);
for(let s of u.seen)sizes[cls(s)]++;
for(let [s,E]of u.edges)for(let t of E){let p=cls(s);A(cls(t)===p+1);up[p]++}
let quotientSq=up.map((x,i)=>x*x/(sizes[i]*sizes[i+1]));
for(let d=0;d<m;d++){A(quotientSq[2*d]===m-d&&quotientSq[2*d+1]===d+1);
A(quotientSq[2*d]*2*(2*d+1)===(2*d+1)*(2*m-2*d));
A(quotientSq[2*d+1]*2*(2*m-2*d-1)===(2*d+2)*(2*m-2*d-1))}
cases.push({m,mode:"semaphore",states:u.seen.size,opt:u.opt,worst:u.worst,quotientSq})}
console.log(JSON.stringify({cases,ordinaryUncappedAllOpenAtHalf:"2^-m",semaphoreUniformM2Spectrum:[-2,-Math.sqrt(2),0,Math.sqrt(2),2],counterRepair:"spin-m PST"}));
