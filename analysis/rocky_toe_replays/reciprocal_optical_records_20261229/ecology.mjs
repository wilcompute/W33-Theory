// Endogenous causal path cover, cut-width certificates and directed signal propagation.
const assert=(p,m="assertion")=>{if(!p)throw Error(m)};
const pop=x=>{let k=0;while(x){x&=x-1;k++}return k};
function graph(n,edges){let adj=Array.from({length:n},()=>[]);edges.forEach(([u,v],i)=>{assert(u<v);adj[u].push([v,i]);adj[v].push([u,i])});return {n,edges,adj}}
const complete=n=>graph(n,Array.from({length:n},(_,i)=>Array.from({length:n-i-1},(_,k)=>[i,i+k+1])).flat());
const cycle=n=>graph(n,Array.from({length:n-1},(_,i)=>[i,i+1]).concat([[0,n-1]]));
function chain(L){let E=[];for(let i=0;i<L;i++)E.push([2*i,2*i+1],[2*i,2*i+2],[2*i+1,2*i+2]);return graph(2*L+1,E)}
function heawood(){let e=[];for(let l=0;l<7;l++)for(let a of [0,1,3])e.push([(l+a)%7,7+l]);return graph(14,e)}
function states(G){let Q=[[1,0]],keys=new Set(["1:0"]),full=[];for(let k=0;k<Q.length;k++){let [o,d]=Q[k];if(pop(o)===G.n){full.push(d);continue}for(let v=1;v<G.n;v++)if(!(o>>v&1)){let has=false,dd=d;for(let [u,i] of G.adj[v])if(o>>u&1){has=true;if(u<v)dd|=1<<i;else dd&=~(1<<i)}if(!has)continue;let oo=o|(1<<v),key=oo+":"+dd;if(!keys.has(key)){keys.add(key);Q.push([oo,dd])}}}return {Q,full}}
function closure(n,E){let R=new Int32Array(n);for(let [u,v] of E)R[u]|=1<<v;for(let k=0;k<n;k++)for(let i=0;i<n;i++)if(R[i]>>k&1)R[i]|=R[k];for(let i=0;i<n;i++)assert(!(R[i]>>i&1),"cycle");return R}
function hasse(n,E,R){return E.filter(([u,v])=>{for(let k=0;k<n;k++)if(k!==v&&(R[u]>>k&1)&&(R[k]>>v&1))return false;return true})}
function topological(n,E){let indeg=new Int8Array(n),adj=Array.from({length:n},()=>[]);for(let [u,v] of E){indeg[v]++;adj[u].push(v)}let q=[];for(let i=0;i<n;i++)if(!indeg[i])q.push(i);for(let k=0;k<q.length;k++)for(let v of adj[q[k]])if(--indeg[v]===0)q.push(v);assert(q.length===n);return {order:q,adj}}
function maxClosure(n,E){
 // max weight ideal by independent augmenting path mincut.
 let w=new Int32Array(n);for(let [u,v] of E){w[u]++;w[v]--}let N=n+2,s=n,t=n+1,C=Array.from({length:N},()=>new Int32Array(N)),sum=0;
 for(let i=0;i<n;i++)if(w[i]>0){C[s][i]=w[i];sum+=w[i]}else if(w[i]<0)C[i][t]=-w[i];
 for(let [u,v] of E)C[v][u]=E.length+1;
 let flow=0,last;
 for(;;){let p=new Int8Array(N);p.fill(-1);p[s]=s;let q=[s];for(let k=0;k<q.length&&p[t]<0;k++){let u=q[k];for(let v=0;v<N;v++)if(p[v]<0&&C[u][v]>0){p[v]=u;q.push(v)}}if(p[t]<0){last=p;break}let f=1e9;for(let v=t;v!==s;v=p[v])f=Math.min(f,C[p[v]][v]);for(let v=t;v!==s;v=p[v]){C[p[v]][v]-=f;C[v][p[v]]+=f}flow+=f}
 let mask=0;for(let i=0;i<n;i++)if(last[i]>=0)mask|=1<<i;
 let cut=0;for(let [u,v] of E){assert(!(mask>>v&1)||(mask>>u&1));cut+=+((mask>>u&1)&&!(mask>>v&1))}
 assert(cut===sum-flow);return {cut,mask}
}
function routeCover(n,E,R){let m=E.length,rel=E.map(([u,v])=>E.flatMap(([u2,v2],j)=>v===u2||(R[v]>>u2&1)?[j]:[])),match=new Int16Array(m);match.fill(-1);
 function aug(i,seen){for(let j of rel[i])if(!seen[j]){seen[j]=1;if(match[j]<0||aug(match[j],seen)){match[j]=i;return true}}return false}
 let M=0;for(let i=0;i<m;i++)M+=+aug(i,new Uint8Array(m));let next=new Int16Array(m);next.fill(-1);for(let j=0;j<m;j++)if(match[j]>=0)next[match[j]]=j;
 let {order,adj}=topological(n,E);assert(order[0]===0);
 function route(u,v){if(u===v)return [u];let p=new Int8Array(n);p.fill(-1);p[u]=u;let q=[u];for(let k=0;k<q.length&&p[v]<0;k++)for(let w of adj[q[k]])if(p[w]<0){p[w]=q[k];q.push(w)}assert(p[v]>=0,"path extension");let out=[];for(let x=v;x!==u;x=p[x])out.push(x);return [u].concat(out.reverse())}
 let paths=[],coverage=new Int16Array(m),at=Array.from({length:n},()=>[]);
 let lookup=new Map(E.map(([u,v],i)=>[u*n+v,i]));
 for(let i=0;i<m;i++)if(match[i]<0){let p=route(0,E[i][0]),k=i;while(k>=0){let [u,v]=E[k];assert(p.at(-1)===u);p.push(v);let l=next[k];if(l>=0)p.push(...route(v,E[l][0]).slice(1));k=l}while(adj[p.at(-1)].length)p.push(adj[p.at(-1)][0]);assert(new Set(p).size===p.length,"repeated vertex");let id=paths.length;for(let v of p)at[v].push(id);for(let j=0;j<p.length-1;j++){let e=lookup.get(p[j]*n+p[j+1]);assert(e!==undefined);coverage[e]++}paths.push(p)}
 assert(paths.length===m-M&&coverage.every(x=>x>=1),"cover");
 let indeg=new Int16Array(n),outdeg=new Int16Array(n);E.forEach(([u,v],j)=>{outdeg[u]+=coverage[j];indeg[v]+=coverage[j]});
 for(let i=1;i<n;i++)if(adj[i].length)assert(indeg[i]===outdeg[i]&&at[i].length===indeg[i],"flow balance");
 assert(outdeg[0]===paths.length);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(!(R[i]>>j&1)&&!(R[j]>>i&1))assert(!at[i].some(k=>at[j].includes(k)),"incomparable overlap");
 // Recover true transitive closure from every route's support-overlap relations, oriented by actual ancestry.
 let O=[];for(let i=0;i<n;i++)for(let j=0;j<n;j++)if((R[i]>>j&1)&&at[i].some(k=>at[j].includes(k)))O.push([i,j]);
 let RR=closure(n,O);assert(RR.every((v,i)=>v===R[i]),"overlap closure");
 return {K:paths.length,paths,coverage,at,maxEdge:Math.max(...coverage),maxScatter:Math.max(...at.slice(1).map(a=>a.length)),order,edgeOverlap:O.length}
}
function histinc(H,k){H[k]=(H[k]||0)+1}
let rows=[],totalOrient=0,flowChecks=0,overlapChecks=0,smallIdealChecks=0,samples=[];
for(let [name,G] of [["tetrahedron",complete(4)],["Csaszar K7",complete(7)],["cycle8",cycle(8)],["triangle chain3",chain(3)],["Heawood",heawood()]]){
 let {Q,full}=states(G),histH={},histF={},joint={},multH={},multF={},scatterH={},scatterF={},sumH=0,sumF=0,maxRatio=0,minH=100,maxH=0,maxExample=null;
 for(let i=0;i<full.length;i++){let d=full[i],E=G.edges.map(([u,v],e)=>(d>>e&1)?[u,v]:[v,u]),R=closure(G.n,E),H=hasse(G.n,E,R);assert(closure(G.n,H).every((x,i)=>x===R[i]));let h=routeCover(G.n,H,R),f=routeCover(G.n,E,R),ch=maxClosure(G.n,H),cf=maxClosure(G.n,E);assert(h.K===ch.cut&&f.K===cf.cut,"matching vs cut");flowChecks+=2;
 histinc(histH,h.K);histinc(histF,f.K);histinc(joint,h.K+":"+f.K);histinc(multH,h.maxEdge);histinc(multF,f.maxEdge);histinc(scatterH,h.maxScatter);histinc(scatterF,f.maxScatter);sumH+=h.K;sumF+=f.K;maxRatio=Math.max(maxRatio,f.K/h.K);minH=Math.min(minH,h.K);if(h.K>maxH){maxH=h.K;maxExample={d,H,K:h.K,paths:h.paths,cut:ch.mask,multiplicity:Array.from(h.coverage)}}overlapChecks+=2;
 // Independent brute-force ideal cut for all small graphs and a spread of Heawood cases.
 if(G.n<=8||i%257===0){let mh=0,mf=0,ideals=0;for(let mask=0;mask<1<<G.n;mask++){let ok=E.every(([u,v])=>!(mask>>v&1)||(mask>>u&1));if(!ok)continue;ideals++;let a=H.filter(([u,v])=>(mask>>u&1)&&!(mask>>v&1)).length,b=E.filter(([u,v])=>(mask>>u&1)&&!(mask>>v&1)).length;mh=Math.max(mh,a);mf=Math.max(mf,b)}assert(mh===h.K&&mf===f.K);smallIdealChecks+=ideals}
 if(name==="Heawood"&&i%257===0)samples.push({name,d,n:G.n,E:H,R:Array.from(R),paths:h.paths,at:h.at,order:h.order});
 }
 totalOrient+=full.length;rows.push({name,n:G.n,edges:G.edges.length,states:Q.length,full:full.length,hasseWidth:histH,fullInteractionWidth:histF,joint,maxEdgeMultiplicityHasse:multH,maxEdgeMultiplicityInteraction:multF,maxInteriorScatterHasse:scatterH,maxInteriorScatterInteraction:scatterF,meanHasse:sumH/full.length,meanInteraction:sumF/full.length,maxRatio,minH,maxH,maxExample})
}

// Exact support propagation for uniform independent Clifford gates, prime p.
function propagate(caseData,p){let {n,E,R,paths,at,order}=caseData,K=paths.length,D=1<<K,mask=at.map(row=>row.reduce((m,i)=>m|(1<<i),0)),local=mask.map(M=>{
 let sub=[];for(let s=M;s;s=(s-1)&M)sub.push([s,(p*p-1)**pop(s)/(p**(2*pop(M))-1)]);assert(Math.abs(sub.reduce((x,y)=>x+y[1],0)-1)<1e-12);return sub
});
 let shortest=Array.from({length:n},()=>new Int8Array(n).fill(100));for(let [u,v] of E)shortest[u][v]=1;for(let i=0;i<n;i++)shortest[i][i]=0;for(let k=0;k<n;k++)for(let i=0;i<n;i++)for(let j=0;j<n;j++)shortest[i][j]=Math.min(shortest[i][j],shortest[i][k]+shortest[k][j]);
 let total=0,zero=0,positive=0,maxNorm=0,minWitness=1,minRatio=Infinity,maxLen=0,minExample=null;
 function update(v,dist){let M=mask[v],out=new Float64Array(D),agg=new Float64Array(D);for(let k=0;k<D;k++)if(k&M)agg[k&~M]+=dist[k];else out[k]+=dist[k];for(let base=0;base<D;base++)if(agg[base])for(let [s,w] of local[v])out[base|s]+=agg[base]*w;return out}
 for(let source=0;source<n;source++){let d=null,read=new Float64Array(n);for(let v of order){if(v===source){d=new Float64Array(D);d[1<<at[v][0]]=1;d=update(v,d);continue}if(d===null)continue;let M=mask[v],active=0;for(let s=0;s<D;s++)if(s&M)active+=d[s];read[v]=active*(1-1/p);d=update(v,d);maxNorm=Math.max(maxNorm,Math.abs(d.reduce((s,v)=>s+v,0)-1));}
  for(let v=0;v<n;v++)if(v!==source){total++;if(R[source]>>v&1){positive++;let ell=shortest[source][v],bound=(1-1/p)*(1-1/(p*p))**ell;assert(read[v]>=bound-1e-12,"directed path signal bound");maxLen=Math.max(maxLen,ell);minRatio=Math.min(minRatio,read[v]/bound);if(read[v]<minWitness){minWitness=read[v];minExample={source,target:v,ell,exact:read[v],bound}}}else{zero++;assert(read[v]===0,"false directed influence")}}
 }
 assert(maxNorm<1e-10);return {p,K,total,positive,zero,maxNorm,minWitness,minRatio,maxLen,minExample}
}
// Direct exact Clifford-adjoint schedule independence on same allocated *tensor* routes.
// Prime-p symplectic operations: F(x,z)=(-z,x); S(x,z)=(x,z+x); SUM i->j (x_j+=x_i,z_i-=z_j).
let seed=20261229>>>0;function rnd(){seed=(1664525*seed+1013904223)>>>0;return seed/4294967296}function randint(n){return Math.floor(rnd()*n)}
function scheduleCheck(M,p){let {n,E,K,at}=M;K=at[0].length;let adj=Array.from({length:n},()=>[]);for(let [u,v] of E)adj[u].push(v);
 function ord(reverse){let indeg=new Int8Array(n),q=[],r=[];for(let [u,v] of E)indeg[v]++;for(let i=0;i<n;i++)if(!indeg[i])q.push(i);while(q.length){q.sort((a,b)=>reverse?b-a:a-b);let v=q.shift();r.push(v);for(let w of adj[v])if(--indeg[w]===0)q.push(w)}assert(r.length===n);return r}
 let ops=at.map(A=>Array.from({length:16},()=>{let t=randint(A.length>1?4:3),i=A[randint(A.length)],j=A[randint(A.length)];if(t===3){while(j===i)j=A[randint(A.length)]}return [t,i,j,randint(p),randint(p)]}));
 let a=ord(false),b=ord(true);function mod(x){return (x%p+p)%p}function apply(order,x,z){x=x.slice();z=z.slice();let phase=0;for(let v of order)for(let [t,i,j,u,w] of ops[v]){
  if(t===0){let q=x[i];x[i]=mod(-z[i]);z[i]=q}else if(t===1){z[i]=mod(z[i]+x[i])}else if(t===2){phase=mod(phase+u*z[i]-w*x[i])}else{x[j]=mod(x[j]+x[i]);z[i]=mod(z[i]-z[j])}
 }return [x,z,phase]}
 let checks=0;for(let t=0;t<2*K;t++){let x=new Array(K).fill(0),z=x.slice();if(t<K)x[t]=1;else z[t-K]=1;assert(JSON.stringify(apply(a,x,z))===JSON.stringify(apply(b,x,z)),"legal schedule adjoint");checks++}
 return {p,K,checks,distinct:+(a.join(",")!==b.join(","))}
}
let signals=[],scheduleChecks=0,distinctSchedules=0;for(let sample of samples){for(let p of [2,3]){signals.push({d:sample.d,...propagate(sample,p)});if(p===3){let r=scheduleCheck(sample,p);scheduleChecks+=r.checks;distinctSchedules+=r.distinct}}}
let signalSummary=[2,3].map(p=>{let S=signals.filter(x=>x.p===p);return {p,cases:S.length,pairs:S.reduce((a,b)=>a+b.total,0),positive:S.reduce((a,b)=>a+b.positive,0),zero:S.reduce((a,b)=>a+b.zero,0),minWitness:Math.min(...S.map(x=>x.minWitness)),minRatio:Math.min(...S.map(x=>x.minRatio)),maxLen:Math.max(...S.map(x=>x.maxLen)),maxNorm:Math.max(...S.map(x=>x.maxNorm)),worst:S.reduce((a,b)=>a.minWitness<b.minWitness?a:b).minExample}});

// Gauge-covariant two-path spinor interference on rooted causal diamonds.
function cycles(n,E){let parent=new Int8Array(n),treeEdge=new Int8Array(n);parent.fill(-1);treeEdge.fill(-1);for(let [i,[u,v]] of E.entries())if(parent[v]<0){parent[v]=u;treeEdge[v]=i}assert(parent[0]===-1);for(let v=1;v<n;v++)assert(parent[v]>=0);
 let extra=E.map((_,i)=>i).filter((_,i)=>!treeEdge.includes(i)),C=[],lookup=new Map(E.map(([u,v],i)=>[u*n+v,i]));
 const rootpath=v=>{let a=[v];while(parent[v]>=0){v=parent[v];a.push(v)}return a.reverse()};
 for(let i of extra){let [u,v]=E[i],a=rootpath(u),b=rootpath(v),k=0;while(k<Math.min(a.length,b.length)&&a[k]===b[k])k++;let p0=b.slice(k-1),p1=a.slice(k-1).concat(v);assert(p0[0]===p1[0]&&p0.at(-1)===p1.at(-1));assert(!p0.slice(1,-1).some(x=>p1.slice(1,-1).includes(x)));assert(p0.length>=3&&p1.length>=3,"non-Hasse shortcut");let m=0;for(let P of [p0,p1])for(let j=0;j<P.length-1;j++){let e=lookup.get(P[j]*n+P[j+1]);assert(e!==undefined);m^=1<<e}assert(extra.filter(j=>m>>j&1).length===1&&(m>>i&1));C.push({p0,p1,mask:m,len:p0.length+p1.length-2})}
 assert(C.length===E.length-n+1);let basis=[];for(let {mask} of C){let a=mask;for(let b of basis)a=Math.min(a,a^b);assert(a>0);basis.push(a);basis.sort((a,b)=>b-a)}return C;
}
const qMul=(a,b)=>[a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1],a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0]];
const qInv=a=>[a[0],-a[1],-a[2],-a[3]];
function randomQ(){let a=[rnd()-.5,rnd()-.5,rnd()-.5,rnd()-.5],n=Math.hypot(...a);return a.map(x=>x/n)}
function spinTest(n,E,C){let link=E.map(()=>randomQ()),frames=Array.from({length:n},()=>randomQ()),glink=E.map(([u,v],i)=>qMul(frames[v],qMul(link[i],qInv(frames[u])))),lookup=new Map(E.map(([u,v],i)=>[u*n+v,i]));let maxGauge=0,maxLift=0,maxAmp=0,minP=1,maxP=0;
 function product(P,G){let q=[1,0,0,0];for(let i=0;i<P.length-1;i++)q=qMul(G[lookup.get(P[i]*n+P[i+1])],q);return q}
 for(let {p0,p1} of C){let a=product(p0,link),b=product(p1,link),h=qMul(qInv(a),b),prob=(1+h[0])/2;
  let ag=product(p0,glink),bg=product(p1,glink),hg=qMul(qInv(ag),bg);maxGauge=Math.max(maxGauge,Math.abs(h[0]-hg[0]));
  let flip=link.slice();let e=lookup.get(p1[0]*n+p1[1]);flip[e]=flip[e].map(x=>-x);let hf=qMul(qInv(product(p0,flip)),product(p1,flip)),pf=(1+hf[0])/2;maxLift=Math.max(maxLift,Math.abs(pf-(1-prob)));
  let c=a.map((x,i)=>(x+b[i])/2),amp=c.reduce((s,v)=>s+v*v,0);maxAmp=Math.max(maxAmp,Math.abs(amp-prob));minP=Math.min(minP,prob);maxP=Math.max(maxP,prob);
 }
 assert(maxGauge<1e-12&&maxLift<1e-12&&maxAmp<1e-12);return {checks:C.length,maxGauge,maxLift,maxAmp,minP,maxP}
}
let gaugeRows=[],cycleChecks=0,allCycleLengths={},maxGauge=0,maxLift=0,maxAmp=0,minP=1,maxP=0;
for(let [name,G] of [["tetrahedron",complete(4)],["Csaszar",complete(7)],["cycle8",cycle(8)],["triangle chain3",chain(3)],["Heawood",heawood()]]){
 let full=states(G).full,rankHist={},lengthHist={},nontrivial=0,spinChecks=0;
 for(let i=0;i<full.length;i++){let d=full[i],E=G.edges.map(([u,v],e)=>(d>>e&1)?[u,v]:[v,u]),H=hasse(G.n,E,closure(G.n,E)),C=cycles(G.n,H);histinc(rankHist,C.length);if(C.length)nontrivial++;cycleChecks+=C.length;for(let c of C){histinc(lengthHist,c.len);histinc(allCycleLengths,c.len);if(name==="Heawood")assert(c.len>=6)}if(i%31===0){let r=spinTest(G.n,H,C);spinChecks+=r.checks;maxGauge=Math.max(maxGauge,r.maxGauge);maxLift=Math.max(maxLift,r.maxLift);maxAmp=Math.max(maxAmp,r.maxAmp);minP=Math.min(minP,r.minP);maxP=Math.max(maxP,r.maxP)}}
 gaugeRows.push({name,orientations:full.length,rankHist,lengthHist,nontrivial,spinChecks})
}

// Exact graph double-cover lift-sign sectors modulo vertex sign gauges.
let liftAssignments=0,liftGaugeChecks=0,maxSectors=0;
for(let sample of samples){let {n,E}=sample,C=cycles(n,E),m=E.length,extras=C.map(c=>{
 // Tree parent selection used by cycles; identify each unique extra edge.
 let par=new Int8Array(n);par.fill(-1);for(let [i,[u,v]] of E.entries())if(par[v]<0)par[v]=i;let a=[];for(let i=0;i<m;i++)if((c.mask>>i&1)&&!par.includes(i))a.push(i);assert(a.length===1);return a[0]
 });let sectors=new Set;for(let s=0;s<(1<<C.length);s++){let mask=0;for(let j=0;j<extras.length;j++)if(s>>j&1)mask|=1<<extras[j];let sig=0;for(let j=0;j<C.length;j++)sig|=(pop(mask&C[j].mask)%2)<<j;assert(sig===s);sectors.add(sig);liftAssignments++;
 for(let v=0;v<n;v++){let t=mask;for(let [i,[u,w]] of E.entries())if(u===v||w===v)t^=1<<i;let q=0;for(let j=0;j<C.length;j++)q|=(pop(t&C[j].mask)%2)<<j;assert(q===sig);liftGaugeChecks++}
 }assert(sectors.size===2**C.length);maxSectors=Math.max(maxSectors,sectors.size)
}

// Historical W33 repaired Hasse comparator, same lexicographic points and locked equitable cut.
const CUT=[0,1,0,1,0,1,0,0,0,1,1,0,0,0,1,1,1,1,0,1,0,1,1,1,1,0,0,0,0,0,0,1,1,0,1,1,0,1,1,0];
// Use exact published CUT, checked against adjacency balance.
let pts=[];for(let i=1;i<81;i++){let v=[27,9,3,1].map(a=>Math.floor(i/a)%3);if(v.find(x=>x)!==1)continue;pts.push(v)}assert(pts.length===40);
let W=[];for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){let a=pts[i],b=pts[j];if((a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1])%3===0)W.push([i,j])}assert(W.length===240);
let cross=W.filter(([i,j])=>CUT[i]!==CUT[j]),adeg=new Int8Array(40);for(let [i,j] of cross){adeg[i]++;adeg[j]++}assert(cross.length===160&&adeg.every(d=>d===8),"published cut");
const left=CUT.flatMap((v,i)=>v===0?[i]:[]);let l2=CUT.slice(),l3=Array(40).fill(1);for(let [j,i] of left.entries())l3[i]=j<10?0:2;
let l4=Array(40).fill(-1),Q=[0];l4[0]=0;for(let k=0;k<Q.length;k++){let i=Q[k];for(let [a,b] of cross){let j=a===i?b:b===i?a:-1;if(j>=0&&l4[j]<0){l4[j]=l4[i]+1;Q.push(j)}}}assert(Q.length===40);
function bigWidth(l){let n=l.length,E=cross.map(([a,b])=>l[a]<l[b]?[a,b]:[b,a]);assert(E.every(([u,v])=>l[v]===l[u]+1));let R=Array.from({length:n},()=>new Uint8Array(n));for(let [u,v] of E)R[u][v]=1;for(let k=0;k<n;k++)for(let i=0;i<n;i++)if(R[i][k])for(let j=0;j<n;j++)if(R[k][j])R[i][j]=1;
 let L=E.map(([u,v])=>E.flatMap(([a,b],j)=>v===a||R[v][a]?[j]:[])),M=new Int16Array(E.length);M.fill(-1);function aug(i,S){for(let j of L[i])if(!S[j]){S[j]=1;if(M[j]<0||aug(M[j],S)){M[j]=i;return true}}return false}let count=0;for(let i=0;i<E.length;i++)count+=+aug(i,new Uint8Array(E.length));
 let w=new Int32Array(n);for(let [u,v] of E){w[u]++;w[v]--}let N=n+2,s=n,t=n+1,C=Array.from({length:N},()=>new Int32Array(N)),sum=0;
 for(let i=0;i<n;i++)if(w[i]>0){C[s][i]=w[i];sum+=w[i]}else if(w[i]<0)C[i][t]=-w[i];for(let [u,v] of E)C[v][u]=E.length+1;
 let flow=0,last;for(;;){let p=new Int16Array(N);p.fill(-1);p[s]=s;let q=[s];for(let k=0;k<q.length&&p[t]<0;k++){let u=q[k];for(let v=0;v<N;v++)if(p[v]<0&&C[u][v]>0){p[v]=u;q.push(v)}}if(p[t]<0){last=p;break}let f=1e9;for(let v=t;v!==s;v=p[v])f=Math.min(f,C[p[v]][v]);for(let v=t;v!==s;v=p[v]){C[p[v]][v]-=f;C[v][p[v]]+=f}flow+=f}
 let cut=0;for(let [u,v] of E){assert(last[v]<0||last[u]>=0);cut+=+(last[u]>=0&&last[v]<0)}assert(cut===sum-flow&&cut===E.length-count);
 return {layers:l.reduce((o,x)=>(o[x]=(o[x]||0)+1,o),{}),coverEdges:E.length,minWires:cut,matching:count,ideal:l.flatMap((_,i)=>last[i]>=0?[i]:[])}
}
let w33Width=[bigWidth(l2),bigWidth(l3),bigWidth(l4)];
let result={totalOrient,flowChecks,overlapChecks,smallIdealChecks,rows,signals,signalSummary,scheduleChecks,distinctSchedules,gaugeRows,cycleChecks,allCycleLengths,maxGauge,maxLift,maxAmp,minP,maxP,liftAssignments,liftGaugeChecks,maxSectors,w33Width};if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
