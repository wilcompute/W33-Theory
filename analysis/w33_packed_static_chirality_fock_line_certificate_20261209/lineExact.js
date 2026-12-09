function invariant67(){
const R=n=>Array.from({length:n},(_,i)=>i),N=40,mod=x=>(x%3+3)%3,sort=a=>a.sort((x,y)=>x-y),enc=a=>a.reduce((s,x)=>s*N+x,0),assert=(x,m)=>{if(!x)throw Error(m||"assert")};
let pts=[...new Set(R(81).slice(1).map(i=>{let v=R(4).map(j=>Math.floor(i/3**j)%3),a=v.find(x=>x);return v.map(x=>mod(x*a)).join("")}))].map(x=>x.split("").map(Number)),index=new Map(pts.map((x,i)=>[x.join(""),i])),canon=v=>{v=v.map(mod);let a=v.find(x=>x);return index.get(v.map(x=>mod(x*a)).join(""))},gens=[([a,b,c,d])=>[a+c,b,c,d],([a,b,c,d])=>[a,b+d,c,d],([a,b,c,d])=>[a+d,b+c,c,d],([a,b,c,d])=>[a+b,b,c,d-c],([a,b,c,d])=>[c,d,-a,-b]].map(f=>pts.map(x=>canon(f(x)))),adj=pts.map((a,i)=>pts.map((b,j)=>i!==j&&mod(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1])===0));
let group=[R(N)],seen=new Set([group[0].join(",")]);for(let i=0;i<group.length;i++)for(let g of gens){let h=group[i].map(j=>g[j]),k=h.join(",");if(!seen.has(k)){seen.add(k);group.push(h)}}assert(group.length===25920);
let line=R(N).filter(i=>i===0||i===1||adj[0][i]&&adj[1][i]);assert(line.length===4);let lines=[...new Set(R(N).flatMap(i=>R(N).filter(j=>j>i&&adj[i][j]).map(j=>sort([i,j,...R(N).filter(k=>adj[i][k]&&adj[j][k])]).join(","))))].map(x=>x.split(",").map(Number)),l=lines.find(a=>a.every(i=>!line.includes(i))),key=a=>sort(a.slice()).join(","),keys=[key(line),key(l)];group=group.filter(g=>keys.includes(key(line.map(i=>g[i])))&&keys.includes(key(l.map(i=>g[i]))));assert(group.length===48);let inv=group.map(g=>{let h=R(N);g.forEach((j,i)=>h[j]=i);return h});
function combos(k,fn,a=[],lo=0,allowed=()=>true){if(!k){fn(a);return}for(let i=lo;i<=N-k;i++)if(allowed(i,a))combos(k-1,fn,a.concat(i),i+1,allowed)}
let Z=R(8).map(k=>{let map=new Map(),reps=[],count=0;combos(k,a=>{count++;let x=enc(a);if(map.has(x))return;let stab=[],id=reps.length;for(let i=0;i<group.length;i++){let b=enc(sort(a.map(j=>group[i][j])));if(b===x)stab.push(i);if(!map.has(b))map.set(b,[id,i])}reps.push({a,stab})},[],0,(i,a)=>a.every(j=>!adj[i][j]));assert(count===map.size);return {map,reps,count}});
let out=[];for(let k of [6]){let num=0,ys=[];for(let y=0;y<=Math.floor(k/2);y++){let z=k-2*y;ys[y]=Z[z].reps.map(({a,stab})=>{let map=new Map(),n=0;combos(y,b=>{let x=enc(b);if(map.has(x))return;let id=num++;n++;for(let g of stab)map.set(enc(sort(b.map(i=>group[g][i]))),id)},[],0,i=>!a.includes(i));return {map,n}})}
let lo=Z.slice(1,k+1).reduce((s,x)=>s+x.reps.length,0),target=num-lo,piv=new Map(),rows=0,ops=0;
function edges(z){let e=[];for(let i=0;i<z.length;i++)for(let j=i+1;j<z.length;j++)if(adj[z[i]][z[j]])e.push([z[i],z[j]]);return e}
function val(y,z){let e=edges(z);if(e.length)return branch(y,z,e[0]);let [id,g]=Z[z.length].map.get(enc(z)),p=ys[y.length][id].map.get(enc(sort(y.map(i=>inv[g][i]))));assert(p!==undefined);return 1n<<BigInt(p)}
function branch(y,z,[a,b]){let r=z.filter(x=>x!==a&&x!==b);return val(sort(y.concat(a)),r)^val(sort(y.concat(b)),r)}
function row(x){rows++;while(x){let p=x&-x,old=piv.get(p);if(old===undefined){piv.set(p,x);return}x^=old;ops++}}
let samples=0,counts=[];let C=R(41).map(()=>R(7).map(()=>0));for(let i=0;i<=40;i++){C[i][0]=1;for(let j=1;j<=Math.min(6,i);j++)C[i][j]=(i?C[i-1][j]+C[i-1][j-1]:0)}
let rankSet=z=>z.reduce((s,x,i)=>s+C[x][i+1],0);
for(let yn of [1,0]){let zn=k-2*yn,seen=new Uint8Array(C[40][zn]),orbits=0;combos(zn,z=>{if(piv.size===target||seen[rankSet(z)])return;orbits++;let stab=[];for(let g of group){let r=sort(z.map(j=>g[j]));seen[rankSet(r)]=1;if(r.every((x,i)=>x===z[i]))stab.push(g)}let e=edges(z);if(e.length<2)return;let mark=new Set();combos(yn,y=>{if(piv.size===target||mark.has(enc(y)))return;for(let g of stab)mark.add(enc(sort(y.map(x=>g[x]))));samples++;let x=branch(y,z,e[0]);for(let b of e.slice(1))row(x^branch(y,z,b))},[],0,i=>!z.includes(i))});counts.push({yn,orbits,rank:piv.size})}
assert(num-piv.size>=lo);out.push({k,variables:num,variableOrbitCounts:ys.map(a=>a.reduce((s,b)=>s+b.n,0)),lower:lo,upper:num-piv.size,rank:piv.size,rows,ops,samples,counts,exact:lo===num-piv.size})}
return {groupOrder:group.length,independentCounts:Z.map(x=>x.count),independentOrbits:Z.map(x=>x.reps.length),out}
}














console.log(JSON.stringify(invariant67(),null,2));
