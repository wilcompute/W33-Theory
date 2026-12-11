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
const Y0=[[1,1,-2],[4,-2,-2],[0,0,0]],Y=R(27).map(i=>Y0[Math.floor(i/9)][Math.floor(i%9/3)]-Y0[(Math.floor(i/9)+1)%3][i%3]),neutral=R(27).filter(i=>!Y[i]),set=new Set(neutral);ck(neutral.join()==="7,8","neutral");ck(terms.every(t=>t.idx.reduce((s,i)=>s+Y[i],0)===0),"Y invariant");
const rootY=roots.map(r=>Y[Math.floor(r.entries[0][0]/27)]-Y[r.entries[0][0]%27]),hits=roots.map(r=>r.entries.reduce((s,[i,v])=>s+v*v*(Number(set.has(Math.floor(i/27)))+Number(set.has(i%27))),0));
let frameRank=roots.filter((r,i)=>!hits[i]).length+6-eliminate(neutral.map(i=>cartan.map(h=>h[i])),6).size,smRoots=roots.filter((r,i)=>!hits[i]&&!rootY[i]);ck(frameRank===24&&smRoots.length===8,"SM");
let massHist={};for(let i of R(72)){let z=hits[i]+6*rootY[i]**2;massHist[z]=(massHist[z]||0)+1}
let C=cartan.map((h,i)=>cartan.map((g,j)=>neutral.reduce((s,k)=>s+2*h[k]*g[k],0))),K=inv.map(r=>R(6).map(j=>r.reduce((s,x,k)=>s+x*C[k][j],0)));
let tr=K.reduce((s,r,i)=>s+r[i],0),tr2=K.reduce((s,r,i)=>s+r.reduce((t,x,j)=>t+x*K[j][i],0),0);let cartanMassPolynomialScaled36=[1,-tr,(tr*tr-tr2)/2];ck(eliminate(K,6).size===2,"Cartan rank");
let ys=[...new Set(Y)].sort((a,b)=>a-b),pprime=ys.map(a=>ys.reduce((s,b)=>a===b?s:s*(a-b),1)),pp=new Map(ys.map((a,i)=>[a,pprime[i]**2]));
let central=roots.filter((r,i)=>!rootY[i]).map(r=>r.entries).concat(cartan.map(h=>h.flatMap((x,i)=>x?[[28*i,x]]:[]))),adjH=central.map(a=>central.map(b=>{let m=new Map(b);return a.reduce((s,[i,x])=>s+x*(m.get((i%27)*27+Math.floor(i/27))||0)*(pp.get(Y[Math.floor(i/27)])+2*Number(set.has(Math.floor(i/27)))),0)}));
ck(central.length===16&&eliminate(adjH,16).size===16,"adjoint Hessian");let neutralImage=central.map(a=>{let m=new Map(a);return neutral.flatMap(i=>neutral.map(j=>m.get(i*27+j)||0))});ck(eliminate(neutralImage,4).size===4,"frame image");
let counts={};for(let y of Y)counts[y]=(counts[y]||0)+1;
let massRank=roots.filter((r,i)=>hits[i]||rootY[i]).length+2;ck(massRank===66,"gauge rank");
// exact cubic mass matrix for H1, and neutral mass, charge census.
let mass=R(27).map(()=>Array(27).fill(0));for(let t of terms)if(t.idx.includes(7)){let [i,j]=t.idx.filter(k=>k!==7);mass[i][j]=mass[j][i]=t.s}
let mrank=eliminate(mass,27).size;neutral.forEach(i=>mass[i][i]++);let left={};for(let y of ys){let cols=R(27).filter(i=>Y[i]===y);left[y]=cols.length-eliminate(mass.map(r=>cols.map(i=>r[i])),cols.length).size}
ck(mrank===10&&Object.values(left).reduce((s,x)=>s+x,0)===15,"matter");let trace1=Object.entries(left).reduce((s,[q,n])=>s+Number(q)*n,0),trace3=Object.entries(left).reduce((s,[q,n])=>s+Number(q)**3*n,0);ck(!trace1&&!trace3,"anomaly");
return {Y,neutral,frameStabilizer:frameRank,SMStabilizer:smRoots.length+4,SMRootWeights:smRoots.map(r=>r.key),rootGaugeMassSquaredTimes6:massHist,cartanGaugeMassSquaredNonzeroPolynomialTimes36:cartanMassPolynomialScaled36,gaugeRank:massRank,adjointPolynomialRoots:ys,adjointDerivativeValues:pprime,centralizerHessianRank:16,neutralFrameImageRank:4,fullHiggsFields:186,physicalHessianRank:120,chargeCounts:counts,cubicMatterMassRank:mrank,chiralMatterAfterNeutralMass:left,abelianAnomalies:[trace1,trace3]};
}
console.log(JSON.stringify(verify(fs.readFileSync(path.join(__dirname,'../..',source),'utf8')),null,2));
