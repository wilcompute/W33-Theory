'use strict';
function partial(){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},one=[1,2,3,0,0,0],g=[[-2,-1,3,1,1,0],[1,3,2,0,0,0],[2,1,3,0,0,0],[1,2,-3,0,0,0]],mul=(a,b)=>R(3).map(i=>Math.sign(a[i])*b[Math.abs(a[i])-1]).concat(R(3).map(i=>a[i+3]+Math.sign(a[i])*b[Math.abs(a[i])-1+3])),ev=w=>[...w].reduce((a,b)=>mul(a,g[+b]),one),a=ev("013".repeat(3)),b=ev("213".repeat(3));ck(a.join()==="-1,-2,-3,2,0,0"&&b.join()==="-1,-2,-3,0,0,0","inversions");
let k=x=>x.join(),mod=x=>((x%4)+4)%4,red=x=>x.slice(0,3).concat(x.slice(3).map(mod)),G=[one],ix=new Map([[k(one),0]]);for(let x of G)for(let y of g){let z=red(mul(x,y));if(!ix.has(k(z))){ix.set(k(z),G.length);G.push(z)}}ck(G.length===1536,"ambient");
let m=(i,j)=>ix.get(k(red(mul(G[i],G[j])))),inv=G.map(x=>{let i=ix.get(k(x));return G.findIndex((_,j)=>m(i,j)===0)}),rels=[a,b].map(x=>ix.get(k(red(x))));
function normal(ss){let seeds=[...new Set(ss.flatMap(s=>R(G.length).map(i=>m(m(i,s),inv[i]))))],N=[0],seen=new Set(N);for(let x of N)for(let y of seeds){let z=m(x,y);if(!seen.has(z)){seen.add(z);N.push(z)}}return N}
const sizes=[normal([rels[0]]),normal([rels[1]]),normal(rels)].map(n=>({normal:n.length,quotient:G.length/n.length,translation:n.filter(i=>G[i].slice(0,3).join()==="1,2,3").map(i=>G[i].slice(3)),inversions:n.filter(i=>G[i].slice(0,3).join()==="-1,-2,-3").map(i=>G[i].slice(3))}));
return {a,b,ab:mul(a,b),sizes}
}
console.log(JSON.stringify(partial(),null,2));
