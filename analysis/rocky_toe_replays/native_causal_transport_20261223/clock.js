
"use strict";const assert=require("node:assert/strict");
const pi=Math.PI,mod=(x,n)=>(x%n+n)%n,P=6**7,pow=Array.from({length:7},(_,i)=>6**i);
const edges=[];for(let i=0;i<7;i++)for(let j=i+1;j<7;j++)edges.push([i,j]);const E=21,FULL=(1<<21)-1;
const idx=(i,j)=>edges.findIndex(([a,b])=>a===Math.min(i,j)&&b===Math.max(i,j));
const native=Array.from({length:7},(_,i)=>[1,3,2,6,4,5].map(a=>(a+i)%7));
const order=mask=>native.map((a,i)=>mask>>i&1?[a[0],...a.slice(1).reverse()]:a);
const enc=p=>p.reduce((s,x,i)=>s+x*pow[i],0),dec=c=>Array.from({length:7},(_,i)=>Math.floor(c/pow[i])%6);
function live(mask){
 let O=order(mask).map((r,i)=>r.map(j=>idx(i,j))),inc=O.map(row=>row.reduce((m,e)=>m|(1<<e),0));
 let maps=O.map(row=>{let a=new Map([[0,row.reduce((m,e)=>m|(1<<e),0)]]);for(let f=0;f<6;f++){let S=0;for(let l=1;l<6;l++){S|=1<<row[(f+l-1)%6];a.set(S,1<<row[(f+l)%6]);}}a.set(row.reduce((m,e)=>m|(1<<e),0),0);return a});
 let memo=new Map(),ptr=Array(7).fill(-1),out=new Set();
 function count(S){if(S===FULL)return 1;if(memo.has(S))return memo.get(S);let c=0,can=maps.map((a,i)=>a.get(S&inc[i]));for(let e=0;e<E;e++){let b=1<<e;if(S&b)continue;let [i,j]=edges[e];if((can[i]&b)&&(can[j]&b))c+=count(S|b);}memo.set(S,c);return c;}
 function enumerate(S){if(S===FULL){out.add(enc(ptr));return;}let can=maps.map((a,i)=>a.get(S&inc[i]));for(let e=0;e<E;e++){let b=1<<e;if(S&b)continue;let [i,j]=edges[e];if(!(can[i]&b)||!(can[j]&b)||!count(S|b))continue;let p=ptr[i],q=ptr[j];if(p===-1)ptr[i]=O[i].indexOf(e);if(q===-1)ptr[j]=O[j].indexOf(e);enumerate(S|b);ptr[i]=p;ptr[j]=q;}}
 count(0);enumerate(0);return out;
}
let all=new Set(),byMask=new Map();for(let mask of [7,11]){
 let O=order(mask),S=live(mask);assert(S.size===(mask===7?196:420));
 for(let a=1;a<=6;a++)for(let b=0;b<7;b++){
  let f=x=>mod(a*x+b,7),m=Array.from({length:7},(_,i)=>i).reduce((s,i)=>(mask>>i&1)?s|(1<<f(i)):s,0),O2=order(m);
  for(let c of S){let p=dec(c),p2=Array(7).fill(0);for(let i=0;i<7;i++)p2[f(i)]=O2[f(i)].indexOf(f(O[i][p[i]]));
    let k=m*P+enc(p2);all.add(k);
    let m3=127-m,O3=order(m3),p3=p2.map((x,i)=>O3[i].indexOf(O2[i][mod(x-1,6)]));all.add(m3*P+enc(p3));}
 }
}
assert(all.size===19992);let keys=[...all].sort((a,b)=>a-b),id=new Map(keys.map((k,i)=>[k,i])),N=keys.length;
let masks=new Set(keys.map(x=>Math.floor(x/P)));assert(masks.size===70);
let graph=Array.from({length:N},()=>[]),pEdges=[],oEdges=[],prev=Array.from({length:N},(_,i)=>i),size=Array(N).fill(1);
function find(x){while(prev[x]!==x){prev[x]=prev[prev[x]];x=prev[x];}return x;}function join(x,y){x=find(x);y=find(y);if(x!==y){if(size[x]<size[y])[x,y]=[y,x];prev[y]=x;size[x]+=size[y];}}
for(let u=0;u<N;u++){
 let key=keys[u],m=Math.floor(key/P),code=mod(key,P),p=dec(code),O=order(m);
 // Forward mutual swaps
 for(let e=0;e<E;e++){let [a,b]=edges[e];if(O[a][p[a]]!==b||O[b][p[b]]!==a)continue;let q=p.slice();q[a]=(q[a]+1)%6;q[b]=(q[b]+1)%6;let v=id.get(m*P+enc(q));assert(v!==undefined);graph[u].push([v,e]);graph[v].push([u,e]);pEdges.push([u,v,e]);}
 for(let a=0;a<7;a++){let mm=m^(1<<a);if(!masks.has(mm))continue;for(let i=0;i<6;i++){let v=id.get(mm*P+code+(i-p[a])*pow[a]);if(v!==undefined&&u<v){oEdges.push([u,v]);graph[u].push([v,-1]);graph[v].push([u,-1]);join(u,v);}}}
}
assert(pEdges.length===31500&&oEdges.length*2===48888);
let orientationSizes=new Map();for(let i=0;i<N;i++){let k=find(i);orientationSizes.set(k,(orientationSizes.get(k)||0)+1);}
const closedSingle=pEdges.filter(([u,v])=>find(u)===find(v)),singleLabels=new Set(closedSingle.map(x=>x[2]));

let shortLoops=[],shortDegrees=Array(N).fill(0);
for(let e=0;e<E;e++){
 let best=null;
 for(let [u,v,label] of closedSingle){if(label!==e)continue;
  // Find orientation-only path of length four (minimum: two pointer changes,
  // each requires even flips to restore its orientation).
  const start=v,goal=u;let todo=[[start,[]]],seen=new Set([start]),res=null;
  for(let k=0;k<todo.length;k++){let [x,path]=todo[k];if(x===goal){res=path;break;}if(path.length===4)continue;
    for(let [y,lab] of graph[x])if(lab<0&&!seen.has(y)){seen.add(y);todo.push([y,path.concat(y)]);}
  }
  if(res){best={e,loop:[u,v,...res],len:1+res.length};break;}
 }
 assert(best&&best.len===5);shortLoops.push(best);
}

let idRoot=shortLoops[0].loop[0],d0=Array(N).fill(-1),todo0=[idRoot];d0[idRoot]=0;
for(let i=0;i<todo0.length;i++)for(let [v,e] of graph[todo0[i]])if(e<0&&d0[v]<0){d0[v]=d0[todo0[i]]+1;todo0.push(v);}
assert(todo0.length===19488);
let identityRadius=Math.max(...d0),loopRadius=Math.max(...shortLoops.map(w=>d0[w.loop[0]]));
const I=[0,1,2,3,4,5,6],comp=(a,b)=>b.map(x=>a[x]),inverse=a=>I.map(i=>a.indexOf(i));
const swaps=edges.map(([a,b])=>I.map(i=>i===a?b:i===b?a:i)),tr=e=>e<0?I:swaps[e];
let gauge=Array(N).fill(null),dist=Array(N).fill(-1);gauge[0]=I;dist[0]=0;let Q=[0];
for(let i=0;i<Q.length;i++){let u=Q[i];for(let [v,e] of graph[u])if(gauge[v]===null){gauge[v]=comp(tr(e),gauge[u]);dist[v]=dist[u]+1;Q.push(v);}}
assert(Q.length===N);let gens=new Map();
for(let u=0;u<N;u++)for(let [v,e] of graph[u]){let g=comp(inverse(gauge[v]),comp(tr(e),gauge[u]));gens.set(g.join(""),g);}
gens.delete(I.join(""));
let grp=new Map([[I.join(""),I]]),queue=[I],picked=[];
for(let g of gens.values()){if(grp.has(g.join("")))continue;picked.push(g);for(let k=0;k<queue.length;k++)for(let h of picked){let x=comp(h,queue[k]),s=x.join("");if(!grp.has(s)){grp.set(s,x);queue.push(x);}}}
let trans=Array.from(grp.values()).filter(g=>g.filter((x,i)=>x!==i).length===2).length;
let sizeHist={};for(let s of orientationSizes.values())sizeHist[s]=(sizeHist[s]||0)+1;

const fact=n=>Array.from({length:n},(_,i)=>i+1).reduce((a,b)=>a*b,1);
function parts(n,k,max=n){if(n===0)return [[]];if(k===0)return [];let out=[];for(let a=Math.min(n,max);a>=1;a--)for(let r of parts(n-a,k-1,a))out.push([a,...r]);return out;}
const sectors=parts(7,3).map(p=>{let hook=1,u=1,c=0;for(let i=0;i<p.length;i++)for(let j=0;j<p[i];j++){let h=p[i]-j+p.slice(i+1).filter(x=>x>j).length;hook*=h;u*=(3+j-i)/h;c+=j-i;}return {p,dimSpecht:fact(7)/hook,multiplicity:Math.round(u),transpositionLaplacian:21-c};});
assert(sectors.reduce((s,{dimSpecht,multiplicity})=>s+dimSpecht*multiplicity,0)===3**7);assert(Math.min(...sectors.slice(1).map(x=>x.transpositionLaplacian))===7);
let geomD=2*Math.max(...dist),fullN=52894082662848,rankD=21*(62+40),fullD=geomD*(rankD+1)+rankD;
let projectedLoopLength=2*(geomD+loopRadius)+5,projectedDataGapLowerSWAP=2/(15*N*projectedLoopLength),projectedDataGapLowerSqrtSWAP=1/(15*N*projectedLoopLength);
let covers=[1,2,3,5,8,12,20,40].map(k=>{let V=7*k*k,E=3*V;return {k,V,E,clockGapUpper:2*V*Math.sin(pi/(3*E))**2};});
console.log(JSON.stringify({sectors,geomD,fullN,rankD,fullD,fullGeometryGapLower:4/(fullN*fullD),projectedLoopLength,projectedDataGapLowerSWAP,projectedDataGapLowerSqrtSWAP,covers,N,masks:masks.size,pEdges:pEdges.length,orientationEdges:oEdges.length,orientationComponents:orientationSizes.size,orientationComponentSizeHistogram:sizeHist,singleExchangeClosedPaths:closedSingle.length,singleLabels:[...singleLabels],shortLoops,identityRadius,loopRadius,spanningRadius:Math.max(...dist),uniqueHolonomies:gens.size,holonomyGroupOrder:grp.size,transpositions:trans,picked},null,2));
