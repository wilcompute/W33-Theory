"use strict";
function run(){
const a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),m=(x,p=3)=>(x%p+p)%p,key=x=>x.join(","),B=(u,v)=>m(u[0]*v[1]-u[1]*v[0]+u[2]*v[3]-u[3]*v[2]),V=a(81,i=>a(4,j=>Math.floor(i/3**j)%3)),P=V.filter(v=>v.find(Boolean)===1),mul=(x,y)=>a(4,i=>m(x[2*(i>>1)]*y[i%2]+x[2*(i>>1)+1]*y[2+i%2])),I=[1,0,0,1],C=new Map([[key(I),0]]),queue=[I],A=(x,s)=>{if(!x)throw Error(s)};
for(let n=0;n<queue.length;n++)for(let [g,c] of [[[0,2,1,0],0],[[2,1,1,1],0],[[2,2,1,0],1]]){let z=mul(queue[n],g),v=m(C.get(key(queue[n]))+c);if(C.has(key(z)))A(C.get(key(z))===v,"character");else{C.set(key(z),v);queue.push(z)}}A(C.size===24,"group");
const frames=P.map(p=>{let r=V.find(v=>!B(p,v)&&v.some(Boolean)&&!([1,2].some(c=>v.every((x,i)=>x===m(c*p[i]))))),s=V.find(v=>!B(p,v)&&B(r,v)===1);return [r,s]});
const G=P.map((p,i)=>P.map((q,j)=>{if(i===j)return null;let pq=B(q,p);if(!pq)return -1;let cols=frames[j].map(v=>{let w=v.map((x,k)=>m(x-B(v,p)*pq*q[k]));return [B(w,frames[i][1]),B(frames[i][0],w)]});return m(3+2*C.get(key([cols[0][0],cols[1][0],cols[0][1],cols[1][1]])),6)}));
const cm=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]],ca=(x,y)=>[x[0]+y[0],x[1]+y[1]],roots=a(3,i=>[Math.cos(2*Math.PI*i/3),Math.sin(2*Math.PI*i/3)]),W=a(4,i=>a(4,j=>[+(i===j),0]));for(let s of [[0,1,-1,1],[1,0,-1,-1],[1,-1,0,1],[1,1,1,0]])for(let i=0;i<3;i++)for(let j=0;j<3;j++){let n=0;W.push(s.map(v=>v?roots[[0,i,j][n++]].map(x=>x*v/Math.sqrt(3)):[0,0]))}
const H=W.map((v,i)=>W.map((w,j)=>{if(i===j)return null;let z=v.reduce((s,x,k)=>ca(s,cm([x[0],-x[1]],w[k])),[0,0]),q=cm(z,z);if(Math.hypot(...q)<1e-9)return -1;let e=m(Math.round(Math.atan2(q[1],q[0])*3/Math.PI),6);A(Math.hypot(q[0]-Math.cos(e*Math.PI/3)/3,q[1]-Math.sin(e*Math.PI/3)/3)<1e-8,"gain");return e}));
const N=G.map(r=>r.map(v=>v===-1)),NW=H.map(r=>r.map(v=>v===-1)),lines=F=>{let ns=a(40,i=>i).filter(i=>F[0][i]),L=[];while(ns.length){let x=ns[0],r=ns.filter(i=>i===x||F[x][i]);L.push(r);ns=ns.filter(i=>!r.includes(i))}return L},L=lines(N),R=lines(NW),nei=L.flat(),neiW=R.flat(),rest=a(40,i=>i).filter(i=>i!==0&&!N[0][i]),restW=a(40,i=>i).filter(i=>i!==0&&!NW[0][i]),sig=(F,i,ns)=>ns.filter(j=>F[i][j]).sort((a,b)=>a-b).join(","),mapW=new Map();for(let i of restW){let k=sig(NW,i,neiW);if(!mapW.has(k))mapW.set(k,[]);mapW.get(k).push(i)}A(mapW.size===9&&[...mapW.values()].every(v=>v.length===3),"buckets");
const perms=x=>x.length===0?[[]]:x.flatMap((v,i)=>perms(x.filter((_,j)=>j!==i)).map(r=>[v,...r]));
let trials=0,phaseCompatible=0,searchNodes=0,witness=null;
function check(f,conj){let ns=[0,...nei];let gauge=a(40,()=>null),Q=[nei[0]];gauge[nei[0]]=0;for(let k=0;k<Q.length;k++){let i=Q[k];for(let j of nei){if(i===j||G[i][j]<0)continue;let d=m(G[i][j]-conj*H[f[i]][f[j]],6),v=m(gauge[i]+d,6);if(gauge[j]===null){gauge[j]=v;Q.push(j)}else if(gauge[j]!==v)return}}if(Q.length!==12)return;phaseCompatible++;
 let candidates=new Map(rest.map(i=>[i,mapW.get(nei.filter(j=>N[i][j]).map(j=>f[j]).sort((a,b)=>a-b).join(","))]));if([...candidates.values()].some(v=>!v))return;
 // choose relative gauge of base vs neighbor component (six possible roots).
 for(let g0=0;g0<6;g0++){gauge[0]=g0;let assigned=[...ns],used=new Set(assigned.map(i=>f[i]));
 function opts(i){return candidates.get(i).filter(j=>{if(used.has(j))return false;let gi=m(g0+G[0][i]-conj*H[0][j],6);for(let k of assigned){if(N[i][k]!==NW[j][f[k]])return false;if(G[k][i]>=0&&m(conj*H[f[k]][j]-gauge[k]+gi,6)!==G[k][i])return false}return true})}
 function rec(){searchNodes++;if(assigned.length===40){witness={point_map:f.slice(),phase_exponents:gauge.slice(),conjugate:conj===-1};return true}let i=-1,os=null;for(let k of rest)if(!assigned.includes(k)){let o=opts(k);if(!o.length)return false;if(os===null||o.length<os.length){i=k;os=o}}for(let j of os){f[i]=j;gauge[i]=m(g0+G[0][i]-conj*H[0][j],6);assigned.push(i);used.add(j);if(rec())return true;assigned.pop();used.delete(j);f[i]=-1;gauge[i]=null}return false}
 if(rec())return;
 }
}
for(let p of perms([0,1,2,3])){function rec(k,f){if(witness)return;if(k===4){trials++;check(f,1);if(!witness)check(f,-1);return}for(let r of perms(R[p[k]])){let z=f.slice();for(let j=0;j<3;j++)z[L[k][j]]=r[j];rec(k+1,z)}}let f=a(40,()=>-1);f[0]=0;rec(0,f);if(witness)break}
if(witness){let {point_map:f,phase_exponents:g,conjugate}=witness;A(new Set(f).size===40,"bijection");for(let i=0;i<40;i++)for(let j=0;j<40;j++)if(i!==j){A(N[i][j]===NW[f[i]][f[j]],"adjacency");if(G[i][j]>=0)A(m((conjugate?-1:1)*H[f[i]][f[j]]-g[i]+g[j],6)===G[i][j],"full gain")}}
return {trials,phaseCompatible,searchNodes,witness,buckets:9,bucket_size:3}
}
console.log(JSON.stringify(run(),null,2));
