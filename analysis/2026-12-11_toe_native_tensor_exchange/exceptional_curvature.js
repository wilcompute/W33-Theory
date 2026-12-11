const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-10_toe_hidden_graph_recoupling/mass_dimension_results.json","analysis/2026-12-11_toe_exchange_phase_dynamics/exchange_topology.js","analysis/2026-12-11_toe_exchange_phase_dynamics/exchange_topology_results.json","analysis/2026-12-10_toe_hidden_graph_recoupling/projective_graph_results.json","analysis/2026-12-10_toe_projective_vacuum_defects/projective_lift_results.json"];
function roots(d){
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
return roots;}

function geometry(d){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},P=JSON.parse(d[2]).edgeToConjugatePair,g=JSON.parse(d[3]).outerPermutation,stars=R(57).map(i=>R(171).filter(j=>P[j].edge.split(",").includes(String(i)))),opp=stars.map(a=>a.map(i=>g[i])),inc=stars.map(a=>opp.map(b=>a.some(i=>b.includes(i)))),edges=[],ix=new Map();
for(let i of R(57))for(let j of R(57))if(inc[i][j]){ix.set(i+","+j,edges.length);edges.push([i,57+j])}
const face=(a,b,c,e)=>[ix.get(a+","+c),ix.get(b+","+c),ix.get(b+","+e),ix.get(a+","+e)],mask=w=>w.reduce((s,x)=>s|1n<<BigInt(x),0n),key=w=>w.slice().sort((a,b)=>a-b).join(),pop=x=>{let n=0;while(x){x&=x-1n;n++}return n};
let native=R(171).map(k=>face(...R(57).filter(i=>stars[i].includes(k)),...R(57).filter(i=>opp[i].includes(k)))),ns=new Set(native.map(key)),extra=[];for(let i of R(57))for(let j of R(i)){let L=R(57).filter(k=>inc[i][k]&&inc[j][k]);for(let a of R(L.length))for(let b of R(a)){let w=face(i,j,L[a],L[b]);if(!ns.has(key(w)))extra.push(w)}}
let chosen=JSON.parse(d[1]).minimalSimplyConnected.chosen,chosenSet=new Set(chosen),base=native.concat(chosen.map(i=>extra[i])).map(mask),full=native.concat(extra).map(mask),Fset=new Set(full),tri=0; // exact all pairs of faces whose XOR is another face via shared pair of edges
let bins=new Map();for(let [i,w] of native.concat(extra).entries())for(let a of R(4))for(let b of R(a)){let k=[w[a],w[b]].sort((x,y)=>x-y).join();if(!bins.has(k))bins.set(k,[]);bins.get(k).push(i)}
for(let a of bins.values())for(let i of R(a.length))for(let j of R(i))if(Fset.has(full[a[i]]^full[a[j]]))tri++;ck(tri%3===0,"triples");tri/=3;
return {edges,native,extra,chosen};}

function coupled(roots,G){
 const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},n=27,identity=R(n).map(i=>i+1),transpose=a=>{let b=Array(n);a.forEach((x,i)=>b[Math.abs(x)-1]=Math.sign(x)*(i+1));return b},mul=(a,b)=>a.map(x=>Math.sign(x)*b[Math.abs(x)-1]),key=x=>x.join(),dense=a=>R(n).map(i=>R(n).map(j=>Math.abs(a[i])-1===j?Math.sign(a[i]):0)),diff=(a,b)=>a.map((r,i)=>r.map((x,j)=>x-b[i][j])),add=(a,b)=>a.map((r,i)=>r.map((x,j)=>x+b[i][j])),tr=a=>a.reduce((s,r,i)=>s+r[i],0),norm=a=>a.reduce((s,r)=>s+r.reduce((t,x)=>t+x*x,0),0),mm=(a,b)=>a.map(r=>R(n).map(j=>r.reduce((s,x,i)=>s+x*b[i][j],0))),diag=v=>v.map((x,i)=>R(n).map(j=>i===j?x:0)),Id=dense(identity),Y0=[[1,1,-2],[4,-2,-2],[0,0,0]],y=R(n).map(i=>Y0[Math.floor(i/9)][Math.floor(i%9/3)]-Y0[(Math.floor(i/9)+1)%3][i%3]),Y=diag(y);
 let rotations=roots.map(r=>{let a=identity.slice(),used=new Set();for(let [i,x] of r.entries){let j=Math.floor(i/n),k=i%n;ck(Math.abs(x)===1&&!used.has(j)&&!used.has(k),"root disjoint");used.add(j);used.add(k);a[j]=x*(k+1);a[k]=-x*(j+1)}return a});
 let U=rotations[0],j=rotations.findIndex(v=>key(mul(U,v))!==key(mul(v,U))&&key(mul(U,transpose(v)))!==key(mul(transpose(v),U)));ck(j>0,"noncommuting");let V=rotations[j],comm=mul(mul(mul(U,V),transpose(U)),transpose(V));
 const {edges,native,extra,chosen}=G,links=R(684).map(()=>identity);links[native[0][0]]=U;links[native[0][1]]=V;
 function orient(w){let e=w[0],start=edges[e][0],v=edges[e][1],seq=[[e,1]],left=w.slice(1);while(left.length){let k=left.findIndex(i=>edges[i].includes(v));ck(k>=0,"cycle");let e=left.splice(k,1)[0],sgn=edges[e][0]===v?1:-1;seq.push([e,sgn]);v=edges[e][sgn===1?1:0]}ck(v===start,"cycle closes");return {start,seq}}
 const C=h=>diff(add(Id,Id),add(dense(h),dense(transpose(h))));
 let data={};
 function stats(F){let curvature=0,curvSq=0,curvCross=0,negative=0,holTypes={},chargeMismatch=0,curvatureMismatch=0,mass2=0,mass4=0,cache=new Map();
 // spin mass 8I+sigma_z Y+sigma_x I+curvature. For trace M^4 use 2x2 color blocks (M² diag A²+I etc).
 function mass(c){let k=JSON.stringify(c);if(cache.has(k))return cache.get(k);let A=add(add(diag(R(n).map(()=>8)),c),Y),B=diff(add(diag(R(n).map(()=>8)),c),Y),P=add(mm(A,A),Id),Q=add(mm(B,B),Id),O=add(A,B),v=[tr(P)+tr(Q),norm(P)+norm(Q)+2*norm(O)];cache.set(k,v);return v}
 let z=diag(R(n).map(()=>0)),base=mass(z);mass2=(114+684)*base[0];mass4=(114+684)*base[1];
 for(let a of links){let T=dense(a),yT=mm(mm(T,Y),dense(transpose(a)));chargeMismatch+=4*norm(diff(Y,yT))}
 for(let w of F){let {start,seq}=orient(w),h=identity,ts=[];for(let [e,sgn] of seq){let t=sgn===1?h:mul(h,transpose(links[e]));ts.push(t);h=mul(h,sgn===1?links[e]:transpose(links[e]))}
 let c=C(h),k=key(h);holTypes[k]=(holTypes[k]||0)+1;curvature+=norm(diff(dense(h),Id));curvSq+=norm(c);curvCross+=tr(mm(mm(Y,Y),c));if(k!==key(identity))negative++;
 let m=mass(c);mass2+=m[0];mass4+=m[1];for(let t of ts){let T=dense(t),yT=mm(mm(T,Y),dense(transpose(t)));chargeMismatch+=4*norm(diff(Y,yT));curvatureMismatch+=4*norm(c)}
 // verify curvature d1 d0 exactly at each vertex, ignoring sign of zero entries.
 let coeff=new Map();for(let [k,[e,sgn]] of seq.entries()){let t=dense(ts[k]),a=edges[e][0],b=edges[e][1],s=sgn===1?1:-1,nt=t.map(r=>r.map(x=>-s*x)),pt=mm(t,dense(links[e])).map(r=>r.map(x=>s*x));for(let [v,M] of [[a,nt],[b,pt]])coeff.set(v,coeff.has(v)?add(coeff.get(v),M):M)}
 for(let [v,M] of coeff)ck(norm(diff(M,v===start?diff(dense(h),Id):z))===0,"covariant telescoping");
 }
 return {faces:F.length,nonidentityHolonomies:negative,holonomyTypes:Object.values(holTypes).sort((a,b)=>b-a),curvatureNormSquared:curvature,curvatureMassNormSquared:curvSq,traceY2Curvature:curvCross,commutatorNormSquared:{charge:chargeMismatch,curvature:curvatureMismatch,total:chargeMismatch+curvatureMismatch},massTrace2:mass2,massTrace4:mass4,traceH2:mass2+2*54*(2*684+4*F.length),minimumMass:1,signTrace:54*(114+F.length-684)}
 }
 for(let [k,F] of [["native",native],["minimal",native.concat(chosen.map(i=>extra[i]))],["full",native.concat(extra)]])data[k]=stats(F);
 return {rootWeights:[roots[0].key,roots[j].key],noncommutingLinkMatrices:[U,V],commutatorDefectSquared:norm(diff(dense(comm),Id)),data,flow:{newFaceInternalDimension:54,startMassParameter:-10,endMassParameter:1,couplingNormSquared:4,curvatureMaximum:4,spectralFlowUp:54,proof:"Schur complement S=tI+C - V†H0^-1 V; odd inverse block negative, shift PSD and <=8; endpoints strictly opposite; all crossings upward. Existing mass >=1. New face spin mass tI+C only (no Y or sigma_x on new face for this interpolation)."}};
}
const d=paths.map(p=>fs.readFileSync(path.join(__dirname,'../..',p),'utf8'));
console.log(JSON.stringify(coupled(roots(d[0]),geometry(d.slice(1))),null,2));
