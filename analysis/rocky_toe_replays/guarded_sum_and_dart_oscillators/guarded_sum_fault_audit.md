# A guarded geometry SUM passes an X-fault detection test but fails correction

This replays the chosen 24-reversal, distance-(3,6) witness in the [parallel guarded SUM study](https://github.com/wilcompute/W33-Theory/commit/d0eb252478ecc79d588fd8f7771b8927eb35e405). It separates data-code distance, ideal postselected fault detection and full correction. Background on code deformation as gauge fixing: [Vuillot et al.](https://arxiv.org/abs/1810.10037). Flag methods such as [Chao–Reichardt](https://doi.org/10.1103/PRXQuantum.1.010302) motivate extra syndrome history, not a claim that the guarded Heawood circuit already implements them.

## Explicit circuit model

The replay rebuilds the 21-edge Heawood complex, the fixed vertex-shift quotient, the two neutral reservoir qutrits and the selected transvections from the pinned witness's masks/options. It checks both active basis columns **at every stage**, including the final logical SUM and clean reservoir. One more neutral scratch qutrit implements each same-genus transvection x→x+u l(x) as:

1. Compute l(x) into temporary scratch by data-to-scratch SUMs.
2. Apply the one or two scratch-to-data shifts of u.
3. Uncompute l(x), unchanged because l(u)=0.

Up/down moves use the two-reservoir compute/shift maps as in the pinned transfer. The elementary link-to-scratch SUM expansion is an algebraic baseline; individual bare SUMs here need not commute with vertex gauge shifts. A microscopic gauge-preserving implementation can use the earlier charged-carrier readout instead and has a different fault table. This replay does not substitute for that table, nor does it model faults in the stable-check detector, ancilla initialization, geometry, occupancy, or Pauli Z phases.

## Exact detection versus correction

We propagate every nonidentity two-register **X-type** Pauli on the support of each of 483 elementary SUM locations, immediately after the ideal gate. At a checkpoint evaluate exact face+guard syndromes and reservoir and scratch resets. Distinct final shift vectors modulo the fixed vertex X stabilizers with the same syndrome are physically indistinguishable to a syndrome-only decoder. When the difference has nonzero active-code quotient, it is a logical ambiguity, not two equivalent representatives.

- An endpoint-only detector rejected all 3,864 tested X-type gate faults, but **252 endpoint syndrome bins** contain distinct logical classes. Even among 1,050 single data-edge boundary faults allowed at unknown stage, **100 bins** are ambiguous.
- With an ideal syndrome checkpoint after *each* complete reversal, **nine individual transvection gadgets** still have ambiguity: stages 2 and 23 have twelve ambiguous bins each; stages 4, 6, 10, 13, 17, 19 and 21 have four each. No undetectable nonzero X logical was found in this model. Thus ideal postselected acceptance is a useful weaker claim, but an unflagged correction guarantee is impossible for this decomposition.
- Explicit stage-2 collision (edge indices 0–20, reservoirs 21–22, scratch 23): X exponents (2,1) on edge 15 and scratch immediately after elementary gate 12, versus (1,2) on edge 9 and scratch after gate 23, both give syndrome 1000202002. Their outgoing quotient+reservoir+scratch words are 22110111002 and 00200002002. The difference commutes with all checkpoint stabilizers and is a nonzero active logical. Later perfect checkpoints cannot distinguish these two errors: the same subsequent ideal circuit transports their difference as a logical operator at every guarded stage. One may reject the common syndrome instead of correcting it.
- Reordering the commuting compute or uncompute SUMs cannot fix this X-fault problem. In either block a touched data control appears at most once; a post-gate X on that control and on the scratch target commutes with every other SUM in the block. The only remaining freedom is the order of the one or two scratch-controlled writes. Reversing it leaves each of the nine ambiguity counts unchanged in the exact replay.

The natural next attempt is to design flags or an encoded scratch/transport whose **physical** fault record distinguishes these collisions, then inject faults in those flags too. An ideal output verifier does not close that recursion.

## Replay

Save the JavaScript below as a file and pass the pinned [guarded witness JSON](https://github.com/wilcompute/W33-Theory/blob/d0eb252478ecc79d588fd8f7771b8927eb35e405/data/toe_20261204_heawood_guarded_SUM_exact.json) as the first argument. This verifier does not regenerate the parallel holonomy search.

```js

function audit(cert){
const r=n=>Array.from({length:n},(_,i)=>i), m=x=>(x%3+3)%3, dot=(a,b)=>m(a.reduce((s,v,i)=>s+v*b[i],0)), unit=(n,i)=>r(n).map(j=>+(j===i));
const aadd=(a,b,k=1)=>a.map((v,i)=>m(v+k*b[i]));
const off=[0,6,4], lab=r(21).map(i=>[Math.floor(i/3),i%3]), l=(a,b)=>(a+off[b])%7, ix=(a,b)=>3*((a%7+7)%7)+b;
const P=lab.map(([a,b])=>ix(a,(b+1)%3)),Q=lab.map(([a,b])=>ix(l(a,b)-off[(b+1)%3],(b+1)%3)),Pi=P.map((_,i)=>P.indexOf(i)),Qi=Q.map((_,i)=>Q.indexOf(i));
const edges=lab.map(([a,b])=>[a,7+l(a,b)]), star=r(14).map(v=>r(21).filter(i=>edges[i].includes(v)));
const tree=[],ch=[],par=r(14),find=v=>{while(v!==par[v])v=par[v];return v};
for(let j of r(21)){let [a,b]=edges[j].map(find);if(a!==b){tree.push(j);par[a]=b}else ch.push(j)}
function gauge(x){const p=r(14).map(()=>null),t=[0];p[0]=0;for(let v of t)for(let e of tree){const [u,w]=edges[e];if(v===u&&p[w]===null){p[w]=m(p[u]+x[e]);t.push(w)}if(v===w&&p[u]===null){p[u]=m(p[w]-x[e]);t.push(u)}}
return ch.map(e=>m(x[e]-p[edges[e][1]]+p[edges[e][0]]))}
function fs(b){let p=P.map((x,i)=>(b>>lab[i][0]&1)?Pi[i]:x),q=Q.map((x,i)=>(b>>(7+l(...lab[i]))&1)?Qi[i]:x),seen=new Set(),rs=[];
for(let e of r(21))if(!seen.has(e)){let row=r(21).map(()=>0),i=e;while(!seen.has(i)){seen.add(i);row[i]++;row[q[i]]--;i=p[q[i]]}rs.push(row.map(m))}return rs}
function rref(A){A=A.map(x=>x.slice());let u=0,P=[];for(let j of r(8)){let v=A.findIndex((x,i)=>i>=u&&x[j]);if(v<0)continue;[A[v],A[u]]=[A[u],A[v]];A[u]=A[u].map(x=>m(x*A[u][j]));for(let i of r(A.length))if(i!==u)A[i]=aadd(A[i],A[u],-A[i][j]);P.push(j);u++}
return [A.slice(0,u),P]}
function space(F){let [A,P]=rref(F.map(x=>ch.map(j=>x[j])));return r(8).filter(j=>!P.includes(j)).map(j=>{let x=unit(21,ch[j]);for(let k of r(P.length))x[ch[P[k]]]=m(-A[k][j]);return x.concat(0,0,0)})}
const lift=v=>r(21).map(i=>ch.includes(i)?v[ch.indexOf(i)]:0).concat(0,0,0);
const adj=(x,g)=>{let [a,b,k]=g;x=x.slice();x[b]=m(x[b]+k*x[a]);return x};
const apply=(x,G)=>G.reduce(adj,x);
function map(a,b,s,tag){
const F=fs(a),H=fs(b),g=F.length,h=H.length;
if(g<h)return map(b,a,s,0).reverse().map(([i,j,k])=>[i,j,m(-k)]);
const p=F.filter(x=>s.some(i=>x[i])),q=H.filter(x=>s.some(i=>x[i]));
if(g>h){
 const [e,f]=s;let A=p[0][e],B=p[0][f],C=p[1][e],D=p[1][f],det=m(A*D-B*C);
 if(!det)throw Error('minor');const K=[[D,-B],[-C,A]].map(z=>z.map(v=>m(det*v)));
 return [...[e,f].flatMap((j,u)=>[21,22].map((i,v)=>[i,j,K[u][v]])), ...[0,1].flatMap(u=>r(21).map(i=>[i,21+u,m(-p[u][i])]))].filter(g=>g[2]);
}
if(JSON.stringify(rref(F.map(z=>ch.map(i=>z[i])))[0])===JSON.stringify(rref(H.map(z=>ch.map(i=>z[i])))[0]))return [];
const opts=[],seen=new Set(),low=Math.min(a,b),U=space(fs(low));
for(let i of [0,1,2])for(let j of [0,1,2]){
let e=s[0],f=s[1],u=aadd(unit(21,e).map(v=>i*v),unit(21,f),j),aa=dot(p[0],u),bb=dot(q[0],u);
if(!aa||!bb)continue;
const row=p[0].map((v,i)=>m(aa*v-bb*q[0][i]));
const k=U.map(x=>gauge(aadd(x.slice(0,21),u,(a<b?1:-1)*dot(row,x))).join("")).join(",");
if(seen.has(k))continue;seen.add(k);
let G=[...r(21).map(t=>[t,23,row[t]]),[23,e,i],[23,f,j],...r(21).map(t=>[t,23,m(-row[t])])].filter(g=>g[2]);
opts.push(G)
}
if(!opts[tag])throw Error("tag");
return opts[tag]
}
const stages=cert.exact_stage_checks;
const masks=stages.map(s=>s.mask), opts=cert.loop.map(v=>Math.floor(v/14));
const G=cert.loop.map((v,i)=>map(masks[i],masks[i+1],star[v%14],opts[i]));
let A=stages[0].active_basis.map(lift);
for(let t of r(G.length)){
 A=A.map(x=>apply(x,G[t]));let target=stages[t+1].active_basis;
 if(A.some((x,i)=>gauge(x).join("")!==target[i].join("")||x.slice(21).some(Boolean)))throw Error("lift witness "+t)
}
const syndrome=(x,t)=>fs(masks[t]).concat(stages[t].guards.map(g=>{let out=r(21).map(()=>0);g.edges.forEach(([i,v])=>out[i]=v);return out})).map(row=>dot(row,x)).concat(x.slice(21)).join("");
const gaugeKey=x=>gauge(x).concat(x.slice(21)).join("");
const X=(j,c)=>unit(24,j).map(v=>v*c);
function tally(E,t){
 let bins={},silent=[],count=0,amb=[];
 for(let [x,loc] of E){
    const s=syndrome(x,t),q=gaugeKey(x),b=bins[s]??=new Map();
    if(!b.has(q))b.set(q,loc);
    if(!/[^0]/.test(s)&&/[^0]/.test(q)){count++;if(silent.length<4)silent.push([loc,x.map((v,i)=>[i,v]).filter(x=>x[1]),q])}
 }
 for(let [s,b] of Object.entries(bins))if(b.size>1)amb.push([s,[...b]]);
 return {cases:E.length,silentCount:count,ambiguousBins:amb.length,witnesses:silent,collision:amb[0]??null}
}
const boundary=[];
for(let t of r(G.length+1))for(let j of r(21))for(let c of [1,2])boundary.push([G.slice(t).reduce(apply,X(j,c)),[t,j,c]]);
const per=[],eg=[],patterns=[];
for(let t of r(G.length)){
 let E=[];
 for(let k of r(G[t].length)){
    const [i,j]=G[t][k];
    for(let a of [0,1,2])for(let b of [0,1,2])if(a||b)
     {let x=apply(aadd(X(i,a),X(j,b)),G[t].slice(k+1)), loc=[t+1,k+1,i,j,a,b]; E.push([x,loc]); let mask=0; for(let u=t+1;u<=G.length;u++){if(/[1-2]/.test(syndrome(x,u)))mask|=1<<(u-1);if(u<G.length)x=apply(x,G[u]);} eg.push([x,loc]); patterns.push(mask); }
 }
 per.push(tally(E,t+1))
}
const M=[...new Set(patterns)].filter(Boolean);const hard=M.filter(x=>!M.some(y=>y!==x&&(x&y)===y));let solution=0,score=25;
function cover(left,chosen,n){
 if(n>=score)return;
 if(!left.length){score=n;solution=chosen;return;}
 let s=left.reduce((a,b)=>pop(a)<=pop(b)?a:b);
 while(s){let v=s&-s;s^=v;cover(left.filter(z=>!(z&v)),chosen|v,n+1);}
}
function pop(x){let n=0;while(x){x&=x-1;n++;}return n;}
cover(hard,0,0);

function rankOrder(T,t){
 const b=new Map(),bad=new Set();let silent=0;
 for(let i of r(T.length)){
  const [e,f]=T[i];
  for(let a of [0,1,2])for(let c of [0,1,2])if(a||c){
   const x=apply(aadd(X(e,a),X(f,c)),T.slice(i+1)),s=syndrome(x,t),q=gaugeKey(x);
   if(b.has(s)&&q!==b.get(s))bad.add(s);if(!b.has(s))b.set(s,q);
   if(!/[^0]/.test(s)&&/[^0]/.test(q))silent++;
  }
 }
 return [silent,bad.size]
}
const ordering=[];
for(let t of r(G.length)){
 if(!per[t].ambiguousBins)continue;
 const n=G[t].findIndex(g=>g[0]===23),u=G[t].findIndex((g,i)=>i>n&&g[0]!==23);
 if(n<0||u<0)continue;
 const f=G[t].slice(0,n),w=G[t].slice(n,u),v=G[t].slice(u);
 if(w.length>2)throw Error("write count");
 const z=rankOrder(f.concat(w.slice().reverse(),v),t+1);
 ordering.push({stage:t+1,original:per[t].ambiguousBins,reverse:z});
}
return {ordering,endpointGate:tally(eg,G.length),perDetect:patterns.filter(x=>x===0).length,
checkpoints:r(24).filter(i=>solution>>i&1).map(i=>i+1),nHard:hard.length,gateCounts:G.map(x=>x.length),boundaryEndOnly:tally(boundary,G.length),per,gateFaults:per.reduce((s,x)=>s+x.cases,0),silentGate:per.reduce((s,x)=>s+x.silentCount,0),badStages:per.flatMap((x,i)=>x.silentCount||x.ambiguousBins?[[i+1,x]]:[])};
}

const raw=require('node:fs').readFileSync(process.argv[2],'utf8');
const cert=JSON.parse(raw).thresholds[0].SUM;
console.log(JSON.stringify(audit(cert),null,2));
```
