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
const V=[0,4,8].map(k=>R(27).map(i=>Number(i===k))),outer=(a,b)=>a.flatMap(x=>b.map(y=>x*y)),sum=vs=>vs.reduce((a,b)=>a.map((x,i)=>x+b[i])),mu=project(sum(V.map(v=>outer(v,v))));ck(mu.every(x=>!x),"shared adjoint");
let per3=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],C=[];for(let {idx,s} of terms)for(let p of per3)C.push({i:idx[p[0]],j:idx[p[1]],k:idx[p[2]],s});
let val=C.reduce((s,t)=>s+t.s*V[0][t.i]*V[1][t.j]*V[2][t.k],0),grad=R(3).map(a=>R(27).map(i=>C.reduce((s,t)=>{let w=[t.i,t.j,t.k];return s+(w[a]===i?t.s*R(3).filter(b=>b!==a).reduce((p,b)=>p*V[b][w[b]],1):0)},0)));ck(val===1&&grad.every((v,i)=>v.every((x,j)=>x===V[i][j])),"polarized grad");
const tr=(x,y)=>x.reduce((z,t,i)=>z+t*y[(i%27)*27+Math.floor(i/27)],0),unit=R(27).map(i=>R(27).map(j=>Number(i===j))),X=R(162).map(i=>{let side=Math.floor(i/81),f=Math.floor(i%81/27),j=i%27;return side?outer(V[f],unit[j]):outer(unit[j],V[f])}),PX=X.map(project);
let cub=R(81).map(()=>Array(81).fill(0));for(let t of C){let w=[t.i,t.j,t.k];for(let a of R(3))for(let b of R(a)){let c=3-a-b;if(V[c][w[c]]){cub[27*a+w[a]][27*b+w[b]]+=t.s;cub[27*b+w[b]][27*a+w[a]]+=t.s}}}
let ranks=[];for(let lam of [0,1,2,3,6,12,36]){let E=R(171).map(()=>Array(171).fill(0));for(let i of R(162))for(let j of R(162)){let side=Math.floor(i/81),side2=Math.floor(j/81);E[i][j]=-tr(X[i],PX[j])+(side===side2?lam*cub[i%81][j%81]:-(i%81===j%81?lam:0))}
for(let a of R(3))for(let b of R(3))for(let j of R(27)){let k=162+a*3+b;E[k][27*b+j]=E[27*b+j][k]=36*V[a][j];E[k][81+27*a+j]=E[81+27*a+j][k]=36*V[b][j]}
let rank=eliminate(E,171).size;ranks.push({lambda:lam+"/36",rank,nullity:171-rank,physicalQuadraticNullity:171-rank-50})}
const act=(t,v)=>R(27).map(i=>R(27).reduce((z,j)=>z+t[i*27+j]*v[j],0)),transpose=t=>R(729).map(i=>t[(i%27)*27+Math.floor(i/27)]),kills=t=>V.every(v=>act(t,v).every(x=>!x)&&act(transpose(t),v).every(x=>!x)),rts=roots.filter((r,i)=>kills(basis[i])),cartanRank=6-eliminate(V.flatMap(v=>R(27).filter(i=>v[i]).map(i=>cartan.map(h=>h[i]))),6).size;
let action=basis.map(t=>V.flatMap(v=>act(t,v).concat(act(transpose(t),v)))),broken=eliminate(action,162).size;ck(broken===50&&rts.length===24&&cartanRank===4,"D4");
let D4=[];for(let i of R(4))for(let j of R(i))for(let a of [-1,1])for(let b of [-1,1])D4.push(R(4).map(k=>k===i?a:k===j?b:0));let dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),A2=0,orth=0;for(let a of D4)for(let b of D4)if(dot(a,b)===-1){A2++;orth+=D4.filter(c=>!dot(a,c)&&!dot(b,c)).length}ck(!orth,"no A2+A1");
return {frameIndices:[0,4,8],polarizedCubicValue:val,sharedMomentZero:true,Fflat:"S=-lambda I3, Phi=0",brokenGaugeRank:broken,unbrokenRootCount:rts.length,unbrokenCartanRank:cartanRank,unbrokenRootWeights:rts.map(r=>r.key),effectiveHessianRanks:ranks,D4OrderedA2Pairs:A2,orthogonalA1Roots:orth};}

console.log(JSON.stringify(verify(fs.readFileSync(path.join(__dirname,'../..',source),'utf8')),null,2));
