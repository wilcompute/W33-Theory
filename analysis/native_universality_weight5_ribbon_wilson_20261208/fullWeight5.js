function fullWeight5(){
const R=n=>Array.from({length:n},(_,i)=>i),N=40,mod=x=>(x%3+3)%3,assert=(x,m)=>{if(!x)throw Error(m||"assert")};
let pts=[...new Set(R(81).slice(1).map(i=>{let v=R(4).map(j=>Math.floor(i/3**j)%3),a=v.find(x=>x);return v.map(x=>mod(x*a)).join("")}))].map(x=>x.split("").map(Number)),idx=new Map(pts.map((x,i)=>[x.join(""),i])),canon=v=>{v=v.map(mod);let a=v.find(x=>x);return idx.get(v.map(x=>mod(x*a)).join(""))},digits=R(27).map(i=>[i%3,Math.floor(i/3)%3,Math.floor(i/9)]),G=digits.map(([x,y,z])=>pts.map(([a,b,c,d])=>canon([a+x*c+z*d,b+z*c+y*d,c,d]))),adj=pts.map((a,i)=>pts.map((b,j)=>i!==j&&mod(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1])===0));
let enc=a=>a.reduce((s,x)=>s*N+x,0),sort=a=>a.sort((x,y)=>x-y),ind=a=>a.every((x,i)=>a.slice(i+1).every(y=>!adj[x][y]));function combos(k,fn,a=[],lo=0){if(!k){fn(a);return}for(let i=lo;i<=N-k;i++)combos(k-1,fn,a.concat(i),i+1)}
// orbit entries encode orbit id and group element taking representative to word
function orb(ns,enumerate){let map=new Map(),reps=[],stabs=[];enumerate(a=>{let code=enc(a);if(map.has(code))return;let id=reps.length;reps.push(a);let stab=0;for(let g=0;g<27;g++){let b=a.map(j=>G[g][j]);b=sort(b.slice(0,ns)).concat(sort(b.slice(ns)));let k=enc(b);if(k===code)stab|=1<<g;if(!map.has(k))map.set(k,id*27+g)}stabs.push(stab)});return {map,reps,stabs}}
let singles=R(5).map(k=>orb(k+1,fn=>combos(k+1,a=>{if(ind(a))fn(a)}))),aa=orb(2,fn=>combos(2,a=>{for(let i of R(N))if(!a.includes(i))fn(a.concat(i))})),trip=orb(1,fn=>combos(3,a=>{for(let i of R(N))if(!a.includes(i))fn([i,...a])})),zz=orb(5,fn=>combos(5,fn)),bb=trip.reps.map(([i,...a],j)=>ind(a)?j:-1).filter(x=>x>=0),ff=zz.reps.map((a,j)=>ind(a)?j:-1).filter(x=>x>=0);
let edges=a=>a.flatMap((x,i)=>a.slice(i+1).filter(y=>adj[x][y]).map(y=>[x,y,a.filter(z=>z!==x&&z!==y)]));
let chars=digits.map(a=>digits.map(b=>mod(a.reduce((s,x,i)=>s+x*b[i],0))));
// group GL(2,3) normalizer acts on symmetric matrices B -> A B A^T; enumerate dual character orbits (also handles +/-)
let CG=[];for(let a of R(3))for(let b of R(3))for(let c of R(3))for(let d of R(3))if(mod(a*d-b*c)){let map=digits.map(([x,y,z])=>mod(a*a*x+b*b*y+2*a*b*z)+3*mod(c*c*x+d*d*y+2*c*d*z)+9*mod(a*c*x+b*d*y+(a*d+b*c)*z));CG.push(chars.map(ch=>chars.findIndex(h=>h.every((v,i)=>v===ch[map[i]]))))}
let seen=new Set(),classes=[];for(let i=0;i<27;i++)if(!seen.has(i)){let q=[i];seen.add(i);for(let k=0;k<q.length;k++)for(let g of CG){let j=g[q[k]];if(!seen.has(j)){seen.add(j);q.push(j)}}// char conjugate merges if necessary
classes.push(q)}
let results=[];for(let cls of classes){let h=cls[0],ch=chars[h],ok=s=>ch.every((v,g)=>!(s>>g&1)||v===0),A=aa.stabs.map(()=>-1),B=trip.stabs.map(()=>-1),n=0;for(let i of R(A.length))if(ok(aa.stabs[i]))A[i]=n++;for(let i of bb)if(ok(trip.stabs[i]))B[i]=n++;let free=ff.filter(i=>ok(zz.stabs[i])).length,lo=singles.reduce((s,o)=>s+o.stabs.filter(ok).length,0)+(h===0?0:0); // vacuum adds one, singleton uniform removes one for trivial, cancel
let pow=[1,2,3],zero=[0n,0n],xor=(a,b)=>[a[0]^b[0],a[1]^b[1]],term=(i,g)=>i<0?zero:[pow[ch[g]]&1?1n<<BigInt(i):0n,pow[ch[g]]&2?1n<<BigInt(i):0n],lookup=(o,arr,a)=>{let k=o.map.get(enc(a));return term(arr[Math.floor(k/27)],k%27)},av=(i,j,k)=>lookup(aa,A,[Math.min(i,j),Math.max(i,j),k]),bv=(i,t)=>{let e=edges(t);return e.length?xor(av(i,e[0][0],e[0][2][0]),av(i,e[0][1],e[0][2][0])):lookup(trip,B,[i,...t])};
let piv=new Map(),rows=0,ops=0;function times(a,c){return c===1?a:c===2?[a[1],a[0]^a[1]]:[a[0]^a[1],a[0]]}function row(a){rows++;while(a[0]||a[1]){let r=a[0]|a[1],bit=r&-r,c=(a[0]&bit?1:0)+(a[1]&bit?2:0),b=piv.get(bit);if(!b){piv.set(bit,times(a,c===2?3:c===3?2:1));return}a=xor(a,times(b,c));ops++}}
for(let [i,...t] of trip.reps){let e=edges(t);if(e.length>1){let z=bv(i,t);for(let [x,y,[k]] of e.slice(1))row(xor(z,xor(av(i,x,k),av(i,y,k))))}}
for(let t of zz.reps){let e=edges(t);if(e.length>1){let q=e.map(([x,y,r])=>xor(bv(x,r),bv(y,r)));for(let z of q.slice(1))row(xor(z,q[0]))}}
let hi=n+free-piv.size;assert(hi>=lo,"rank bound");results.push({char:digits[h],classSize:cls.length,variables:n,free,rows,rank:piv.size,ops,lower:lo,upper:hi,exact:lo===hi});}
return {classes:results,fullLower:results.reduce((s,x)=>s+x.classSize*x.lower,0),fullUpper:results.reduce((s,x)=>s+x.classSize*x.upper,0)}
}
console.log(JSON.stringify(fullWeight5(),null,2));
