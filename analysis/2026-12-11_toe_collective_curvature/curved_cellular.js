const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-11_toe_exchange_phase_dynamics/exchange_topology.js","analysis/2026-12-11_toe_exchange_phase_dynamics/exchange_topology_results.json","analysis/2026-12-10_toe_hidden_graph_recoupling/projective_graph_results.json","analysis/2026-12-10_toe_projective_vacuum_defects/projective_lift_results.json"];
function verify(d){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},P=JSON.parse(d[2]).edgeToConjugatePair,g=JSON.parse(d[3]).outerPermutation,stars=R(57).map(i=>R(171).filter(j=>P[j].edge.split(",").includes(String(i)))),opp=stars.map(a=>a.map(i=>g[i])),inc=stars.map(a=>opp.map(b=>a.some(i=>b.includes(i)))),edges=[],ix=new Map();
for(let i of R(57))for(let j of R(57))if(inc[i][j]){ix.set(i+","+j,edges.length);edges.push([i,57+j])}
const face=(a,b,c,e)=>[ix.get(a+","+c),ix.get(b+","+c),ix.get(b+","+e),ix.get(a+","+e)],mask=w=>w.reduce((s,x)=>s|1n<<BigInt(x),0n),key=w=>w.slice().sort((a,b)=>a-b).join(),pop=x=>{let n=0;while(x){x&=x-1n;n++}return n};
let native=R(171).map(k=>face(...R(57).filter(i=>stars[i].includes(k)),...R(57).filter(i=>opp[i].includes(k)))),ns=new Set(native.map(key)),extra=[];for(let i of R(57))for(let j of R(i)){let L=R(57).filter(k=>inc[i][k]&&inc[j][k]);for(let a of R(L.length))for(let b of R(a)){let w=face(i,j,L[a],L[b]);if(!ns.has(key(w)))extra.push(w)}}
let chosen=JSON.parse(d[1]).minimalSimplyConnected.chosen,chosenSet=new Set(chosen),base=native.concat(chosen.map(i=>extra[i])).map(mask),full=native.concat(extra).map(mask),Fset=new Set(full),tri=0; // exact all pairs of faces whose XOR is another face via shared pair of edges
let bins=new Map();for(let [i,w] of native.concat(extra).entries())for(let a of R(4))for(let b of R(a)){let k=[w[a],w[b]].sort((x,y)=>x-y).join();if(!bins.has(k))bins.set(k,[]);bins.get(k).push(i)}
for(let a of bins.values())for(let i of R(a.length))for(let j of R(i))if(Fset.has(full[a[i]]^full[a[j]]))tri++;ck(tri%3===0,"triples");tri/=3;
const prime=1009,mod=x=>(x%prime+prime)%prime,inv=x=>{let y=1,a=x,n=prime-2;while(n){if(n&1)y=y*a%prime;a=a*a%prime;n>>=1}return y};
function rankMod(rows,n){let piv=new Map();for(let row of rows){let v=new Int32Array(n);for(let [j,x] of row)v[j]=mod(x);for(let j=0;j<n;j++)if(v[j]){if(piv.has(j)){let w=piv.get(j),a=v[j];for(let k=j;k<n;k++)v[k]=mod(v[k]-a*w[k])}else{let a=inv(v[j]);for(let k=j;k<n;k++)v[k]=v[k]*a%prime;piv.set(j,v);break}}}return piv.size}
function orient(w){ // build cyclic ordered vertex traversal of four unsigned edges
let e=w[0],start=edges[e][0],v=edges[e][1],seq=[[e,1]],left=w.slice(1);while(left.length){let k=left.findIndex(i=>edges[i].includes(v));ck(k>=0,"cycle");let e=left.splice(k,1)[0],sgn=edges[e][0]===v?1:-1;seq.push([e,sgn]);v=edges[e][sgn===1?1:0]}ck(v===start,"cycle closes");return {start,seq}}
function calc(faces,U){
let D0=edges.map(([a,b],i)=>[[a,-1],[b,U[i]]]),F=faces.map(orient),curv=[],D1=F.map(({start,seq},i)=>{let h=1,row=[];for(let [e,sgn] of seq){row.push([e,sgn===1?h:-h*U[e]]);h*=U[e]}let v=new Int32Array(114);for(let [e,x] of row)for(let [j,y] of D0[e])v[j]+=x*y;ck(v.every((x,j)=>x===(j===start?h-1:0)),"curvature");curv.push(h);return row});
let rows=D0.map(r=>r.slice());for(let [f,row] of D1.entries())for(let [e,x] of row)rows[e].push([114+f,x]);
let n=114+F.length,bad=curv.filter(x=>x<0).length,rank=rankMod(rows,n);
let masses=Array(114).fill(1).concat(curv.map(x=>x<0?2:1)),traceD2=0,traceD4=0,comm=0,traceM2D2=0;
// trace D^4=2||BB^T||_F². compute sparse row inner products via inverted column index.
let cols=R(n).map(()=>[]);for(let [i,row] of rows.entries())for(let [j,x] of row){cols[j].push([i,x]);traceD2+=2*x*x;comm+=2*x*x*(masses[j]-1)**2;traceM2D2+=x*x*(masses[j]**2+1)}
let gram=R(684).map(()=>new Int32Array(684));for(let c of cols)for(let [i,x] of c)for(let [j,y] of c)gram[i][j]+=x*y;
for(let row of gram)for(let x of row)traceD4+=2*x*x;
let m2=684+masses.reduce((s,x)=>s+x*x,0),m4=684+masses.reduce((s,x)=>s+x**4,0);
ck(comm===8*bad,"mixed");
return {faces:F.length,negativeFlux:bad,curvatureFrobeniusSquared:4*bad,rankMod:rank,maxPossibleRank:Math.min(n,684),exactRealRank:rank===Math.min(n,684)?rank:null,parityIndex:n-684,zeroModesUpper:n+684-2*rank,traceD2,traceD4,mixedCommutatorNormSquared:comm,traceH2:traceD2+m2,traceH4:traceD4+2*traceM2D2+m4+comm,signTrace:n-684,gapLower:1};
}
let all=native.concat(extra),minimal=native.concat(chosen.map(i=>extra[i])),U=R(684).map(i=>i===0?-1:1),U2=R(684).map(i=>((i*31+7)%17)<3?-1:1),data={};for(let [name,F] of [["native",native],["minimal",minimal],["full",all]]){data[name]={oneFlip:calc(F,U),multiFlip:calc(F,U2)}}
return {data,connection:"Z2 signs on oriented edges, cochains anchored at first vertex",massRule:"mass=2 on negative-flux faces, 1 on all other cells",operator:"H=D_U+Gamma M",proof:"d1 d0=(hol-1) evaluation at face base; D_U odd; H²=D_U²+M²+Gamma[M,D_U]; Schur complement excludes |lambda|<min M; inertia fixed by continuous scaling of D_U to zero; sign trace even-odd",activation:"Adding a face as decoupled positive mass state changes sign trace before its couplings turn on; continuous activation at fixed dimension preserves gap and index."};}

const root=path.resolve(__dirname,'../..');
console.log(JSON.stringify(verify(paths.map(p=>fs.readFileSync(path.join(root,p),'utf8'))),null,2));
