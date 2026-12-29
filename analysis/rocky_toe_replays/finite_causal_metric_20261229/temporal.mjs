// Exact GF(3) orbit and erasure census for native sequential collision gates.
const assert=(x,s)=>{if(!x)throw Error(s)};
const mod=x=>((x%3)+3)%3;
const dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0));
const rank=(rows,n)=>{let a=rows.map(r=>r.map(mod));let k=0;for(let j=0;j<n&&k<a.length;j++){let i=a.findIndex((r,i)=>i>=k&&r[j]!==0);if(i<0)continue;[a[i],a[k]]=[a[k],a[i]];let z=a[k][j];a[k]=a[k].map(x=>mod(z*x));for(i=0;i<a.length;i++)if(i!==k&&a[i][j]){let z=a[i][j];a[i]=a[i].map((x,l)=>mod(x-z*a[k][l]));}k++}return k};
const tensors=(a,b)=>a.flatMap(x=>b.map(y=>mod(x*y)));
function build(l){if(l===1)return {u:[1,2,0],L:[[1,1,1]],f:[2,1,0]};let c=build(l-1),n=c.u.length;return {u:tensors([1,2,0],c.u),f:tensors([2,1,0],c.f),L:[[...c.u,...c.u,...c.u],...[0,1,2].flatMap(i=>c.L.map(r=>Array.from({length:3*n},(_,j)=>Math.floor(j/n)===i?r[j%n]:0)))]}}
function baseCorrect(c,E){const n=c.u.length,S=Array.from({length:n},(_,i)=>i).filter(i=>!E.includes(i));const proj=(v,I)=>I.map(i=>v[i]); let LS=c.L.map(v=>proj(v,S)),LE=c.L.map(v=>proj(v,E)); // erased set cannot distinguish logical computational or phase information
return rank([...LS,proj(c.u,S)],S.length)>rank(LS,S.length)&&rank([...LE,proj(c.u,E)],E.length)===rank(LE,E.length)}
function intermediate(c,E,f){const S=Array.from({length:c.u.length},(_,i)=>i).filter(i=>!E.includes(i));const M=S.map(i=>c.L.map(v=>v[i]));return rank([...M,c.L.map(v=>dot(f,v))],c.L.length)===rank(M,c.L.length)}
function perms(a){if(!a.length)return [[]];return a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(r=>[x,...r]))}
function prefixes(c,order){let f=Array(c.u.length).fill(0),out=[f];for(const j of order){f=f.map(x=>mod(-x));f[j]=mod(f[j]+2);out.push(f)}assert(f.every((x,i)=>x===c.f[i]),"final functional");return out}
const choices=c=>[1,2].map(x=>c.f.map((v,i)=>v===x?i:-1).filter(i=>i>=0));
const masks=n=>Array.from({length:2**n},(_,m)=>Array.from({length:n},(_,i)=>i).filter(i=>m>>i&1));
let results={};
for(let l of [1,2]){let c=build(l),n=c.u.length;assert(dot(c.f,c.u)===1&&c.L.every(v=>dot(c.f,v)===0),"logical functional");let E=masks(n).filter(E=>baseCorrect(c,E));let [A,B]=choices(c);let orders=[];for(let a of perms(A))for(let b of perms(B)){let order=a.flatMap((v,i)=>[v,b[i]]),F=prefixes(c,order);let counts=F.map(f=>Array.from({length:n+1},(_,w)=>E.filter(e=>e.length===w&&intermediate(c,e,f)).length));orders.push({order,counts,allMasks:counts.map(a=>a.reduce((s,v)=>s+v,0)),guaranteed:counts.map(a=>a.slice(0,2**l).reduce((s,v)=>s+v,0))});}
results[l]={n,baseCorrect:E.length,orders};}

// Dynamic count over a ternary concatenation tree, using the six F3^2 subspaces.
const subspace=(pairs)=>pairs.reduce((m,[x,y])=>m|(1<<(3*x+y)),0);
const has=(m,x,y)=>(m>>(3*x+y)&1)!==0;
const cache=new Map();
function treeCounts(f){
const key=f.join("");if(cache.has(key))return cache.get(key);
let ans=new Map();
const put=(state,w,v)=>{if(!ans.has(state))ans.set(state,Array(f.length+1).fill(0n));ans.get(state)[w]+=v};
if(f.length===1){put(2*1+1,0,1n);put(2*subspace([0,1,2].map(x=>[x,mod(x*f[0])])),1,1n)}
else{
let n=f.length/3, A=treeCounts(f.slice(0,n)),B=treeCounts(f.slice(n,2*n)),C=treeCounts(f.slice(2*n,3*n));
for(let [sa,wa] of A)for(let [sb,wb] of B)for(let [sc,wc] of C){
const s=[sa,sb,sc],ms=s.map(x=>x>>1),ss=s.map(x=>x&1),pairs=[];
let comp=false;
for(let e=0;e<3;e++)for(let a=0;a<3;a++){
let es=[mod(a+e),mod(a-e),a];
if(e===1&&es.every((x,i)=>x===0||ss[i]))comp=true;
for(let x=0;x<3;x++)for(let y=0;y<3;y++)for(let z=0;z<3;z++)
if(has(ms[0],es[0],x)&&has(ms[1],es[1],y)&&has(ms[2],es[2],z))pairs.push([e,mod(x+y+z)]);
}
let st=2*subspace(pairs)+(comp?1:0);
for(let i=0;i<=n;i++)if(wa[i])for(let j=0;j<=n;j++)if(wb[j])for(let k=0;k<=n;k++)if(wc[k])put(st,i+j+k,wa[i]*wb[j]*wc[k])
}
}
cache.set(key,ans);return ans}
function countTree(f){let n=f.length,good=Array(n+1).fill(0n),bad=Array(n+1).fill(0n);for(let [s,v] of treeCounts(f)){let m=s>>1,comp=s&1,logicalE=[1,2].some(e=>[0,1,2].some(z=>has(m,e,z)));if(!comp||logicalE)continue;let arr=(has(m,0,1)||has(m,0,2))?bad:good;v.forEach((x,i)=>arr[i]+=x)}return {good,bad}}
const sum=a=>a.reduce((x,y)=>x+y,0n);
results.recursive=[];
for(let l=1;l<=5;l++){let c=build(l),n=c.u.length;let [A,B]=choices(c),order=A.flatMap((v,i)=>[v,B[i]]),F=prefixes(c,order),counts=F.map(f=>countTree(f));let row={level:l,n,order,stages:counts.map(({good,bad},i)=>({stage:i,good:String(sum(good)),bad:String(sum(bad)),guaranteedBad:String(sum(bad.slice(0,2**l))),minimumBad:bad.findIndex(x=>x>0n)}))};results.recursive.push(row);
if(l<=2)for(let i=0;i<F.length;i++)assert(String(sum(counts[i].good))===String(results[l].orders[0].allMasks[i]),"DP vs exhaustive");
assert(counts.every(({good,bad})=>sum(good)+sum(bad)===2n**BigInt(n-1)),"self-dual threshold masks");
}
// A concrete bad-erasure witness: gauge shift w on first inner block, at stage 1.
let c=build(2),F=prefixes(c,[0,1,4,3]),w=[1,1,1,0,0,0,0,0,0];
assert(dot(F[1],w)===2&&baseCorrect(c,[0,1,2]),"bad erased block witness");
results.badErasureWitness={erased:[0,1,2],gaugeShift:w,phaseShift:dot(F[1],w),classification:"erased shift eigenvalues distinguish all three payload Fourier states"};
for(let row of results.recursive){for(let t of row.stages){let k=t.stage,r=0;if(k===0||k%2**(row.level-1)===0){assert(t.minimumBad===-1,"checkpoint");continue}while(k%2===0){k/=2;r++}assert(t.minimumBad===3*2**r,"dyadic bad-erasure distance");}}
console.log(JSON.stringify(results,null,2));
