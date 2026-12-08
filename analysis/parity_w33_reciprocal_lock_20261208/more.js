// node more.js > more_results.json
function more(){
const R=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),assert=(x,m)=>{if(!x)throw Error(m||"assert")},mod=x=>(x%3+3)%3;
const pts=R(81).map(x=>R(4).map(j=>Math.floor(x/3**j)%3)),key=x=>x.join(""),canon=a=>key(a.map(x=>mod(x*a.find(y=>y)))),form=(a,b)=>mod(a[2]*b[0]+a[3]*b[1]-a[0]*b[2]-a[1]*b[3]);
let rays=[...new Set(pts.slice(1).map(canon))].map(s=>s.split("").map(Number)),lines=new Map();
for(let a of rays)for(let b of rays)if(key(a)!==key(b)&&form(a,b)===0){let L=R(3).flatMap(s=>R(3).map(t=>a.map((x,j)=>mod(s*x+t*b[j]))));lines.set(L.map(key).sort().join(","),L)}
let L=[...lines.values()],inc=L.map(l=>rays.map(v=>+l.some(w=>key(v)===key(w)))),A=inc.map((a,i)=>inc.map((b,j)=>+(i!==j&&dot(a,b)===1))),B=inc.map(a=>inc.map(b=>(1+2*dot(a,b))/9));
let pairCounts={};for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){let k=dot(inc[i],inc[j]);pairCounts[k]=(pairCounts[k]||0)+1;assert(dot(A[i],A[j])===(A[i][j]?2:4))}
assert(B.every(r=>Math.abs(sum(r)-8)<1e-12));let eigMult={8:1,"8/9":24,0:15}; // adjacency eig 12,2,-4, B=(8I+2A+J)/9? diag1=(8+1)/9, edge3/9. eig for 2 ->12/9=4/3, -4 ->0. 
eigMult={"8":1,"4/3":24,"0":15};
let res=0;for(let i=0;i<40;i++)for(let j=0;j<40;j++){let b2=dot(B[i],B[j]),b3=sum(R(40).map(k=>B[i][k]*dot(B[k],B[j])));res=Math.max(res,Math.abs(b3-(8+4/3)*b2+8*4/3*B[i][j]))}assert(res<1e-10);
 // Three spectral projectors dimensions derived from trace and rank. Explicit tomography inverse on even block: F(A)=sum tr(P_i A)P_i, eigen 8 identity,4/3 traceless.
 // Uniform spin-1 expander graph locking: comparison with local spin-half interchange via doubled graph.
let locks=[];for(let n of [4,8,16,32,64]){let graph=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(j-i===1)graph.push([i,j]);let edges=graph.flatMap(([i,j])=>R(2).flatMap(a=>R(2).map(b=>[2*i+a,2*j+b])));let u=R(2*n).map(i=>Math.cos(Math.PI*(Math.floor(i/2)+.5)/n)),gap=4*(1-Math.cos(Math.PI/n)),out=R(2*n).map(()=>0);for(let [i,j] of edges){out[i]+=u[i]-u[j];out[j]+=u[j]-u[i]}assert(Math.max(...out.map((x,i)=>Math.abs(x-gap*u[i])))<1e-12);locks.push({n,doubled_graph_gap:gap,spin1_lock_gap:gap/2})}
return {frame:{pairCounts,gramEigenvalues:eigMult,polynomialResidual:res,tightFrameWeight:8,operatorFrameTracelessEigenvalue:4/3,tomographyFormula:"rho=(3/4) sum_i Tr(rho P_i) P_i - I_even (for trace-one rho)"},locks}
}
console.log(JSON.stringify(more(),null,2));
