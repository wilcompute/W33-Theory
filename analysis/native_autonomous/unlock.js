function unlock(data){
 const O=data.orbits,L=data.scaledProjectors,n=24,lab=Array(64);O.forEach((o,i)=>o.forEach(j=>lab[j]=i));const sw=O.map(o=>lab[8*(o[0]&7)+(o[0]>>3)]),A=L.concat(L.map(P=>sw.map(i=>sw.map(j=>P[i][j])))),p=1009,mod=x=>(x%p+p)%p,inv=x=>{for(let i=1;i<p;i++)if(x*i%p===1)return i;throw Error("inverse")},invs=Array.from({length:p},(_,i)=>i?inv(i):0);
 const ops=A.map(M=>M.map(r=>r.flatMap((x,i)=>x?[[i,x]]:[])));
 function rank(extra){let B=[],queue=[];function ins(v){for(let [j,b] of B){let c=v[j];if(c)for(let k=0;k<n;k++)v[k]=mod(v[k]-c*b[k])}let i=v.findIndex(Boolean);if(i<0)return;let c=invs[v[i]];v=v.map(x=>mod(x*c));B.push([i,v]);queue.push(v)}
 ins(O.map(o=>+((o[0]&7)===0)));for(let i=0;i<queue.length;i++){let v=queue[i];for(let M of ops)ins(M.map(r=>mod(r.reduce((s,[j,x])=>s+x*v[j],0))));for(let j of extra)if(v[j])ins(Array.from({length:n},(_,i)=>+(i===j)));if(B.length===n)break}return B.length}
 let pairs=[],max=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let r=rank([i,j]);max=Math.max(max,r);if(r===24)pairs.push([i,j])}
 let triples=[];if(!pairs.length){outer:for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++)if(rank([i,j,k])===24){triples.push([i,j,k]);break outer}}
 return {prime:p,originalRank:rank([]),maxPairRank:max,fullPairs:pairs,firstFullTriple:triples[0]||null,chosen:(pairs[0]||triples[0]||[]).map(i=>({i,orbit:O[i]})),interpretation:"Full rank modulo 1009 proves full rational rank. No minimality claim for pairs if modular rank lower than 24."}
}
const fs=require('fs'),path=require('path');console.log(JSON.stringify(unlock(JSON.parse(fs.readFileSync(path.join(__dirname,'../../data/toe_20261206_autonomous_junction_exact.json'),'utf8'))),null,2));
