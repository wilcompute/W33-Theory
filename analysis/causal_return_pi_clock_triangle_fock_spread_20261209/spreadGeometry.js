function invariant67(){
const R=n=>Array.from({length:n},(_,i)=>i),N=40,mod=x=>(x%3+3)%3,sort=a=>a.sort((x,y)=>x-y),enc=a=>a.reduce((s,x)=>s*N+x,0),assert=(x,m)=>{if(!x)throw Error(m||"assert")};
let pts=[...new Set(R(81).slice(1).map(i=>{let v=R(4).map(j=>Math.floor(i/3**j)%3),a=v.find(x=>x);return v.map(x=>mod(x*a)).join("")}))].map(x=>x.split("").map(Number)),index=new Map(pts.map((x,i)=>[x.join(""),i])),canon=v=>{v=v.map(mod);let a=v.find(x=>x);return index.get(v.map(x=>mod(x*a)).join(""))},gens=[([a,b,c,d])=>[a+c,b,c,d],([a,b,c,d])=>[a,b+d,c,d],([a,b,c,d])=>[a+d,b+c,c,d],([a,b,c,d])=>[a+b,b,c,d-c],([a,b,c,d])=>[c,d,-a,-b]].map(f=>pts.map(x=>canon(f(x)))),adj=pts.map((a,i)=>pts.map((b,j)=>i!==j&&mod(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1])===0));
let group=[R(N)],seen=new Set([group[0].join(",")]);for(let i=0;i<group.length;i++)for(let g of gens){let h=group[i].map(j=>g[j]),k=h.join(",");if(!seen.has(k)){seen.add(k);group.push(h)}}assert(group.length===25920);
let lines=[...new Set(R(N).flatMap(i=>R(N).filter(j=>j>i&&adj[i][j]).map(j=>sort([i,j,...R(N).filter(k=>adj[i][k]&&adj[j][k])]).join(","))))].map(x=>x.split(",").map(Number)),mask=lines.map(l=>l.reduce((s,i)=>s|1n<<BigInt(i),0n)),at=R(N).map(i=>R(N).filter(j=>lines[j].includes(i))),all=(1n<<40n)-1n,sp=[];
function rec(m=0n,s=[]){if(m===all){sp.push(sort(s.slice()));return}let i=R(N).find(i=>!(m>>BigInt(i)&1n));for(let j of at[i])if(!(m&mask[j]))rec(m|mask[j],s.concat(j))}rec();assert(sp.length===36);
let inter=sp.map(a=>sp.map(b=>a.filter(i=>b.includes(i)).length)),hist={};for(let x of inter[0])hist[x]=(hist[x]||0)+1;
let results=[];for(let val of [0,1,2,3,4,5,6]){let rows=inter.map((r,i)=>r.reduce((m,x,j)=>m|(BigInt(i!==j&&x===val)<<BigInt(j)),0n)),counts={};for(let i of R(36))for(let j=i+1;j<36;j++)if(inter[i][j]===val){let z=rows[i]^rows[j];counts[z]=(counts[z]||0)+1}let h={};for(let x of Object.values(counts))h[x]=(h[x]||0)+1;results.push({val,classes:Object.keys(counts).length,h})}
return {hist,results,spreads:sp,lines}}

console.log(JSON.stringify(invariant67(),null,2));
