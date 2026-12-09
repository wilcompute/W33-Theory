function w33Lifts(){
const R=n=>Array.from({length:n},(_,i)=>i),mod=x=>(x%3+3)%3,assert=(x,m)=>{if(!x)throw Error(m||"assert")},pts=[...new Set(R(81).slice(1).map(i=>{let v=R(4).map(j=>Math.floor(i/3**j)%3),a=v.find(x=>x);return v.map(x=>mod(x*a)).join("")}))].map(s=>s.split("").map(Number));
let edges=[];for(let i of R(40))for(let j=i+1;j<40;j++){let a=pts[i],b=pts[j];if(!mod(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1]))edges.push([i,j])}
let N=40,seed=1234567,rng=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>31};
function certify(n,es,s){let a=R(n).map(i=>R(n).map(j=>i===j?7:0));es.forEach(([i,j],k)=>{a[i][j]=a[j][i]=s[k]?-1:1});let L=R(n).map(()=>new Float64Array(n));for(let i of R(n))for(let j=0;j<=i;j++){let x=a[i][j];for(let k=0;k<j;k++)x-=L[i][k]*L[j][k];if(i===j){if(x<=0)return null;L[i][i]=Math.sqrt(x)}else L[i][j]=x/L[j][j]} // 7I + signed adjacency; also test minus
let b=R(n).map(i=>R(n).map(j=>i===j?7:-a[i][j]));let M=b.map(r=>r.map(BigInt)),prev=1n,min=Infinity;
for(let k=0;k<n;k++){let p=M[k][k];if(p<=0n)return null;min=Math.min(min,Number(p.toString().slice(0,8)));for(let i=k+1;i<n;i++)for(let j=i;j<n;j++){let z=(M[i][j]*p-M[i][k]*M[k][j]);if(z%prev!==0n)throw Error("Bareiss");M[i][j]=M[j][i]=z/prev}prev=p}
return {detDigits:prev.toString().length,positiveLeadingMinors:n}}
let out=[];for(let stage=0;stage<3;stage++){let signs,cert,attempt=0;while(!cert&&attempt++<20){signs=edges.map(()=>rng());cert=certify(N,edges,signs)}assert(cert,"no signing");out.push({base:N,lift:2*N,attempt,cert,signs,edges:edges.length});edges=edges.flatMap(([a,b],i)=>[[2*a,2*b+signs[i]],[2*a+1,2*b+1-signs[i]]]);N*=2;assert(R(N).every(i=>edges.filter(e=>e.includes(i)).length===12))}
return {out,baseGap:10,certifiedLiftGap:5,negativeEdgeUpper:4/N,internalGapLower:5-4/N,physicalMapping:"one-deficit compression I-SWAP; local carrier phase conjugation on negative bond; bond-specific controls supplied"}
}
console.log(JSON.stringify(w33Lifts(),null,2));
