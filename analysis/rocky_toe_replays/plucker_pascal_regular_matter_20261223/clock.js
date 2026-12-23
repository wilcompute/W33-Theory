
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



let oe=oEdges.map(([u,v],i)=>[u,v,i]),oAdj=Array.from({length:N},()=>[]);
for(let [u,v,e] of oe){oAdj[u].push([v,e]);oAdj[v].push([u,e]);}
let r0=keys.findIndex((_,i)=>size[find(i)]>1),q=[r0],parent=new Int32Array(N).fill(-2),tree=new Set();parent[r0]=-1;
for(let i=0;i<q.length;i++)for(let [v,e] of oAdj[q[i]])if(parent[v]===-2){parent[v]=q[i];tree.add(e);q.push(v);}
assert(q.length===19488&&tree.size===19487);let cot=oe.map(([u,v,e])=>e).filter(e=>!tree.has(e)),ci=new Map(cot.map((e,i)=>[e,i]));
let basis=new Map(),rankHist={},cycleHist={},maxLen=8;
function insert(row){let z=0n;for(let e of row)if(ci.has(e))z^=1n<<BigInt(ci.get(e));while(z){let p=z.toString(2).length-1;if(basis.has(p))z^=basis.get(p);else{basis.set(p,z);return true;}}return false;}
let seen=new Int8Array(N),pathEdges=[];
for(let len of [4,6,8,10,12]){
 let count=0;
 for(let start of q){seen[start]=1;
 function dfs(u,depth,first){if(depth===len-1){for(let [v,e] of oAdj[u])if(v===start&&u>first){count++;insert([...pathEdges,e]);}return;}
  for(let [v,e] of oAdj[u])if(v>start&&!seen[v]){seen[v]=1;pathEdges.push(e);dfs(v,depth+1,depth===0?v:first);pathEdges.pop();seen[v]=0;}
 }
 dfs(start,0,-1);seen[start]=0;
 }
 cycleHist[len]=count;rankHist[len]=basis.size;
}

let seenB=new Int32Array(N),parentB=new Int32Array(N),edgeB=new Int32Array(N),token=0,candidates=[];
for(let e of cot){let [u,v]=oEdges[e];token++;let todo=[u];seenB[u]=token;let found=false;
 for(let i=0;i<todo.length&&!found;i++){let z=todo[i];for(let [a,b] of oAdj[z])if(b!==e&&seenB[a]!==token){seenB[a]=token;parentB[a]=z;edgeB[a]=b;todo.push(a);if(a===v){found=true;break;}}}
 if(!found)continue;let path=[e],z=v;while(z!==u){path.push(edgeB[z]);z=parentB[z];}candidates.push(path);
}
candidates.sort((a,b)=>a.length-b.length);let addShortest={},addFund={};for(let path of candidates)if(insert(path))addShortest[path.length]=(addShortest[path.length]||0)+1;
const rankAfterShortest=basis.size;
let treeEdgesToParent=new Int32Array(N).fill(-1);
for(let [u,v,e] of oe)if(tree.has(e)){if(parent[u]===v)treeEdgesToParent[u]=e;else if(parent[v]===u)treeEdgesToParent[v]=e;else throw Error("tree");}
let fs=[];for(let e of cot){let [u,v]=oEdges[e],anc=new Map(),p=[],a=u;while(a>=0){anc.set(a,p.length);if(parent[a]<0)break;p.push(treeEdgesToParent[a]);a=parent[a];}
 let q=[],b=v;while(!anc.has(b)){q.push(treeEdgesToParent[b]);b=parent[b];}fs.push([e,...p.slice(0,anc.get(b)),...q]);}
fs.sort((a,b)=>a.length-b.length);for(let path of fs)if(insert(path))addFund[path.length]=(addFund[path.length]||0)+1;
assert(basis.size===cot.length);
let basisResult={orientationCycleRank:cot.length,rankHist,cycleHist,shortestCandidateCount:candidates.length,rankAfterShortest,addShortest,addFund,maxFundamentalLength:Math.max(...fs.map(x=>x.length))};

const mu=1,Lmax=222,pi=Math.PI,lower=Math.SQRT2*Math.exp(-4)/32;
function stiffness(L,J){let s=0;for(let j=0;j<L;j++){let k=2*pi*j/L,w=Math.sqrt(1+2*J*(1-Math.cos(k)));s+=(J*Math.cos(k)/w-J*J*Math.sin(k)**2/w**3)/(L*L);}return s;}
const ring=[];
for(let L of [3,4,5,7,8,9,12,14,21,55,100,222,1000]){let local=stiffness(L,L*L),uniform=stiffness(L,Lmax**2);if(local<lower-1e-10)throw Error("lower");if(L<=Lmax&&uniform<local-1e-9)throw Error("monotone");ring.push({L,localJ:L*L,localStiffness:local,commonJ:Lmax**2,commonStiffness:uniform});}
const c=1/3-2/pi**2, rotor=[];
for(let L of [5,9,12,21,55,222])for(let q of [3,63]){
 let ratio=4/(pi*Math.sqrt(c)*L*(L-1)*q*q);
 let K=1,U=ratio*ratio,trial=(L-1)*pi*Math.sqrt(U*K*c),classical=8*K/(L*q*q);
 if(trial>classical/2+1e-12)throw Error("bound");
 let omega=2*Math.sqrt(U*K)*Math.sin(pi/L);
 rotor.push({L,q,UoverK:U/K,trialUpper:trial,classicalMinLower:classical,fluxGapLower:classical-trial,harmonicGap:omega});
}
console.log(JSON.stringify({...basisResult,lower,ring,rotor},null,2));


