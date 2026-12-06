function quadric(){
 const m=x=>(x%3+3)%3,c=x=>Array.from({length:4},(_,i)=>Math.floor(x/3**i)%3),e=v=>v.reduce((s,x,i)=>s+m(x)*3**i,0),ca=x=>{let v=c(x),a=v.find(Boolean);return e(v.map(x=>x*a))},dot=(a,b)=>m(c(a).reduce((s,x,i)=>s+x*c(b)[i],0)),sum=(a,b,k)=>e(c(a).map((x,i)=>x+k*c(b)[i])),ok=(x,s)=>{if(!x)throw Error(s)};
 let P=[...new Set(Array.from({length:80},(_,i)=>ca(i+1)))],L=new Map();for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){let a=P[i],b=P[j],p=[a,b,ca(sum(a,b,1)),ca(sum(a,b,2))].sort((x,y)=>x-y);L.set(p.join(","),p)}L=[...L.values()];let ix=new Map(L.map((l,i)=>[l.join(),i])),bit=i=>1n<<BigInt(i),all=L.map((_,i)=>i),mask=a=>a.reduce((s,i)=>s|bit(i),0n),A=P.map(p=>mask(all.filter(i=>L[i].includes(p)))),G=P.map(p=>mask(all.filter(i=>L[i].every(x=>dot(x,p)===0)))),par=x=>{let n=0;while(x){x&=x-1n;n^=1}return n};
 function basis(rows){let B=new Map();for(let a of rows)while(a){let i=a.toString(2).length;if(B.has(i))a^=B.get(i);else{B.set(i,a);break}}return [...B.values()]}
 const p1=[[1,0],[0,1],[1,1],[1,2]],tensor=(a,b)=>ca(e(a.flatMap(x=>b.map(y=>x*y)))),seed=p1.flatMap(a=>[ix.get(p1.map(b=>tensor(a,b)).sort((x,y)=>x-y).join()),ix.get(p1.map(b=>tensor(b,a)).sort((x,y)=>x-y).join())]).sort((a,b)=>a-b);
 const gens=[];for(let i=0;i<3;i++)gens.push(v=>{let w=v.slice();[w[i],w[i+1]]=[w[i+1],w[i]];return w});gens.push(v=>[2*v[0],...v.slice(1)],v=>[v[0]+v[1],...v.slice(1)]);
 const perms=gens.map(f=>L.map(l=>ix.get(l.map(x=>ca(e(f(c(x))))).sort((a,b)=>a-b).join())));ok(perms.every(p=>new Set(p).size===130),"perms");
 let Q=[seed],seen=new Set([seed.join()]);for(let a of Q)for(let p of perms){let b=a.map(i=>p[i]).sort((a,b)=>a-b),k=b.join();if(!seen.has(k)){seen.add(k);Q.push(b)}}
 let vec=Q.map(mask),B=basis(vec),U=basis(A.concat(G)),rad=basis(A.map(a=>a^A[0])),gram=B.map(a=>B.reduce((s,b,j)=>s|(BigInt(par(a&b))<<BigInt(j)),0n));ok(vec.every(a=>A.concat(G).every(b=>!par(a&b))),"dual even");
 // Original CSS boundary subspaces A,G: every quadric is in both kernels. Check minimum-weight witness not stabilizer by rank.
 const ra=basis(A).length,rg=basis(G).length;let nontrivial=0;for(let a of vec){if(basis(A.concat([a])).length>ra&&basis(G.concat([a])).length>rg)nontrivial++}
 // pair of quadric cycles with odd overlap, and their distribution relative to one seed.
 let overlap={};for(let a of Q){let n=a.filter(i=>seed.includes(i)).length;overlap[n]=(overlap[n]||0)+1}
 let witness=Q.find(a=>a.filter(i=>seed.includes(i)).length%2===1);
 return {points:P.length,lines:L.length,orbit:Q.length,spanRank:B.length,orthogonalSpaceDimension:130-U.length,GramRank:basis(gram).length,radicalRank:B.length-basis(gram).length,pointDifferenceRank:rad.length,nontrivialBothLogical:nontrivial,overlap,seed,witness,quadricSupports:Q};
}
console.log(JSON.stringify(quadric(),null,2));
