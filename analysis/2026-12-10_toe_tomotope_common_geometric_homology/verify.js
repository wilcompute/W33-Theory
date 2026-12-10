"use strict";
function verify(){
const I=n=>Array.from({length:n},(_,i)=>i),pc=x=>{let n=0;while(x){x&=x-1;n++}return n},ck=(x,m)=>{if(!x)throw Error(m)},one=[1,2,3,0,0,0],rho=[[-2,-1,3,1,1,0],[1,3,2,0,0,0],[2,1,3,0,0,0],[1,2,-3,0,0,0]],key=a=>a.join(","),mod=(x,n)=>(x%n+n)%n;
function comp(a,b,L){return I(3).map(i=>Math.sign(a[i])*b[Math.abs(a[i])-1]).concat(I(3).map(i=>{let x=a[i+3]+Math.sign(a[i])*b[Math.abs(a[i])-1+3];return L?mod(x,L):x}))}
function group(mask,L){let G=[one],ix=new Map([[key(one),0]]);for(let a of G)for(let j=0;j<4;j++)if(mask>>j&1){let p=comp(a,rho[j],L),k=key(p);if(!ix.has(k)){ix.set(k,G.length);G.push(p)}}return {G,ix}}
let tor=group(15,2),neg=[-1,-2,-3,0,0,0],G=[],lab=Array(192).fill(-1);for(let i=0;i<192;i++)if(lab[i]<0){let j=G.length;G.push(tor.G[i]);lab[i]=lab[tor.ix.get(key(comp(neg,tor.G[i],2)))]=j}
let r=rho.map(p=>G.map(g=>lab[tor.ix.get(key(comp(g,p,2)))])),N=96;
function part(mask){let a=Array(N).fill(-1),B=[];for(let i=0;i<N;i++)if(a[i]<0){let b=[i];a[i]=B.length;for(let x of b)for(let j=0;j<4;j++)if(mask>>j&1&&a[r[j][x]]<0){a[r[j][x]]=B.length;b.push(r[j][x])}return {a,B}} // corrected below
}
function partition(mask){let a=Array(N).fill(-1),B=[];for(let i=0;i<N;i++)if(a[i]<0){let b=[i];a[i]=B.length;for(let x of b)for(let j=0;j<4;j++)if(mask>>j&1&&a[r[j][x]]<0){a[r[j][x]]=B.length;b.push(r[j][x])}B.push(b)}return {a,B}}
let P=I(16).map(partition),near=(i,j)=>i!==j&&(i===1||j===1),point=(g,x)=>I(3).map(i=>Math.sign(g[i])*x[Math.abs(g[i])-1]+24*g[i+3]),sub=(x,y)=>x.map((v,i)=>v-y[i]),cross=(x,y)=>[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]],dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0),det=v=>dot(v[0],cross(v[1],v[2]));
function rank(A){let p=new Map();for(let x of A)while(x){let k=x.toString(2).length-1;if(p.has(k))x^=p.get(k);else{p.set(k,x);break}}return p.size}
let out=[];
for(let [m,x] of [[1,[0,0,0]],[2,[12,12,0]],[3,[8,8,0]],[13,[12,4,4]],[15,[12,8,4]]]){
let valid=s=>{if(!s)return true;let todo=s;while(todo){let c=todo&-todo;for(let i=0;i<4;i++)if(c>>i&1)for(let j=0;j<4;j++)if(s>>j&1&&near(i,j))c|=1<<j;if(!(c&m))return false;todo&=~c}return true};
let S=I(15).filter(valid),stab={},cent={};for(let s of S){let extra=0;for(let j=0;j<4;j++)if(!(m>>j&1)&&!(s>>j&1)&&I(4).every(i=>!(s>>i&1)||!near(i,j)))extra|=1<<j;stab[s]=s|extra;let a=group(s,0).G.map(g=>point(g,x));cent[s]=I(3).map(i=>a.reduce((z,p)=>z+p[i],0)/a.length)}
let chains=[];for(let a of S.filter(s=>pc(s)===1))for(let b of S.filter(s=>pc(s)===2&&(s&a)===a))for(let c of S.filter(s=>pc(s)===3&&(s&b)===b))chains.push([0,a,b,c]);let flags=[];for(let g=0;g<N;g++)for(let ch of chains)flags.push({faces:ch.map(s=>s+":"+P[stab[s]].a[g]),xyz:ch.map(s=>point(G[g],cent[s]))});ck(new Set(flags.map(f=>f.faces.join())).size===flags.length,"unique flags");let volume=flags.reduce((s,f)=>s+Math.abs(det(f.xyz.slice(1).map(v=>sub(v,f.xyz[0])))),0)/(6*24**3);ck(Math.abs(volume-4)<1e-9,"volume");
let tris=[],tm=new Map(),edges=[],em=new Map();for(let f of flags){for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){let a=[f.faces[i],f.faces[j]],k=a.join();if(!em.has(k)){em.set(k,edges.length);edges.push(a)}}for(let j=0;j<4;j++){let a=f.faces.filter((_,i)=>i!==j),k=a.join(),v=f.xyz.filter((_,i)=>i!==j);if(!tm.has(k)){tm.set(k,tris.length);tris.push({a,v})}}}
let pl=I(6).map(i=>{let ax=i>>1,level=i&1;return tris.map(({v},j)=>{let z=v[0][ax];if(Math.abs(mod(z,48)-24*level)>1e-8||!v.every(p=>Math.abs(p[ax]-z)<1e-8))return 0;let c=cross(sub(v[1],v[0]),sub(v[2],v[0]))[ax];ck(Math.abs(c)>1e-8,"nonzero plane triangle");return Math.sign(c)})});
for(let a of pl){let b=Array(edges.length).fill(0);a.forEach((v,i)=>{if(v)for(let j=0;j<3;j++)b[em.get(tris[i].a.filter((_,k)=>k!==j).join())]+=v*(-1)**j});ck(b.every(x=>!x),"plane integral cycle")}
let d3=flags.map(f=>I(4).map(j=>tm.get(f.faces.filter((_,i)=>i!==j).join()))),base=d3.map(a=>a.reduce((s,i)=>s^(1n<<BigInt(i)),0n)),rk=rank(base),pv=pl.map(a=>a.reduce((s,v,i)=>v?s^(1n<<BigInt(i)):s,0n));let pair=I(3).map(i=>pv[2*i]^pv[2*i+1]);let rankPlanes=rank([...base,...pv])-rk,rankDifferences=rank([...base,...pair])-rk;
let slabs=[];for(let ax=0;ax<3;ax++){let b=Array(tris.length).fill(0);flags.forEach((f,i)=>{let t=mod(f.xyz.reduce((s,v)=>s+v[ax],0)/4,48);ck(Math.abs(t)>1e-8&&Math.abs(t-24)>1e-8,"inside slab");let sign=Math.sign(det(f.xyz.slice(1).map(v=>sub(v,f.xyz[0]))))*(t<24?1:-1);d3[i].forEach((j,k)=>b[j]+=sign*(-1)**k)});let plus=pl[2*ax+1],minus=pl[2*ax];let ok=b.every((v,i)=>v===2*(plus[i]-minus[i]));let other=b.every((v,i)=>v===-2*(plus[i]-minus[i]));ck(ok||other,"slab boundary");slabs.push(ok?1:-1)}
out.push({active:m,seed:x,flagCount:flags.length,volumeQuotient:volume,planeTriangleWeights:pl.map(a=>a.filter(Boolean).length),rankPlanes,rankDifferences,eachDifferenceNonzero:pair.map(a=>rank([...base,a])===rk+1),slabBoundarySigns:slabs,commonBasis:[0,2,4,"plane0+plane1"],basisRank:rank([...base,pv[0],pv[2],pv[4],pair[0]])-rk})}
return out;
}
console.log(JSON.stringify(verify(),null,2));
