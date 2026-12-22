console.log(JSON.stringify((()=>{
const perm=a=>a.length===0?[[]]:a.flatMap((v,i)=>perm(a.filter((_,j)=>i!==j)).map(w=>[v,...w]));
const G=perm([0,1,2,3]).filter(a=>a.flatMap((x,i)=>a.slice(i+1).map(y=>+(x>y))).reduce((x,y)=>x+y,0)%2===0);
const M=G.map(a=>G.map(b=>G.findIndex(c=>b.every((x,i)=>c[i]===a[x])))),inv=M.map(x=>x.indexOf(0)),con=(a,b)=>M[M[a][b]][inv[a]];
const all=G.map((_,i)=>i);
let transport=0,peel=0;
for(const hr of all)for(const hx of all)for(const hy of all)for(const q of all)for(const U of all){
 const qp=M[M[hr][q]][inv[hx]], Up=M[M[hx][U]][inv[hy]];
 if(M[qp][Up]!==M[M[hr][M[q][U]]][inv[hy]])throw Error('open transport');
 if(con(inv[Up],con(hx,q))!==con(hy,con(inv[U],q)))throw Error('conjugation transport');
 transport+=2;
}
for(const tx of all)for(const ty of all)for(const k of all)for(const h of all){
 const U=M[M[inv[tx]][k]][ty],K=con(inv[tx],h),newU=M[inv[K]][U];
 const troot=M[M[tx][newU]][inv[ty]];
 if(troot!==M[inv[h]][k]||M[K][newU]!==U)throw Error('peel');
 if(k===h&&newU!==M[inv[tx]][ty])throw Error('pure gauge');
 peel++;
}
let T=[[]];for(let l=0;l<5;l++)T=T.flatMap(w=>all.filter(g=>w.every(x=>M[x][g]===M[g][x])).map(g=>w.concat(g)));
const oq=w=>[...new Set(all.map(g=>w.map(u=>con(g,u)).join(',')))].sort(),canon=w=>oq(w)[0];
const R=[...new Set(T.map(canon))].map(w=>w.split(',').map(Number));
let fibers=new Map(),pairs=0,source=new Set(),dest=new Set(),hist={};
for(const w of R){let k=canon(w.slice(0,4));if(!fibers.has(k))fibers.set(k,[]);fibers.get(k).push(w);}
for(const [k,V] of fibers){
 const t=k.split(',').map(Number).concat(0);let j=0;
 for(const w of V.filter(x=>x[4]!==0)){
  j++;if(j>3)throw Error('stash');
  const a=oq(w).map(x=>x+';0'),b=oq(t).map(x=>x+';'+j);
  for(const x of a){if(source.has(x)||dest.has(x))throw Error('overlap');source.add(x);}
  for(const x of b){if(source.has(x)||dest.has(x))throw Error('overlap');dest.add(x);}
  pairs++;let x=a.length+':'+b.length;hist[x]=(hist[x]??0)+1;
 }
}
return {transport,peel,pairs,fibers:fibers.size,hist};

})(),null,2));
