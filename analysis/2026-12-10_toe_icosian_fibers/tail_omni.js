'use strict';
const D=[["tomo omni",[1,4,6,4],["96 1 1 1 1 1 1 1 1 1 1 1 1 1 1","2 48 0 0 0 1 1 1 0 0 0 1 1 1 0","2 0 48 0 0 1 0 0 1 1 0 1 1 0 1","2 0 0 48 0 0 1 0 1 0 1 1 0 1 1","2 0 0 0 48 0 0 1 0 1 1 0 1 1 1","6 3 3 0 0 16 0 0 0 0 0 1 1 0 0","4 2 0 2 0 0 24 0 0 0 0 1 0 1 0","4 2 0 0 2 0 0 24 0 0 0 0 1 1 0","6 0 3 3 0 0 0 0 16 0 0 1 0 0 1","8 0 4 0 4 0 0 0 0 12 0 0 1 0 1","4 0 0 2 2 0 0 0 0 0 24 0 0 1 1","24 12 12 12 0 4 6 0 4 0 0 4 0 0 0","24 12 12 0 12 4 0 6 0 3 0 0 4 0 0","8 4 0 4 4 0 2 2 0 0 2 0 0 12 0","24 0 12 12 12 0 0 0 4 3 6 0 0 0 4"]]];
function omni(input){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},perms=a=>a.length===0?[[]]:a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(p=>[x,...p])),P=perms([0,1,2,3]),ix=new Map(P.map((p,i)=>[p.join(),i]));
return input.map(({name,r})=>{
let n=r[0].length,N=24*n;let A=R(4).map(j=>R(N).map(x=>{let f=Math.floor(x/24),p=P[x%24];if(j===0)return 24*r[p[0]][f]+x%24;let q=p.slice();[q[j-1],q[j]]=[q[j],q[j-1]];return 24*f+ix.get(q.join())}));
let B=[];for(let mask=0;mask<16;mask++){let a=new Int32Array(N).fill(-1),count=0;for(let f=0;f<N;f++)if(a[f]<0){let Q=[f];a[f]=count;for(let x of Q)for(let j=0;j<4;j++)if((mask>>j&1)&&a[A[j][x]]<0){a[A[j][x]]=count;Q.push(A[j][x])}count++}B.push({a,count})}
ck(B[15].count===1,"conn");for(let i=0;i<4;i++)for(let x=0;x<N;x++){ck(A[i][x]!==x&&A[i][A[i][x]]===x,"involution");for(let j=i+2;j<4;j++)ck(A[i][A[j][x]]===A[j][A[i][x]],"commute")}
let checks=0,witness=null;for(let k=0;k<4;k++)for(let m=0;m<4;m++){let a=(1<<(m+1))-1,b=15^((1<<k)-1),c=a&b,seen=new Map();for(let x=0;x<N;x++){let key=B[a].a[x]+","+B[b].a[x],v=B[c].a[x];if(seen.has(key)&&seen.get(key).v!==v&&!witness)witness={k,m,x,y:seen.get(key).x};else if(!seen.has(key))seen.set(key,{v,x});checks++}}
return {name,flags:N,f:R(4).map(i=>B[15^(1<<i)].count),WPIPchecks:checks,witness}
})}

function tail(D,omni){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},trans=ls=>{let p=R(12);for(let [a,b] of ls)[p[a-1],p[b-1]]=[p[b-1],p[a-1]];return p},g=[trans([[5,10],[6,9],[7,12],[8,11]]),trans([[1,6],[2,5],[3,8],[4,7]]),trans([[5,9],[6,10],[7,11],[8,12]]),trans([[5,8],[6,7],[9,12],[10,11]])],id=R(12),mul=(a,b)=>b.map(i=>a[i]),key=a=>a.join();
function grp(gen){let A=[id],seen=new Set([key(id)]);for(let a of A)for(let b of gen){let p=mul(a,b);if(!seen.has(key(p))){seen.add(key(p));A.push(p)}}return A}
let G=grp(g),ix=new Map(G.map((a,i)=>[key(a),i])),r=g.map(b=>G.map(a=>ix.get(key(mul(a,b)))));ck(G.length===96,"group");
let masks=[0,1,2,4,8,3,5,9,6,10,12,7,11,13,14],orders=masks.map(m=>grp(g.filter((_,i)=>m>>i&1)).length),M=masks.map((m,i)=>masks.map((n,j)=>i===j?G.length/orders[i]:(m&n)===m?1:(m&n)===n?orders[i]/orders[j]:0));
let table=D.find(x=>x[0]==="tomo omni")[2].map(s=>s.split(" ").map(Number));
let mismatch=[];for(let i of R(15))for(let j of R(15))if(M[i][j]!==table[i][j])mismatch.push([i,j,M[i][j],table[i][j]]);
let v=omni([{name:"tail-triangle omnitruncation",r}]);ck(v[0].witness===null,"polytopality");
return {orders,M,expected:table,mismatch,flagCertificate:v}
}
console.log(JSON.stringify(tail(D,omni),null,2));
