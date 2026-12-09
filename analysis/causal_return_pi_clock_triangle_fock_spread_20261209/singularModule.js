function invariant67(){
const R=n=>Array.from({length:n},(_,i)=>i),N=40,mod=x=>(x%3+3)%3,sort=a=>a.sort((x,y)=>x-y),enc=a=>a.reduce((s,x)=>s*N+x,0),assert=(x,m)=>{if(!x)throw Error(m||"assert")};
let pts=[...new Set(R(81).slice(1).map(i=>{let v=R(4).map(j=>Math.floor(i/3**j)%3),a=v.find(x=>x);return v.map(x=>mod(x*a)).join("")}))].map(x=>x.split("").map(Number)),index=new Map(pts.map((x,i)=>[x.join(""),i])),canon=v=>{v=v.map(mod);let a=v.find(x=>x);return index.get(v.map(x=>mod(x*a)).join(""))},gens=[([a,b,c,d])=>[a+c,b,c,d],([a,b,c,d])=>[a,b+d,c,d],([a,b,c,d])=>[a+d,b+c,c,d],([a,b,c,d])=>[a+b,b,c,d-c],([a,b,c,d])=>[c,d,-a,-b]].map(f=>pts.map(x=>canon(f(x)))),adj=pts.map((a,i)=>pts.map((b,j)=>i!==j&&mod(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1])===0));
let group=[R(N)],seen=new Set([group[0].join(",")]);for(let i=0;i<group.length;i++)for(let g of gens){let h=group[i].map(j=>g[j]),k=h.join(",");if(!seen.has(k)){seen.add(k);group.push(h)}}assert(group.length===25920);
let lines=[...new Set(R(N).flatMap(i=>R(N).filter(j=>j>i&&adj[i][j]).map(j=>sort([i,j,...R(N).filter(k=>adj[i][k]&&adj[j][k])]).join(","))))].map(x=>x.split(",").map(Number)),mask=lines.map(l=>l.reduce((s,i)=>s|1n<<BigInt(i),0n)),at=R(N).map(i=>R(N).filter(j=>lines[j].includes(i))),all=(1n<<40n)-1n,sp=[];
function rec(m=0n,s=[]){if(m===all){sp.push(sort(s.slice()));return}let i=R(N).find(i=>!(m>>BigInt(i)&1n));for(let j of at[i])if(!(m&mask[j]))rec(m|mask[j],s.concat(j))}rec();assert(sp.length===36);
let inter=sp.map(a=>sp.map(b=>a.filter(i=>b.includes(i)).length)),hist={};for(let x of inter[0])hist[x]=(hist[x]||0)+1;
let rows=inter.map((r,i)=>r.reduce((m,x,j)=>m|(BigInt(i!==j&&x===1)<<BigInt(j)),0n));
let ss=new Set();for(let i of R(36))for(let j=i+1;j<36;j++)if(inter[i][j]===4)ss.add(rows[i]^rows[j]);let sing=[...ss];assert(sing.length===27,"sing "+sing.length);
let vec=[0n,...rows,...sing],set=new Set(vec);assert(set.size===64);assert(vec.every(a=>vec.every(b=>set.has(a^b))));
let li=new Map(lines.map((l,i)=>[l.join(","),i])),si=new Map(sp.map((s,i)=>[s.join(","),i])),sidx=new Map(sing.map((x,i)=>[x,i]));
function spAct(g){let p=lines.map(l=>li.get(sort(l.map(i=>g[i])).join(",")));return sp.map(s=>si.get(sort(s.map(i=>p[i])).join(",")))}
function act(g){let p=spAct(g),x=sing[0],z=0n;for(let i of R(36))if(x>>BigInt(i)&1n)z|=1n<<BigInt(p[i]);return sidx.get(z)}
let trans=new Set(group.map(act));assert(trans.size===27);let H=group.filter(g=>act(g)===0);assert(H.length===960);
let q=x=>Number(rows.includes(x)),B=(x,y)=>q(x^y)^q(x)^q(y);assert(vec.every(x=>vec.every(y=>vec.every(z=>B(x,y^z)===(B(x,y)^B(x,z))))),"bilinear");assert(vec.slice(1).every(x=>vec.some(y=>B(x,y)===1)),"nondegenerate");
let A=sing.map((x,i)=>sing.map((y,j)=>+(i!==j&&B(x,y)===0))),mul=(a,b)=>a.map(r=>b[0].map((_,j)=>r.reduce((s,x,k)=>s+x*b[k][j],0))),A2=mul(A,A),I=R(27).map(i=>R(27).map(j=>+(i===j)));assert(A.every((r,i)=>r.reduce((s,x)=>s+x,0)===10&&r.every((x,j)=>A2[i][j]===5*I[i][j]-4*x+5)),"srg");
let P6=A.map((r,i)=>r.map((x,j)=>27*I[i][j]-27*x+9)),P20=A.map((r,i)=>r.map((x,j)=>135*I[i][j]+27*x-15)),den=162;
for(let P of [P6,P20])assert(mul(P,P).every((r,i)=>r.every((x,j)=>x===den*P[i][j])),"projector");
let getAct=g=>{let p=spAct(g);return sing.map(x=>{let z=0n;for(let i of R(36))if(x>>BigInt(i)&1n)z|=1n<<BigInt(p[i]);return sidx.get(z)})};
let seen6=new Set(),stabs=[];function comb(a=[],lo=0){if(a.length===6){let k=a.join(",");if(seen6.has(k))return;let st=[];for(let g of group){let z=sort(a.map(i=>g[i])).join(",");seen6.add(z);if(z===k)st.push(g)}stabs.push(st);return}for(let i=lo;i<N;i++)if(a.every(j=>!adj[i][j]))comb(a.concat(i),i+1)}comb();assert(seen6.size===10080);
let decomp=[P6,P20].map(P=>({dim:P.reduce((s,r,i)=>s+r[i],0)/den,orbitFixed:stabs.map(st=>{let z=0;for(let g of st){let p=getAct(g);z+=p.reduce((s,j,i)=>s+P[i][j],0)}assert(z%(den*st.length)===0,"fixed");return z/(den*st.length)})})),orbits=[],se=new Set();for(let i of R(27))if(!se.has(i)){let o=new Set(H.map(g=>getAct(g)[i]));for(let j of o)se.add(j);orbits.push(o.size)}assert(orbits.length===3);return {decomp,orbits,groupOrder:group.length,quadratic:"nondegenerate minus type, 28 zeros including zero",scope:"27-point rank-three action and exact irreducible multiplicities in independent six-set module" }
}

console.log(JSON.stringify(invariant67(),null,2));
