
"use strict";const assert=require("node:assert/strict");
const mod=(x,n)=>(x%n+n)%n,P=6**7,pow=Array.from({length:7},(_,i)=>6**i);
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

const nData=7*N,nArc=(pEdges.length+oEdges.length)*7;
let eu=new Int32Array(nArc),ev=new Int32Array(nArc),dx=new Int8Array(nArc),dy=new Int8Array(nArc),deg=new Int16Array(nData),ix=0;
const dir={1:[1,0],2:[0,1],3:[1,1],4:[-1,-1],5:[0,-1],6:[-1,0]};
function arc(u,v,a,b,delta){let X=7*u+a,Y=7*v+b;eu[ix]=X;ev[ix]=Y;dx[ix]=delta[0];dy[ix]=delta[1];deg[X]++;deg[Y]++;ix++;}
for(let [u,v,e] of pEdges){let [a,b]=edges[e],w=dir[mod(b-a,7)];for(let c=0;c<7;c++){if(c===a)arc(u,v,c,b,w);else if(c===b)arc(u,v,c,a,w.map(x=>-x));else arc(u,v,c,c,[0,0]);}}
for(let [u,v] of oEdges)for(let c=0;c<7;c++)arc(u,v,c,c,[0,0]);assert(ix===nArc);
const dot=(a,b)=>{let s=0;for(let i=0;i<a.length;i++)s+=a[i]*b[i];return s;};
function mvL(x,y){y.fill(0);for(let i=0;i<ix;i++){let a=eu[i],b=ev[i],z=x[a]-x[b];y[a]+=z;y[b]-=z;}}
function zeroMean(x){let s=0;for(let i=0;i<x.length;i++)s+=x[i];s/=x.length;for(let i=0;i<x.length;i++)x[i]-=s;}
function solve(axis){
 let src=new Float64Array(nData),rhs=new Float64Array(nData),ph=new Float64Array(nData),res=new Float64Array(nData),z=new Float64Array(nData),p=new Float64Array(nData),Ap=new Float64Array(nData),raw=0;
 for(let i=0;i<ix;i++){let d=axis===0?dx[i]-dy[i]/2:Math.sqrt(3)*dy[i]/2;src[eu[i]]+=d;src[ev[i]]-=d;raw+=d*d;}
 for(let i=0;i<nData;i++){rhs[i]=-src[i];res[i]=rhs[i];z[i]=res[i]/deg[i];}
 zeroMean(z);p.set(z);let rz=dot(res,z),iter=0,rr=Math.sqrt(dot(res,res)),start=rr;
 for(;iter<2000&&rr>1e-7;iter++){
  mvL(p,Ap);let al=rz/dot(p,Ap);for(let i=0;i<nData;i++){ph[i]+=al*p[i];res[i]-=al*Ap[i];z[i]=res[i]/deg[i];}zeroMean(z);let rz2=dot(res,z),b=rz2/rz;for(let i=0;i<nData;i++)p[i]=z[i]+b*p[i];rz=rz2;rr=Math.sqrt(dot(res,res));
 }
 // direct variational value and rigorous (real arithmetic) residual correction using graph gap
 let varE=0;for(let i=0;i<ix;i++){let d=(axis===0?dx[i]-dy[i]/2:Math.sqrt(3)*dy[i]/2)+ph[eu[i]]-ph[ev[i]];varE+=d*d;}
 mvL(ph,Ap);for(let i=0;i<nData;i++)res[i]=rhs[i]-Ap[i];let r2=dot(res,res),D=varE/nData,gap=4/(121*nData);
 return {axis,iter,start,actualResidual:Math.sqrt(r2),upper:D,lower:Math.max(0,D-r2/(gap*nData)),bareUpper:raw/nData};
}
const curvature=[solve(0),solve(1)];
let periods=[];for(let route of [[-1,-1,2],[-3,-3,-1]]){let v=0,x=0,y=0;for(let a of route){let v2=mod(v+a,7),e=idx(v,v2),w=dir[mod(a,7)];assert(shortLoops[e].e===e);x+=w[0];y+=w[1];v=v2;}assert(v===0);periods.push([x,y]);}assert(Math.abs(periods[0][0]*periods[1][1]-periods[0][1]*periods[1][0])===7);let graphCycleRank=nArc-nData+1;
console.log(JSON.stringify({curvature,periods,graphCycleRank,nData,nArc,N,masks:masks.size,pEdges:pEdges.length,orientationEdges:oEdges.length,orientationComponents:orientationSizes.size,orientationComponentSizeHistogram:sizeHist,singleExchangeClosedPaths:closedSingle.length,singleLabels:[...singleLabels],shortLoops,identityRadius,loopRadius,spanningRadius:Math.max(...dist),uniqueHolonomies:gens.size,holonomyGroupOrder:grp.size,transpositions:trans,picked},null,2));
