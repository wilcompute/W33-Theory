function rankAudit(){
 const m=x=>(x%3+3)%3,c=x=>Array.from({length:4},(_,i)=>Math.floor(x/3**i)%3),e=v=>v.reduce((s,x,i)=>s+m(x)*3**i,0),ca=x=>{let v=c(x),a=v.find(Boolean);return e(v.map(x=>x*a))},dot=(a,b)=>m(c(a).reduce((s,x,i)=>s+x*c(b)[i],0)),sum=(a,b,k)=>e(c(a).map((x,i)=>x+k*c(b)[i])),ok=(x,s)=>{if(!x)throw Error(s)};
 let P=[...new Set(Array.from({length:80},(_,i)=>ca(i+1)))],L=new Map();for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){let a=P[i],b=P[j],p=[a,b,ca(sum(a,b,1)),ca(sum(a,b,2))].sort((x,y)=>x-y);L.set(p.join(","),p)}L=[...L.values()];let bit=i=>1n<<BigInt(i),all=L.map((_,i)=>i),mask=a=>a.reduce((s,i)=>s|bit(i),0n),A=P.map(p=>mask(all.filter(i=>L[i].includes(p)))),G=P.map(p=>mask(all.filter(i=>L[i].every(x=>dot(x,p)===0)))),E=all.filter(i=>L[i].every(x=>x%9!==0)),C=all.filter(i=>!E.includes(i)),R=mask(E),F=mask(all);
 function rank(rows){let B=new Map();for(let a of rows)while(a){let i=a.toString(2).length;if(B.has(i))a^=B.get(i);else{B.set(i,a);break}}return B.size}
 const r=rank(A),entropy=t=>rank(A.map(x=>x&t))+rank(A.map(x=>x&(F^t)))-r;
 ok(entropy(R)===33,"base");let remove=E.map(i=>entropy(R^bit(i))),add=C.map(i=>entropy(R^bit(i))),swap=C.map(i=>entropy(R^bit(E[0])^bit(i)));ok(remove.every(x=>x===33)&&add.every(x=>x===34)&&swap.every(x=>x===34),"deformations");
 // Independent check generator census: all 40 point rows, rank 39, chart restriction rank 33.
 let sectors=[A,G].map(rows=>({rows:rows.length,rank:rank(rows),restrictionRank:rank(rows.map(x=>x&R)),exteriorOnlyRank:rank(rows)-rank(rows.map(x=>x&R)),crossingOriginal:rows.filter(x=>(x&R)&&(x&(F^R))).length}));ok(sectors.every(x=>x.rank===39&&x.restrictionRank===33&&x.exteriorOnlyRank===6&&x.crossingOriginal===36),"basis area");
 // Exact translations M -> M+B, lower two coordinates shift by a 2x2 matrix applied to upper.
 let ix=new Map(L.map((l,i)=>[l.join(","),i])),image=new Set(),checks=0;for(let b=0;b<81;b++){let B=c(b),p=L.map(l=>ix.get(l.map(x=>{let [u,v,w,z]=c(x);return ca(e([u,v,w+B[0]*u+B[1]*v,z+B[2]*u+B[3]*v]))}).sort((a,b)=>a-b).join(",")));ok(new Set(p).size===130&&E.every(i=>E.includes(p[i])),"translation");image.add(p[E[0]]);checks+=130}
 ok(image.size===81,"transitive");
 return {pureZ:{base:33,remove:remove.length,add:add.length,swapRepresentative:swap.length},sectors,independentCrossingGeneratorsMin:66,max:78,transitiveChartOrbit:image.size,translationChecks:checks};
}
console.log(JSON.stringify(rankAudit(),null,2));
