function junctionExact(){
 const ok=(x,s)=>{if(!x)throw Error(s)},ps=[];function perm(a,i){if(i===4){ps.push(a.slice());return}for(let j=i;j<4;j++){[a[i],a[j]]=[a[j],a[i]];perm(a,i+1);[a[i],a[j]]=[a[j],a[i]]}}perm([0,1,2,3],0);
 const ix=new Map(ps.map((p,i)=>[p.join(),i])),id=ix.get("0,1,2,3"),pm=ps.map(p=>ps.map(q=>ix.get(p.map((_,i)=>p[q[i]]).join()))),inv=ps.map((_,i)=>pm[i].indexOf(id)),act=(p,x)=>{let y=ps[p].reduce((s,j,i)=>s|((x>>i&1)<<j),0);return Math.min(y,y^15)},gen=["1,0,2,3","0,2,1,3","0,1,3,2"].map(s=>ix.get(s)),z=Array(24).fill(-1),Q=[id];z[id]=0;for(let p of Q)for(let j=0;j<3;j++){let r=pm[p][gen[j]],v=z[p]^act(p,[4,1,1][j]);if(z[r]<0){z[r]=v;Q.push(r)}else ok(z[r]===v,"cocycle")}
 const C=ps.flatMap((_,i)=>z[i]===0?[i]:[]),J=ps.map((_,i)=>i),orbits=[],lab=Array(64).fill(-1);for(let i=0;i<64;i++)if(lab[i]<0){let O=[...new Set(C.map(p=>8*act(p,i>>3)+act(p,i&7)))];O.forEach(j=>lab[j]=orbits.length);orbits.push(O)}
 const cycles=p=>{let s=new Set([0,1,2,3]),r=[];while(s.size){let i=s.values().next().value,j=i,k=0;do{s.delete(j);j=ps[p][j];k++}while(j!==i);r.push(k)}return r.sort().join("")},tab={"1111":[1,1,2,3,3],"112":[1,-1,0,1,-1],"22":[1,1,2,-1,-1],"13":[1,1,-1,0,0],"4":[1,-1,0,-1,1]},L=[];
 for(let r of [0,1,3]){let K=J.filter(p=>act(p,r)===r),ch;if(K.length===24)ch=tab["1111"].map((d,j)=>({d,chi:p=>tab[cycles(p)][j]}));else if(K.length===6)ch=[{d:1,chi:p=>1},{d:1,chi:p=>cycles(p)==="112"?-1:1},{d:2,chi:p=>p===id?2:cycles(p)==="13"?-1:0}];else{let a=[];for(let m=0;m<256;m++){let b=K.map((_,i)=>(m>>i&1)?-1:1);if(K.every((p,i)=>K.every((q,j)=>b[K.indexOf(pm[p][q])]===b[i]*b[j])))a.push(b)}ch=a.map(b=>({d:1,chi:p=>b[K.indexOf(p)]}));ch.push({d:2,chi:p=>(8*+(p===id)-a.reduce((s,b)=>s+b[K.indexOf(p)],0))/2})}
 for(let {d,chi} of ch){let P=Array.from({length:24},()=>Array(24).fill(0));for(let i=0;i<64;i++){let x=i&7,y=i>>3,t=J.find(p=>act(p,r)===x);if(t===undefined)continue;for(let a of K){let p=pm[pm[t][a]][inv[t]],o=lab[8*(act(p,y)^z[p])+x];P[o][lab[i]]+=24*d*chi(a)/K.length}}
 P=P.map((r,i)=>r.map(x=>x/orbits[i].length));ok(P.every(r=>r.every(Number.isInteger)),"int");L.push(P)}}
 const sw=orbits.map(o=>lab[8*(o[0]&7)+(o[0]>>3)]),R=L.map(P=>sw.map(i=>sw.map(j=>P[i][j]))),A=L.concat(R),diag=fn=>orbits.map((o,i)=>orbits.map((_,j)=>i===j&&fn(o[0]&7,o[0]>>3,o,i)?1:0));
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a},prim=v=>{let g=v.reduce(gcd,0n);return g>1n?v.map(x=>x/g):v},mat=(P,v)=>P.map(r=>r.reduce((s,x,i)=>s+BigInt(x)*v[i],0n));
 for(let P of A)for(let i=0;i<24;i++)for(let j=0;j<24;j++)ok(P.reduce((s,r,k)=>s+P[i][k]*P[k][j],0)===24*P[i][j],"projector");
 const vac=orbits.map(o=>BigInt((o[0]&7)===0));
 function close(ops){let B=[],q=[];function insert(v){v=prim(v);for(let [p,b] of B)if(v[p])v=prim(v.map((x,i)=>b[p]*x-v[p]*b[i]));let p=v.findIndex(x=>x!==0n);if(p<0)return;B.push([p,v]);q.push(v)}insert(vac);for(let i=0;i<q.length;i++)for(let P of ops)insert(mat(P,q[i]));return B.length}
 let weight=x=>x===0?0:[1,2,4,7].includes(x)?1:2,tests=[{name:"original",rank:close(A)}];for(let k=0;k<3;k++)tests.push({name:"diagonal difference type "+k,rank:close(A.concat([diag((x,y)=>weight(x^y)===k)]))});
 tests.push({name:"all difference types",rank:close(A.concat([0,1,2].map(k=>diag((x,y)=>weight(x^y)===k))))});
 let single=orbits.map((o,i)=>close(A.concat([diag((x,y,o,j)=>i===j)]))),adj=Array.from({length:24},(_,i)=>Array.from({length:24},(_,j)=>i!==j&&A.some(P=>P[i][j]!==0))),seen=[0];for(let i of seen)for(let j=0;j<24;j++)if(adj[i][j]&&!seen.includes(j))seen.push(j);
 return {orbits,tests,singleOrbitRanks:single,connected:seen.length,edges:adj.reduce((s,r)=>s+r.filter(Boolean).length,0)/2,scaledProjectors:L};
}
console.log(JSON.stringify(junctionExact(),null,2));
