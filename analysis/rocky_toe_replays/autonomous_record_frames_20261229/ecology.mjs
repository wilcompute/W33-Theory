// Node.js verifier: local record orientations, exact rooted chromatic count, fugacity transition.
const assert=(p,m="assertion")=>{if(!p)throw Error(m)};
const pop=x=>{let c=0;while(x){x&=x-1;c++}return c};
function graph(n,edges){let adj=Array.from({length:n},()=>[]);edges.forEach(([u,v],i)=>{assert(u<v);adj[u].push([v,i]);adj[v].push([u,i])});return {n,edges,adj}}
const complete=n=>graph(n,Array.from({length:n},(_,i)=>Array.from({length:n-i-1},(_,k)=>[i,i+k+1])).flat());
const cycle=n=>graph(n,Array.from({length:n-1},(_,i)=>[i,i+1]).concat([[0,n-1]]));
function chain(L){let es=[];for(let i=0;i<L;i++){let a=2*i,b=a+1,c=a+2;es.push([a,b],[a,c],[b,c])}return graph(2*L+1,es)}
function heawood(){const es=[];for(let l=0;l<7;l++)for(let a of [0,1,3])es.push([(l+a)%7,7+l]);return graph(14,es)}
function toggle(G,o,d,v){if(v===0)return [o,d];let mark=(o>>v)&1,found=false,nd=d;
 for(let [u,e] of G.adj[v]){if(!((o>>u)&1))continue;found=true;let inBit=+(u<v);if(mark&&((d>>e)&1)!==inBit)return [o,d];nd=mark?(nd&~(1<<e)):(inBit?(nd|(1<<e)):(nd&~(1<<e)))}
 return found?[o^(1<<v),nd]:[o,d];
}
function topo(G,o,d){let deg=new Int8Array(G.n),q=[];for(let [i,[u,v]] of G.edges.entries()){if((o&(1<<u))&&(o&(1<<v))){deg[(d&(1<<i))?v:u]++}}
 for(let v=0;v<G.n;v++)if((o&(1<<v))&&!deg[v])q.push(v); if(q.length!==1||q[0]!==0)return false;let k=0;while(k<q.length){let v=q[k++];for(let [u,e] of G.adj[v])if((o&(1<<u))&&((d>>e)&1)== +(v<u)){if(--deg[u]===0)q.push(u)}}return q.length===pop(o)
}
function covers(G,o,d){let R=new Int32Array(G.n);for(let [i,[u,v]] of G.edges.entries())if((o&(1<<u))&&(o&(1<<v))){if(d&(1<<i))R[u]|=1<<v;else R[v]|=1<<u}
 for(let k=0;k<G.n;k++)for(let i=0;i<G.n;i++)if((R[i]>>k)&1)R[i]|=R[k];
 let cover=0,total=0;for(let i=0;i<G.n;i++){total+=pop(R[i]);for(let j=0;j<G.n;j++)if((R[i]>>j)&1){let alt=false;for(let k=0;k<G.n;k++)if(k!==j&&((R[i]>>k)&1)&&((R[k]>>j)&1)){alt=true;break}if(!alt)cover++}}
 return {R,cover,total}
}
function enumerate(G,fullChecks=true){let Q=[[1,0]],mp=new Map([["1:0",0]]),counts=new Array(G.n+1).fill(0),tr=0,comm=0,ncomm=0,full=0,coverMin=100,coverMax=0,comparablesMin=1000,comparablesMax=0,arcs=[];
 for(let i=0;i<Q.length;i++){let [o,d]=Q[i],m=pop(o);counts[m]++;
  assert(topo(G,o,d),"invalid reachable orientation");
  if(m===G.n){full++;let c=covers(G,o,d);coverMin=Math.min(coverMin,c.cover);coverMax=Math.max(coverMax,c.cover);comparablesMin=Math.min(comparablesMin,c.total);comparablesMax=Math.max(comparablesMax,c.total)}
  let nbr=[];
  for(let v=1;v<G.n;v++){let [a,b]=toggle(G,o,d,v);if(a===o&&b===d)continue;tr++;let [c,e]=toggle(G,a,b,v);assert(c===o&&e===d,"inverse");let key=a+":"+b;if(!mp.has(key)){mp.set(key,Q.length);Q.push([a,b])}nbr.push(mp.get(key))}
  arcs.push(nbr)
  if(fullChecks){for(let v=1;v<G.n;v++)for(let w=v+1;w<G.n;w++){let [a,b]=toggle(G,o,d,v),[c,e]=toggle(G,a,b,w),[f,g]=toggle(G,o,d,w),[h,j]=toggle(G,f,g,v);let eq=c===h&&e===j;if(!G.adj[v].some(([u])=>u===w)){assert(eq,"independent toggles");comm++}else if(!eq)ncomm++}}
 }
 assert(tr%2===0);return {Q,arcs,counts,states:Q.length,transitions:tr,commutingChecks:comm,noncommutingWitnesses:ncomm,full,coverMin,coverMax,comparablesMin,comparablesMax}
}
function brute(G){let counts=new Array(G.n+1).fill(0);for(let o=1;o<(1<<G.n);o+=2){let active=G.edges.reduce((s,[u,v],e)=>((o&(1<<u))&&(o&(1<<v)))?s.concat(e):s,[]);for(let x=0;x<(1<<active.length);x++){let d=0;for(let i=0;i<active.length;i++)if((x>>i)&1)d|=1<<active[i];if(topo(G,o,d))counts[pop(o)]++}}
 return counts
}
// Independent connected spanning edge-subset coefficient of chromatic polynomial, Greene–Zaslavsky.
function chromaticLinear(G){let s=0,ns=0;for(let x=0;x<(1<<G.edges.length);x++){if(pop(x)<G.n-1)continue;let p=Array.from({length:G.n},(_,i)=>i),k=G.n;const find=v=>{while(p[v]!==v)v=p[v];return v};for(let e=0;e<G.edges.length;e++)if((x>>e)&1){let [u,v]=G.edges[e],a=find(u),b=find(v);if(a!==b){p[a]=b;k--}}if(k===1){s+=(-1)**pop(x);ns++}}
 return {coefficient:s,T10:Math.abs(s),connectedSpanningSubsets:ns}
}
function fact(n){let x=1;for(let i=1;i<=n;i++)x*=i;return x}
function choose(n,k){return fact(n)/(fact(k)*fact(n-k))}
const summarize=r=>{const {Q,arcs,...rest}=r;return rest};
// Exhaustive all simple graphs to n=5.
let graphChecks=0,allStates=0,allTr=0,independentChecks=0,noncommutingWitnesses=0;
for(let n=2;n<=5;n++){let K=complete(n);for(let x=1;x<(1<<K.edges.length);x++){let G=graph(n,K.edges.filter((_,i)=>(x>>i)&1));let r=enumerate(G),b=brute(G);assert(r.counts.every((v,i)=>v===b[i]),"brute orientation census");const c=chromaticLinear(G);assert(c.T10===r.full,"chromatic coefficient");graphChecks++;allStates+=r.states;allTr+=r.transitions;independentChecks+=r.commutingChecks;noncommutingWitnesses+=r.noncommutingWitnesses}}
let native=[];
for(let [name,G] of [["tetrahedron",complete(4)],["Csaszar vertex graph",complete(7)],["Heawood",heawood()],["cycle 12",cycle(12)]]){
 let r=enumerate(G,G.n<=7),c=chromaticLinear(G);
 assert(r.full===c.T10,"native chromatic census");
 if(name==="cycle 12"){for(let m=1;m<G.n;m++)assert(r.counts[m]===m);assert(r.full===G.n-1)}
 if(name.includes("vertex")||name==="tetrahedron"){for(let m=1;m<=G.n;m++)assert(r.counts[m]===choose(G.n-1,m-1)*fact(m-1))}
 native.push({name,n:G.n,edgeCount:G.edges.length,...summarize(r),...c})
}
function polyMultiply(A,B){let C=new Array(A.length+B.length-1).fill(0);for(let i=0;i<A.length;i++)for(let j=0;j<B.length;j++)C[i+j]+=A[i]*B[j];return C}
function expectedCounts(L){let p=[1],a=new Array(2*L+1).fill(0);for(let k=0;k<L;k++){for(let i=0;i<p.length;i++){a[i]+=p[i];a[i+1]+=p[i]}p=polyMultiply(p,[0,1,2])}for(let i=0;i<p.length;i++)a[i]+=p[i];return a}
function moment(L,x){ // log-scaled direct k sum, handles large L
 const a=x*(1+2*x),b=1+x,p=2*x/(1+2*x),q=x/(1+x),shift=Math.max(0,L*Math.log(a));let Z=0,K=0,K2=0,M=0,M2=0,fullW=0;
 for(let k=0;k<=L;k++){let wk=Math.exp(k*Math.log(a)-shift)*(k===L?1:b),mu=k*(1+p)+(k===L?0:q),va=k*p*(1-p)+(k===L?0:q*(1-q));Z+=wk;K+=wk*k;K2+=wk*k*k;M+=wk*mu;M2+=wk*(va+mu*mu);if(k===L)fullW=wk}
 return {density:M/Z/(2*L),variance:M2/Z-(M/Z)**2,meanBackbone:K/Z,varBackbone:K2/Z-(K/Z)**2,endProbability:fullW/Z,rayleighUpperBound:(1+x)/(2*(K2/Z-(K/Z)**2))}
}
function frontier(o,L){let k=0;while(k<L&&(o&(1<<(2*(k+1)))))k++;return k}
let chains=[],checks=0,rkResidual=0,ratioResidual=0;
for(let L=1;L<=7;L++){let G=chain(L),r=enumerate(G,L<=5),a=expectedCounts(L);assert(r.counts.slice(1).every((v,i)=>v===a[i]),"fugacity histogram");assert(r.states===2*3**L-1,"partition at one");
 for(let x of [.25,.49,.5,.51,.75,1,2]){let w=r.Q.map(([o])=>x**(pop(o)-1)),Z=w.reduce((a,b)=>a+b,0),mean=w.reduce((s,v,i)=>s+v*(pop(r.Q[i][0])-1),0)/Z;
 let mk=w.reduce((s,v,i)=>s+v*frontier(r.Q[i][0],L),0)/Z,vk=w.reduce((s,v,i)=>s+v*(frontier(r.Q[i][0],L)-mk)**2,0)/Z,ray=0;
 for(let i=0;i<r.Q.length;i++){
  let a=pop(r.Q[i][0]),psi=Math.sqrt(w[i]/Z),diag=0,off=0;
  for(let j of r.arcs[i]){let b=pop(r.Q[j][0]),rate=b>a?x:1,rev=b>a?1:x;diag+=rate;off+=-Math.sqrt(x)*Math.sqrt(w[j]/Z);ratioResidual=Math.max(ratioResidual,Math.abs(w[i]*rate-w[j]*rev)/Math.max(w[i],w[j]));checks++;
   const dk=frontier(r.Q[i][0],L)-frontier(r.Q[j][0],L);ray+=w[i]/Z*rate*dk*dk/2
  }
  rkResidual=Math.max(rkResidual,Math.abs(diag*psi+off));
 }
 let th=moment(L,x);assert(Math.abs(mean/(2*L)-th.density)<1e-10,"moment");assert(Math.abs(mk-th.meanBackbone)<1e-10);assert(ray/vk<=th.rayleighUpperBound+1e-10);
 if(x===.5||x===1)chains.push({L,x,...summarize(r),exactMeanDensity:mean/(2*L),rayleigh:ray/vk,analyticBound:th.rayleighUpperBound,...th})
 }}
assert(rkResidual<1e-10);assert(ratioResidual<1e-10);
let thermodynamic=[];for(let L of [16,64,256,1024,4096])for(let x of [.25,.49,.5,.51,.75,1,2])thermodynamic.push({L,x,...moment(L,x)})

// Exact reachability/missing-cover test on all full orientations of small graphs.
function erasedReach(G,o,d,loss){let R=new Int32Array(G.n);let A=[];for(let [i,[u,v]] of G.edges.entries())if((o&(1<<u))&&(o&(1<<v))){if(!(loss&(1<<i))){if(d&(1<<i))R[u]|=1<<v;else R[v]|=1<<u}A.push((d&(1<<i))?[u,v,i]:[v,u,i])}
 for(let k=0;k<G.n;k++)for(let i=0;i<G.n;i++)if((R[i]>>k)&1)R[i]|=R[k];return {R,A}}
let lossChecks=0,lossPassRows=[];
for(let G of [cycle(4),complete(4),chain(2),complete(5)]){let r=enumerate(G),pFull=0;for(let [o,d] of r.Q)if(pop(o)===G.n){let {R,A}=erasedReach(G,o,d,0),H=0;for(let [u,v,i] of A){let alt=false;for(let k=0;k<G.n;k++)if(k!==v&&((R[u]>>k)&1)&&((R[k]>>v)&1)){alt=true;break}if(!alt)H|=1<<i}
 let success=0;for(let loss=0;loss<(1<<G.edges.length);loss++){let Z=erasedReach(G,o,d,loss).R;let eq=Z.every((z,i)=>z===R[i]);assert(eq===((H&loss)===0),"cover erasure criterion");assert(Z.every((z,i)=>(z&~R[i])===0),"invented order");success+=+eq;lossChecks++}
 assert(success===2**(G.edges.length-pop(H)));pFull+=success/2**G.edges.length}
 lossPassRows.push({n:G.n,edges:G.edges.length,orientations:r.full,meanExactAtHalfLoss:pFull/r.full})}
// Reversible bath comparator: exact finite-state rates and uniformization.
function markov(G,r,x,times){let n=r.Q.length,weights=r.Q.map(([o])=>x**(pop(o)-1)),Z=weights.reduce((a,b)=>a+b,0),pi=Float64Array.from(weights,w=>w/Z),K=r.Q.map(([o])=>pop(o)-1),rates=r.arcs.map((row,i)=>row.map(j=>[j,K[j]>K[i]?x:1])),exit=rates.map(row=>row.reduce((s,[,w])=>s+w,0)),lambda=Math.max(...exit);
 let p=new Float64Array(n);p[0]=1;let t=0,rows=[],maxNorm=0;
 function P(v){let u=new Float64Array(n);for(let i=0;i<n;i++){const a=v[i]/lambda;u[i]+=a*(lambda-exit[i]);for(let [j,w] of rates[i])u[j]+=a*w}return u}
 // Uniformization small time chunks. Poisson tail <=1e-14 per chunk, checked.
 for(let end of times){while(t<end-1e-9){let dt=Math.min(end-t,5/lambda),mu=lambda*dt,term=p,coef=Math.exp(-mu),sum=coef,u=Float64Array.from(p,v=>coef*v);for(let k=1;k<80&&1-sum>1e-15;k++){term=P(term);coef*=mu/k;sum+=coef;for(let i=0;i<n;i++)u[i]+=coef*term[i]}assert(sum>1-1e-13,"Poisson tail");p=u;t+=dt}
 let norm=p.reduce((a,b)=>a+b,0);maxNorm=Math.max(maxNorm,Math.abs(norm-1));let TV=p.reduce((s,v,i)=>s+Math.abs(v-pi[i]),0)/2,den=p.reduce((s,v,i)=>s+v*K[i],0)/(G.n-1);
 rows.push({time:end,TV,density:den,stationaryDensity:pi.reduce((s,v,i)=>s+v*K[i],0)/(G.n-1),norm})
 }
 assert(maxNorm<1e-10,"Markov norm");return {L:(G.n-1)/2,x,states:n,lambda,rows,maxNorm}
}
let bath=[];
for(let L of [3,5]){let G=chain(L),r=enumerate(G,false);for(let x of [.25,.5,1])bath.push(markov(G,r,x,[1,5,20,100,300]))}

// Persistent orientation bit: only one macro edge leaves A.
function isA(o,d){return (o&6)===6 && (d&4)!==0}
let bitChecks=0,bitSmall=[];
for(let L=1;L<=7;L++){let G=chain(L),r=enumerate(G,false),out=[];for(let i=0;i<r.Q.length;i++)if(isA(...r.Q[i]))for(let j of r.arcs[i])if(!isA(...r.Q[j]))out.push([i,j]);
 assert(out.length===1);assert(pop(r.Q[out[0][0]][0])-1===2);assert(pop(r.Q[out[0][1]][0])-1===1);
 for(let x of [.25,.5,.75,1,2]){let Z=0,WA=0,flow=0;for(let i=0;i<r.Q.length;i++){let w=x**(pop(r.Q[i][0])-1);Z+=w;if(isA(...r.Q[i]))WA+=w}
 for(let [i,j] of out)flow+=x**(pop(r.Q[i][0])-1);assert(Math.abs(flow-x*x)<1e-12);assert(Math.abs(WA-x/(1+2*x)*(Z-(1+x)))<1e-8*Math.max(1,Z));let a=WA/Z;bitSmall.push({L,x,Z,probabilityA:a,exitFlow:flow/Z,gapUpper:flow/Z/(a*(1-a)),time90Retention:0.1*WA/flow});bitChecks++}
}
function stableBit(L,x){let a=x*(1+2*x),b=1+x,logA=Math.log(a),logZ;
 if(a>1)logZ=L*logA+Math.log1p(b*(-Math.expm1(-L*logA))/(a-1));
 else if(a<1)logZ=Math.log(b*(-Math.expm1(L*logA))/(1-a)+Math.exp(L*logA));
 else logZ=Math.log(b*L+1);
 let p=x/(1+2*x)*(-Math.expm1(Math.log(b)-logZ)),logGap=2*Math.log(x)-logZ-Math.log(p*(1-p)),logT90=Math.log(.1)+logZ+Math.log(p)-2*Math.log(x);
 return {L,x,p,log10GapUpper:logGap/Math.LN10,log10Time90:logT90/Math.LN10}}
let bitLarge=[];for(let L of [8,16,32,64,128,256,1024])for(let x of [.5,.51,.75,1,2])bitLarge.push(stableBit(L,x));
// Microscopic finite-degeneracy, closed Laplacian sector: actual local alpha<->beta permutation of color states.
// For each macro state, enumerate microstates of product blank/record labels, count expanded edge multiplicities and
// verify exact symmetric block matrix per macro pair with no numerical fitting.
let microChecks=0,microRows=[];
function eachColor(o,G,b,m,f){let c=new Int8Array(G.n);function go(i){if(i===G.n){f(c);return}for(let a=0;a<((o>>i&1)?m:b);a++){c[i]=a;go(i+1)}}go(1)}
for(let [L,b,m] of [[1,2,1],[2,2,1],[2,4,3],[3,2,1],[2,1,2]]){
 let G=chain(L),r=enumerate(G,false),N=G.n-1,weights=r.Q.map(([o])=>{let k=pop(o)-1;return b**(N-k)*m**k}),Z=weights.reduce((a,b)=>a+b,0),macroDegree=[],microTotal=0,directed=0,maxProjection=0;
 for(let i=0;i<r.Q.length;i++){let [o,d]=r.Q[i],actual=0,deg=0,counts=new Map();eachColor(o,G,b,m,(c)=>{
 actual++;let locDegree=0;
 for(let j of r.arcs[i]){let [p,q]=r.Q[j],v=Math.log2(o^p);assert(Number.isInteger(v)&&v>0);let nnew=(p>>v&1)?m:b;
  for(let target=0;target<nnew;target++){
   let old=c[v],cc=c.slice();cc[v]=target;let [z,e]=toggle(G,p,q,v);assert(z===o&&e===d);assert(old<((z>>v&1)?m:b));counts.set(j,(counts.get(j)||0)+1);locDegree++;microChecks++;
  }
 } if(actual===1)deg=locDegree;else assert(deg===locDegree);
 });assert(actual===weights[i]);microTotal+=actual;directed+=actual*deg;macroDegree.push(deg);
 for(let j of r.arcs[i]){let a=counts.get(j),amp=a/Math.sqrt(weights[i]*weights[j])/b;maxProjection=Math.max(maxProjection,Math.abs(amp-Math.sqrt(m/b)));assert(a===weights[i]*((pop(r.Q[j][0])>pop(o))?m:b))}
 }
 assert(microTotal===Z&&maxProjection<1e-12);let x=m/b,th=moment(L,x);let expectation=weights.reduce((s,w,i)=>s+w*(pop(r.Q[i][0])-1),0)/Z/(2*L);assert(Math.abs(expectation-th.density)<1e-12);
 microRows.push({L,b,m,x,states:microTotal,directedTransitions:directed,macroStates:r.states,meanDensity:expectation,maxProjection});
}
let result={allGraphs:{graphChecks,allStates,allTr,independentChecks,noncommutingWitnesses},native,chains,checks,rkResidual,ratioResidual,thermodynamic,lossChecks,lossPassRows,bath,bitChecks,bitSmall,bitLarge,microChecks,microRows};
if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
