const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-10_toe_hidden_graph_recoupling/projective_graph_results.json","analysis/2026-12-10_toe_projective_vacuum_defects/projective_lift_results.json"];
function verify(d){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},P=JSON.parse(d[0]).edgeToConjugatePair,g=JSON.parse(d[1]).outerPermutation,stars=R(57).map(i=>R(171).filter(j=>P[j].edge.split(",").includes(String(i)))),opp=stars.map(a=>a.map(i=>g[i])),inc=stars.map(a=>opp.map(b=>a.some(i=>b.includes(i)))),edges=[],ix=new Map();
for(let i of R(57))for(let j of R(57))if(inc[i][j]){ix.set(i+","+j,edges.length);edges.push([i,57+j])}
const face=(a,b,c,e)=>[ix.get(a+","+c)+1,-ix.get(b+","+c)-1,ix.get(b+","+e)+1,-ix.get(a+","+e)-1],key=w=>w.map(Math.abs).sort((a,b)=>a-b).join(),mask=w=>w.reduce((s,x)=>s|1n<<BigInt(Math.abs(x)-1),0n);
let native=R(171).map(k=>face(...R(57).filter(i=>stars[i].includes(k)),...R(57).filter(i=>opp[i].includes(k)))),ns=new Set(native.map(key)),extra=[];for(let i of R(57))for(let j of R(i)){let L=R(57).filter(k=>inc[i][k]&&inc[j][k]);for(let a of R(L.length))for(let b of R(a)){let w=face(i,j,L[a],L[b]);if(!ns.has(key(w)))extra.push(w)}}
ck(extra.length===2565,"faces");
function insert(B,x){while(x){let k=x.toString(2).length-1;if(B.has(k))x^=B.get(k);else{B.set(k,x);return true}}return false}
let base=new Map();native.forEach(w=>insert(base,mask(w)));ck(base.size===171,"native");let E=extra.map(mask),seed=235981,rng=()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0};
let checkpoints=[0,100,200,300,350,399,400,450,500,600,800,1000,1500,2000,2565],stats=checkpoints.map(m=>({m,sum:0,min:400,max:0,zero:0})),firstFull=[];
for(let trial=0;trial<64;trial++){let order=R(E.length);for(let i=order.length-1;i>0;i--){let j=rng()%(i+1);[order[i],order[j]]=[order[j],order[i]]}let B=new Map(base),first=0;for(let m=0;m<=E.length;m++){if(m)insert(B,E[order[m-1]]);let b=571-B.size;if(!b&&!first)first=m;let s=stats.find(x=>x.m===m);if(s){s.sum+=b;s.min=Math.min(s.min,b);s.max=Math.max(s.max,b);s.zero+=Number(!b)}}ck(first,"full");firstFull.push(first)}
let adj=R(114).map(()=>[]);for(let [i,[a,b]] of edges.entries()){adj[a].push([b,i+1]);adj[b].push([a,i+1])}
// collapse one distinct edge per native square, then spanning tree on remaining graph.
let removed=new Set(native.map(w=>Math.abs(w[0]))),tree=new Set(),Q=[0],seen=new Set(Q);for(let a of Q)for(let [b,k] of adj[a])if(!removed.has(k)&&!seen.has(b)){seen.add(b);Q.push(b);tree.add(k)}ck(seen.size===114,"collapse connected");
const inv=w=>w.slice().reverse().map(x=>-x),reduce=w=>{let a=[];for(let x of w)if(a.at(-1)===-x)a.pop();else a.push(x);while(a.length>1&&a[0]===-a.at(-1)){a.shift();a.pop()}return a};
let sub=new Map();for(let w of native){let x=w[0];sub.set(Math.abs(x),x>0?inv(w.slice(1)):w.slice(1))}
let rel=extra.map((w,i)=>({i,w:reduce(w.flatMap(x=>sub.has(Math.abs(x))?(x>0?sub.get(x):inv(sub.get(-x))):[x]).filter(x=>!tree.has(Math.abs(x))))})),gens=new Set(R(684).map(i=>i+1).filter(i=>!tree.has(i)&&!removed.has(i))),chosen=[],lengths={};
while(gens.size){let best=null;for(let r of rel){if(!r.w.length||best&&r.w.length>best.w.length)continue;let h={};for(let x of r.w)h[Math.abs(x)]=(h[Math.abs(x)]||0)+1;let j=r.w.findIndex(x=>h[Math.abs(x)]===1);if(j>=0&&(!best||r.w.length<best.w.length))best={...r,j};if(best?.w.length===1)break}if(!best)break;let {i,w,j}=best,x=w[j],a=Math.abs(x),t=w.slice(j+1).concat(w.slice(0,j)),v=x>0?inv(t):t;chosen.push(i);lengths[w.length]=(lengths[w.length]||0)+1;gens.delete(a);rel=rel.filter(r=>r.i!==i).map(r=>({i:r.i,w:reduce(r.w.flatMap(y=>y===a?v:y===-a?inv(v):[y]))})).filter(r=>r.w.length);ck(rel.every(r=>r.w.length<10000),"growth")}
let B=new Map(base),minimalRanks=[];for(let i of chosen){ck(insert(B,E[i]),"independent");minimalRanks.push(B.size)}
// Hodge trace moments on signed face-boundary Gram, using edge-based sparse row lists.
function moments(f){let by=R(684).map(()=>[]);for(let [i,w] of f.entries())for(let x of w)by[Math.abs(x)-1].push([i,Math.sign(x)]);let M=R(684).map(()=>new Int32Array(684));for(let w of f)for(let x of w)for(let y of w)M[Math.abs(x)-1][Math.abs(y)-1]+=Math.sign(x*y);let t1=0,t2=0,t3=0,deg={};for(let i of R(684)){t1+=M[i][i];deg[M[i][i]]=(deg[M[i][i]]||0)+1;for(let j of R(684))if(M[i][j]){t2+=M[i][j]**2;for(let k of R(684))if(M[j][k])t3+=M[i][j]*M[j][k]*M[k][i]}}return {trace:[t1,t2,t3],edgeFaceDegrees:deg}}
return {native:171,additional:2565,randomTrials:64,curve:stats.map(({sum,...s})=>({...s,mean:sum/64})),firstFull,firstFullMean:firstFull.reduce((s,x)=>s+x,0)/64,firstFullRange:[Math.min(...firstFull),Math.max(...firstFull)],minimalSimplyConnected:{chosen,remaining:gens.size,relatorLengths:lengths,b1:571-B.size,b2:171+chosen.length-B.size},hodgeMoments:{native:moments(native),minimal:moments(native.concat(chosen.map(i=>extra[i]))),full:moments(native.concat(extra))}};
}
const root=path.resolve(__dirname,'../..');
console.log(JSON.stringify(verify(paths.map(p=>fs.readFileSync(path.join(root,p),'utf8'))),null,2));
