"use strict";
function amalgam(){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},trans=ls=>{let p=R(12);for(let [a,b] of ls)[p[a-1],p[b-1]]=[p[b-1],p[a-1]];return p},g=[trans([[5,10],[6,9],[7,12],[8,11]]),trans([[1,6],[2,5],[3,8],[4,7]]),trans([[5,9],[6,10],[7,11],[8,12]]),trans([[5,8],[6,7],[9,12],[10,11]])],id=R(12),mul=(a,b)=>b.map(i=>a[i]),key=a=>a.join();
function grp(gen){let A=[id],seen=new Set([key(id)]);for(let a of A)for(let b of gen){let p=mul(a,b);if(!seen.has(key(p))){seen.add(key(p));A.push(p)}}return A}
const G=grp(g),A=grp(g.slice(0,3)),B=grp([g[0],g[1],g[3]]),C=grp(g.slice(0,2));ck(G.length===96&&A.length===24&&B.length===24&&C.length===6&&A.filter(a=>B.some(b=>key(a)===key(b))).length===6,"amalgam");
function cosets(H){let index=new Map(),out=[];for(let a of G)if(!index.has(key(a))){let cos=H.map(h=>mul(h,a));cos.forEach(b=>index.set(key(b),out.length));out.push(cos)}return {index,out}}
const ca=cosets(A),cb=cosets(B),cc=cosets(C),M=R(ca.out.length).map(()=>R(cb.out.length).map(()=>0));for(let cos of cc.out){let a=ca.index.get(key(cos[0])),b=cb.index.get(key(cos[0]));ck(cos.every(x=>ca.index.get(key(x))===a&&cb.index.get(key(x))===b),"incidence");M[a][b]++}
ck(M.every(r=>r.reduce((s,x)=>s+x,0)===4)&&M.every((_,j)=>M.reduce((s,r)=>s+r[j],0)===4),"degree");
return {groupOrders:[G.length,A.length,B.length,C.length],dualFacetAdjacency:M,vertices:ca.out.length+cb.out.length,edges:cc.out.length,freeKernelRank:cc.out.length-ca.out.length-cb.out.length+1,bassSerreGrowth:"1+4*(3^r-1)/2"}
}
console.log(JSON.stringify(amalgam(),null,2));
