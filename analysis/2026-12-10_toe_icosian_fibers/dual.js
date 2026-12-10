'use strict';
function dual(){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},mod=(x,n)=>(x%n+n)%n,sort=a=>a.slice().sort((x,y)=>x-y),key=a=>sort(a).join(),comb=(a,k)=>k===0?[[]]:a.flatMap((x,i)=>comb(a.slice(i+1),k-1).map(t=>[x,...t])),rank=rows=>{let p=new Map();for(let a of rows)while(a){let i=a.toString(2).length-1;if(p.has(i))a^=p.get(i);else{p.set(i,a);break}}return p.size};
return [2,3,4].map(k=>{let L=2*k,idx=a=>a.reduce((s,x,i)=>s+mod(x,L)*L**i,0),F=new Map(),E=new Map(),cells=0,tets=0,oct=0;
function face(t){let s=key(t);if(!F.has(s))F.set(s,{id:F.size,cells:[]});F.get(s).cells.push(cells)}
for(let x of R(L))for(let y of R(L))for(let z of R(L)){let c=[x,y,z],a=R(8).map(m=>c.map((v,i)=>v+(m>>i&1))).filter(v=>v.reduce((a,b)=>a+b)%2===0).map(idx);for(let t of comb(a,3))face(t);cells++;tets++;
if((x+y+z)%2){for(let m of R(8)){let t=R(3).map(i=>idx(c.map((v,j)=>v+(i===j?(m>>i&1?1:-1):0))));face(t)}cells++;oct++}}
let faces=[...F.entries()];for(let [s,f] of faces){ck(f.cells.length===2,"facet");for(let t of comb(s.split(",").map(Number),2)){let q=key(t);if(!E.has(q))E.set(q,[]);E.get(q).push(f.id)}}
let fl=faces.map(x=>x[1]);let rows=[];for(let a of E.values()){ck(a.length===4,"square");let cnt=new Map();for(let i of a)for(let j of fl[i].cells)cnt.set(j,(cnt.get(j)||0)+1);ck(cnt.size===4&&[...cnt.values()].every(x=>x===2),"dual square");rows.push(a.reduce((s,i)=>s^(1n<<BigInt(i)),0n))}
let G=R(cells).map(()=>[]);fl.forEach(({cells:[a,b]})=>{G[a].push(b);G[b].push(a)});let seen=new Set([0]);for(let i of seen)G[i].forEach(j=>seen.add(j));ck(seen.size===cells,"connected");
let cycleRank=F.size-cells+1,r=rank(rows);ck(cycleRank-r===3,"H1");return {k,tets,octahedra:oct,dualVertices:cells,dualEdges:F.size,dualSquares:E.size,graphFreeRank:cycleRank,squareRank:r,H1:cycleRank-r}
})}
console.log(JSON.stringify(dual(),null,2));
