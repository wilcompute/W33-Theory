function unlockGreedy(data){
 const O=data.orbits,L=data.scaledProjectors,n=24,lab=Array(64);O.forEach((o,i)=>o.forEach(j=>lab[j]=i));const sw=O.map(o=>lab[8*(o[0]&7)+(o[0]>>3)]),A=L.concat(L.map(P=>sw.map(i=>sw.map(j=>P[i][j])))),p=1009,mod=x=>(x%p+p)%p,invs=Array.from({length:p},(_,i)=>{if(!i)return 0;for(let j=1;j<p;j++)if(i*j%p===1)return j}),ops=A.map(M=>M.map(r=>r.flatMap((x,i)=>x?[[i,x]]:[])));
 function rank(extra){let B=[],queue=[];function ins(v){for(let [j,b] of B){let c=v[j];if(c)for(let k=0;k<n;k++)v[k]=mod(v[k]-c*b[k])}let i=v.findIndex(Boolean);if(i<0)return;let c=invs[v[i]];v=v.map(x=>mod(x*c));B.push([i,v]);queue.push(v)}
 ins(O.map(o=>+((o[0]&7)===0)));for(let i=0;i<queue.length;i++){let v=queue[i];for(let M of ops)ins(M.map(r=>mod(r.reduce((s,[j,x])=>s+x*v[j],0))));for(let j of extra)if(v[j])ins(Array.from({length:n},(_,i)=>+(i===j)));if(B.length===n)break}return B.length}
 let chosen=[],history=[];while(rank(chosen)<24){let max=-1,best=-1;for(let i=0;i<n;i++)if(!chosen.includes(i)){let r=rank(chosen.concat(i));if(r>max){max=r;best=i}}if(best<0)throw Error("stuck");chosen.push(best);history.push({i:best,orbit:O[best],rank:max})}
 return {prime:p,history,chosen,rank:rank(chosen)};
}
const fs=require('fs'),path=require('path');console.log(JSON.stringify(unlockGreedy(JSON.parse(fs.readFileSync(path.join(__dirname,'../../data/toe_20261206_autonomous_junction_exact.json'),'utf8'))),null,2));
