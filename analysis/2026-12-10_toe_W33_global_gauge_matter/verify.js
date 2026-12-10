"use strict";
function verify(){
const I=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},mod=x=>(x%3+3)%3,P=[];
for(let k=1;k<81;k++){let x=I(4).map(i=>Math.floor(k/3**i)%3),j=x.findIndex(y=>y);if(x[j]===1)P.push(x)}let sp=(x,y)=>mod(x[0]*y[2]+x[1]*y[3]-x[2]*y[0]-x[3]*y[1]),lines=new Map();
for(let i=0;i<40;i++)for(let j=i+1;j<40;j++)if(sp(P[i],P[j])===0){let a=I(40).filter(k=>I(3).some(s=>I(3).some(t=>(s||t)&&P[k].every((x,l)=>x===mod(s*P[i][l]+t*P[j][l])))));lines.set(a.join(),a)}
let L=[...lines.values()],C=L.flatMap((l,j)=>l.map(i=>[i,j+40])),N=80,adj=I(N).map(()=>[]);C.forEach(([a,b],i)=>{adj[a].push([b,i]);adj[b].push([a,i])});ck(adj.every(a=>a.length===4),"regular");
let oct=new Map(),DFS=(path,es)=>{let a=path.at(-1);if(path.length===8){let e=adj[a].find(([b])=>b===path[0]);if(e){let z=[...es,e[1]],key=z.slice().sort((a,b)=>a-b).join();if(!oct.has(key))oct.set(key,z)}return}for(let [b,e] of adj[a])if(b>path[0]&&!path.includes(b))DFS([...path,b],[...es,e])};for(let a=0;a<N;a++)DFS([a],[]);
let cycles=[...oct.values()],bit=i=>1n<<BigInt(i),mask=a=>a.reduce((s,i)=>s|bit(i),0n),cm=cycles.map(mask),rank=A=>{let p=new Map();for(let x of A)while(x){let i=x.toString(2).length-1;if(p.has(i))x^=p.get(i);else{p.set(i,x);break}}return p.size};ck(rank(cm)===81,"cycle span");
let seed=1729,rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32},shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){let j=Math.floor(rand()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
function match(block){let B=Array(40).fill(-1),be=Array(40).fill(-1);function aug(a,S){for(let [b,e] of shuffle(adj[a]))if(!block.has(e)&&!S.has(b)){S.add(b);if(B[b-40]<0||aug(B[b-40],S)){B[b-40]=a;be[b-40]=e;return true}}return false}for(let a of shuffle(I(40)))ck(aug(a,new Set()),"matching");return be}
function balanced(x){return adj.every(a=>a.filter(([_,i])=>x&bit(i)).length===2)}
let alt=cycles.map(c=>[mask(c.filter((_,i)=>i%2===0)),mask(c.filter((_,i)=>i%2===1))]),flips=x=>alt.map(([a,b],i)=>((x&cm[i])===a||(x&cm[i])===b)?i:-1).filter(i=>i>=0);
let states=new Set(),h={},min=Infinity,max=0,witness=null;for(let t=0;t<256;t++){let m=match(new Set()),n=match(new Set(m)),x=mask([...m,...n]);ck(balanced(x),"balanced");states.add(String(x));let f=flips(x).length;h[f]=(h[f]||0)+1;if(f<min){min=f;witness=x}max=Math.max(max,f)}
let x=witness,walk=new Set([String(x)]),attempts=0;for(let t=0;t<4096;t++){let f=flips(x);if(!f.length)break;let i=f[Math.floor(rand()*f.length)];x^=cm[i];ck(balanced(x),"ring exchange");walk.add(String(x));attempts++}
let symRank=rank(cm),panelTri=80*4,adjEdges=80*6,cycleSpace=adjEdges-160+1;return {points:40,lines:40,chambers:160,panels:80,apartmentCycles:cycles.length,incidenceCycleRank:81,apartmentRank:symRank,chamberGraphEdges:adjEdges,chamberGraphCycleRank:cycleSpace,panelTriangleRank:80*3,totalFluxRank:80*3+symRank,matchingSamples:states.size,alternatingApartmentCountHistogram:h,minFlipsInSample:min,maxFlipsInSample:max,walkSteps:attempts,walkDistinct:walk.size,balancedWitness:witness.toString()};
}
console.log(JSON.stringify(verify(),null,2));
