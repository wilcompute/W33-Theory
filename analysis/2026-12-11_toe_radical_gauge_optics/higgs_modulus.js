const fs=require('fs'),path=require('path');
const source="analysis/2026-12-10_toe_hidden_graph_recoupling/mass_dimension_results.json";
function verify(d){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},terms=JSON.parse(d).massMatch.cubicTerms,w=[[1,0],[0,1],[-1,-1]],weights=R(27).map(x=>{let a=Math.floor(x/9),i=Math.floor(x%9/3),j=x%3,v=Array(6).fill(0);for(let k of R(2)){v[2*a+k]+=w[i][k];v[2*((a+1)%3)+k]-=w[j][k]}return v}),groups=new Map();
for(let i of R(27))for(let j of R(27)){let key=weights[i].map((x,k)=>x-weights[j][k]).join();if(!groups.has(key))groups.set(key,[]);groups.get(key).push([i,j])}
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a}
function eliminate(A,n){let P=new Map();for(let row of A){let v=row.map(BigInt);for(let k of R(n))if(v[k]){if(P.has(k)){let p=P.get(k),a=v[k],b=p[k];v=v.map((x,i)=>b*x-a*p[i]);let g=v.reduce(gcd,0n);if(g)v=v.map(x=>x/g)}else{P.set(k,v);break}}}return P}
function kernel1(P,n){let free=R(n).filter(i=>!P.has(i));ck(free.length===1,"kernel1");let x=Array(n).fill(0n);x[free[0]]=1n;for(let k of R(n).reverse())if(P.has(k)){let v=P.get(k),s=v.reduce((s,y,i)=>s+(i>k?y*x[i]:0n),0n);let a=v[k];x=x.map(z=>z*a);x[k]=-s;let g=x.reduce(gcd,0n);if(g)x=x.map(z=>z/g)}return x.map(Number)}
let roots=[],cartan=R(6).map(k=>R(27).map(i=>weights[i][k])),zeroKey="0,0,0,0,0,0",rankChecks=0;
for(let [key,pairs] of groups){let eq=new Map();for(let [l,[i,j]] of pairs.entries())for(let t of terms)if(t.idx.includes(i)){let a=t.idx.map(x=>x===i?j:x).sort((a,b)=>a-b).join();if(!eq.has(a))eq.set(a,Array(pairs.length).fill(0));eq.get(a)[l]+=t.s}let A=[...eq.values()],P=eliminate(A,pairs.length),nullity=pairs.length-P.size;rankChecks++;
if(key===zeroKey){ck(nullity===6&&eliminate(cartan,27).size===6&&cartan.every(x=>A.every(r=>r.reduce((s,v,i)=>s+v*x[i],0)===0)),"Cartan");continue}
if(!nullity)continue;ck(nullity===1,"root");let x=kernel1(P,pairs.length);ck(A.every(r=>r.reduce((s,v,i)=>s+v*x[i],0)===0),"exact root");roots.push({key,entries:pairs.map(([i,j],k)=>[i*27+j,x[k]]).filter(x=>x[1])})}
ck(roots.length===72,"roots");let normHist={};for(let r of roots){let n=r.entries.reduce((s,x)=>s+x[1]**2,0);normHist[n]=(normHist[n]||0)+1;ck(36%n===0,"scale")}
const P=R(729).map(()=>new Int32Array(729));for(let r of roots){let norm=r.entries.reduce((s,x)=>s+x[1]**2,0);for(let [i,a] of r.entries)for(let [j,b] of r.entries)P[i][j]+=36/norm*a*b}
// Cartan Gram = 6 copies of? solve integer inverse via rational fraction, reconstruct exact.
let G=cartan.map(x=>cartan.map(y=>x.reduce((s,v,i)=>s+v*y[i],0))),A=G.map((r,i)=>r.concat(R(6).map(j=>i===j?36:0)).map(BigInt));
for(let i of R(6)){let j=A.findIndex((r,j)=>j>=i&&r[i]);ck(j>=0,"inverse");[A[i],A[j]]=[A[j],A[i]];for(let k of R(6))if(k!==i&&A[k][i]){let a=A[k][i],b=A[i][i];A[k]=A[k].map((x,l)=>b*x-a*A[i][l]);let g=A[k].reduce(gcd,0n);A[k]=A[k].map(x=>x/g)}}
let inv=A.map((r,i)=>r.slice(6).map(x=>{ck(x%r[i]===0n,"integer inverse");return Number(x/r[i])}));ck(G.every((r,i)=>R(6).every(j=>r.reduce((s,x,k)=>s+x*inv[k][j],0)===(i===j?36:0))),"inverse check");
for(let i of R(27))for(let j of R(27))P[28*i][28*j]=R(6).reduce((s,k)=>s+R(6).reduce((t,l)=>t+cartan[k][i]*inv[k][l]*cartan[l][j],0),0);
let sparse=P.map(r=>Array.from(r.entries()).filter(x=>x[1])),basis=roots.map(r=>{let a=Array(729).fill(0);for(let [i,x] of r.entries)a[i]=x;return a}).concat(cartan.map(r=>R(729).map(i=>i%28===0?r[i/28]:0))),project=x=>sparse.map(r=>r.reduce((s,[i,v])=>s+v*x[i],0));
ck(basis.every(v=>project(v).every((x,i)=>x===36*v[i])),"projection on basis");ck(P.every((r,i)=>r[i]>=0)&&P.reduce((s,r,i)=>s+r[i],0)===36*78,"trace");
let v=R(27).map(i=>[0,4,8].includes(i)?1:0),outer=v.flatMap(a=>v.map(b=>a*b)),mu=project(outer);ck(mu.every(x=>!x),"moment");
let grad=x=>{let z=Array(27).fill(0);for(let {idx:a,s} of terms)for(let i of R(3))z[a[i]]+=s*x[a[(i+1)%3]]*x[a[(i+2)%3]];return z};
ck(grad(v).every((x,i)=>x===v[i]),"cubic gradient");
let H=R(27).map(()=>Array(27).fill(0));for(let {idx:a,s} of terms)for(let i of R(3)){let j=a[(i+1)%3],k=a[(i+2)%3];H[j][k]+=s*v[a[i]];H[k][j]+=s*v[a[i]]}
let a=R(27).map(i=>R(729).map(j=>Math.floor(j/27)===i?v[j%27]:0)),b=R(27).map(i=>R(729).map(j=>j%27===i?v[Math.floor(j/27)]:0)),tr=(x,y)=>x.reduce((z,t,i)=>z+t*y[(i%27)*27+Math.floor(i/27)],0),pa=a.map(project),pb=b.map(project),ranks=[];
for(let lam of [0,1,2,3,4,6,12,36]){ // lambda=lam/36; S=-lambda
let E=R(55).map(()=>Array(55).fill(0));for(let i of R(27))for(let j of R(27)){E[i][j]=-tr(a[i],pa[j])+lam*H[i][j];E[i+27][j+27]=-tr(b[i],pb[j])+lam*H[i][j];E[i][j+27]=E[j+27][i]=-(i===j?lam:0)-tr(a[i],pb[j])}for(let i of R(27))E[i][54]=E[54][i]=E[i+27][54]=E[54][i+27]=36*v[i];
let rank=eliminate(E,55).size,t=v.concat(v.map(x=>-x),[0]),scaleRayleigh=E.reduce((s,r,i)=>s+t[i]*r.reduce((q,x,j)=>q+x*t[j],0),0)/6/36;ranks.push({lambda:lam+"/36",rank,physicalNullity:55-rank-26,scalingHessianRayleigh:scaleRayleigh})}
const act=(t,v)=>R(27).map(i=>R(27).reduce((z,j)=>z+t[i*27+j]*v[j],0)),transpose=t=>R(729).map(i=>t[(i%27)*27+Math.floor(i/27)]),orbit=vs=>eliminate(basis.map(t=>vs.flatMap(v=>act(t,v).concat(act(transpose(t),v)))),54*vs.length).size;
let bg=[{name:"coordinate",v:R(27).map(i=>Number(i===0))},{name:"diagonal unequal",v:R(27).map(i=>i===0?1:i===4?2:i===8?3:0)},{name:"deterministic dense",v:R(27).map(i=>((i*i+3*i+7)%11)-5)},{name:"coordinate B",v:R(27).map(i=>Number(i===9))}];
let pairs=bg.map(x=>({name:x.name,broken:orbit([v,x.v]),unbroken:78-orbit([v,x.v])}));
return {cubicPerturbation:ranks,pairedHiggsStabilizers:pairs,rankThreeMomentZero:true};}

console.log(JSON.stringify(verify(fs.readFileSync(path.join(__dirname,'../..',source),'utf8')),null,2));
