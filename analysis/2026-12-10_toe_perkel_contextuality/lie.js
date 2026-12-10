'use strict';
function fusion(){
const R=n=>Array.from({length:n},(_,i)=>i),p=101,mod=x=>(x%p+p)%p,ck=(x,m)=>{if(!x)throw Error(m)},inv=x=>{for(let i=1;i<p;i++)if(mod(i*x)===1)return i;throw Error("inv")},G0=new Map(),m5=x=>(x%5+5)%5;
for(let a of R(5))for(let b of R(5))for(let c of R(5))for(let d of R(5))if(m5(a*d-b*c)===1){let z=R(6).map(x=>{let u=x===5?a:m5(a*x+b),v=x===5?c:m5(c*x+d);return v===0?5:m5(u*R(5).find(i=>m5(i*v)===1))});G0.set(z.join(),z)}
let G=[...G0.values()],id=R(6),mul=(a,b)=>b.map(i=>a[i]),invg=a=>id.map(i=>a.indexOf(i)),ord=a=>{let x=id,n=0;do{x=mul(x,a);n++}while(x.join()!==id.join());return n},g=G.find(a=>ord(a)===5),C=[...new Map(G.map(h=>{let c=mul(mul(h,g),invg(h));return [c.join(),c]})).values()];ck(C.length===12,"class");
const T=R(1296).map(i=>R(4).map(j=>Math.floor(i/6**j)%6)),ix=a=>a.reduce((s,x,i)=>s+x*6**i,0),labels=Array(1296).fill(-1),orbits=[];
for(let i=0;i<1296;i++)if(labels[i]<0){let o=[...new Set(G.map(g=>ix(T[i].map(x=>g[x]))))];o.forEach(i=>labels[i]=orbits.length);orbits.push(o)}
let reps=orbits.map(o=>o[0]),cols=orbits.map((o,j)=>{let v=labels.map(x=>+(x===j));for(let t=0;t<4;t++){let w=6**t;v=v.map((x,i)=>mod(6*x-R(6).reduce((s,h)=>s+v[i+(h-T[i][t])*w],0)))}return reps.map(i=>v[i])});
function echelon(){let basis=[];return {basis,add(v){v=v.slice();for(let b of basis){let c=v[b.i];if(c)v=v.map((x,j)=>mod(x-c*b.v[j]))}let i=v.findIndex(x=>x);if(i<0)return false;let f=inv(v[i]);basis.push({i,v:v.map(x=>mod(x*f))});return true},coord(v){let c=[];v=v.slice();for(let b of basis){let a=v[b.i];c.push(a);v=v.map((x,j)=>mod(x-a*b.v[j]))}ck(v.every(x=>!x),"outside");return c}}}
let E=echelon();cols.forEach(v=>E.add(v));ck(E.basis.length===11,"dim");
let P=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
let map=reps.map(r=>C.map(g=>{let t=T[r].slice();t[i]=g[t[i]];t[j]=g[t[j]];return labels[ix(t)]}));
let M=E.basis.map(b=>E.coord(map.map(o=>mod(o.reduce((s,h)=>s+b.v[h],0)))));P.push({pair:[i,j],M});
}
let n=11, eye=R(n).map(i=>R(n).map(j=>+(i===j))).flat(),mm=(a,b)=>R(n*n).map(h=>{let i=Math.floor(h/n),j=h%n;return mod(R(n).reduce((s,k)=>s+a[i*n+k]*b[k*n+j],0))});
function alg(list){let B=echelon(),Q=[eye];B.add(eye);for(let a of Q)for(let b of list){let c=mm(a,b.M.flat());if(B.add(c))Q.push(c)}return Q.length}
let Q=[];for(let [i,j] of [[0,1],[1,2]])for(let b of E.basis){let M=E.basis.map(v=>E.coord(reps.map(r=>{let t=T[r],sum=0;for(let a=0;a<6;a++)for(let c=0;c<6;c++){let u=t.slice();u[i]=a;u[j]=c;sum+=b.v[labels[ix([t[i],t[j],a,c])]]*v.v[labels[ix(u)]]}return mod(sum)})));Q.push({pair:[i,j],M})}
let allIntertwinerRank=alg(Q),firstPairIntertwinerRank=alg(Q.filter(x=>x.pair[0]===0));
function lie(gens){let E=echelon(),A=[],depth=[];for(let g of gens)if(E.add(g)){A.push(g);depth.push(0)}let initial=A.slice();for(let j=0;j<A.length;j++)for(let b of initial){let x=mm(A[j],b),y=mm(b,A[j]),c=x.map((v,i)=>mod(v-y[i]));if(E.add(c)){A.push(c);depth.push(depth[j]+1)}}return {rank:A.length,depth:Math.max(...depth),independentGenerators:initial.length}}
let lieFull=lie(Q.map(x=>x.M.flat())),lieChannels=lie(P.map(x=>x.M.flat())),lieFirst=lie(Q.filter(x=>x.pair[0]===0).map(x=>x.M.flat()));
let result={lieFull,lieChannels,lieFirst,allIntertwinerRank,firstPairIntertwinerRank,field:p,group:G.length,orbits:orbits.length,dim:n,classSize:C.length,algebraAllPairs:alg(P),algebraAdjacent:alg(P.filter(x=>x.pair[1]-x.pair[0]===1)),algebraTwoOverlapping:alg(P.filter(x=>x.pair.join()==="0,1"||x.pair.join()==="1,2")),pairRanks:P.map(x=>({pair:x.pair,rank:alg([x])})),matrices:P};return result
}
console.log(JSON.stringify(fusion(),null,2));
