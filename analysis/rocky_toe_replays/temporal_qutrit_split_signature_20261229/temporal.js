const mod=x=>((x%3)+3)%3, v=i=>[i%3,Math.floor(i/3)], q=(x,z)=>mod(x)+3*mod(z), add=(a,b)=>q(v(a)[0]+v(b)[0],v(a)[1]+v(b)[1]), mul=(n,a)=>q(n*v(a)[0],n*v(a)[1]), sp=(a,b)=>mod(v(a)[0]*v(b)[1]-v(a)[1]*v(b)[0]);
const ray=(x,y)=>Math.min(x+9*y,mul(2,x)+9*mul(2,y));
let rays=[...new Set(Array.from({length:80},(_,i)=>ray((i+1)%9,Math.floor((i+1)/9))))], L=new Map();
let V=i=>[i%9,Math.floor(i/9)], ort=(a,b)=>mod(sp(V(a)[0],V(b)[0])+sp(V(a)[1],V(b)[1]))===0;
for(let a of rays)for(let b of rays)if(a<b&&ort(a,b)){let s=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++){let A=V(a), B=V(b);s.push(add(mul(i,A[0]),mul(j,B[0]))+9*add(mul(i,A[1]),mul(j,B[1])))}L.set(s.sort((a,b)=>a-b).join(","),[a,b])}
function channel(g,ph){let f=Array.from({length:9},()=>[]);for(let n=0;n<3**g.length;n++){let a=0,b=0,p=0;for(let k=0;k<g.length;k++){let s=Math.floor(n/3**k)%3; a=add(a,mul(s,V(g[k])[0]));b=add(b,mul(s,V(g[k])[1]));p=mod(p-s*ph[k])}if(a&&!b)return null;let t=q(v(a)[0],-v(a)[1]);f[t].push([b,p])}return f.map(s=>s.sort((a,b)=>a[0]-b[0]))}
let Fs=[];function reg(g){for(let n=0;n<3**g.length;n++){let f=channel(g,g.map((_,i)=>Math.floor(n/3**i)%3));if(f)Fs.push(f)}}reg([]);for(let a of rays)reg([a]);for(let g of L.values())reg(g);
const key=JSON.stringify, keys=new Set(Fs.map(key));
function comp(f,g){return g.map(s=>s.flatMap(([i,p])=>f[i].map(([j,r])=>[j,mod(p+r)])).sort((a,b)=>a[0]-b[0]))}
let rank=Fs.map(f=>f.filter(s=>s.length).length), counts={},idem=0,comm=0,wit=null;
for(let i=0;i<Fs.length;i++)for(let j=0;j<Fs.length;j++){let c=key(comp(Fs[i],Fs[j])),d=key(comp(Fs[j],Fs[i]));if(!keys.has(c))throw Error("closure");if(c===d)comm++;if(i===j&&c===key(Fs[i]))idem++;if(!wit&&c!==d&&rank[i]===3&&rank[j]===3&&c!==key(Fs[0])&&d!==key(Fs[0]))wit=[i,j,Fs[i],Fs[j],JSON.parse(c),JSON.parse(d)]}
for(let r of rank)counts[r]=(counts[r]||0)+1;
let pl=new Set();for(const [a,b] of L.values()){let A=[...v(V(a)[0]),...v(V(a)[1])],B=[...v(V(b)[0]),...v(V(b)[1])];let p=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)p.push(mod(A[i]*B[j]-A[j]*B[i]));if(mod(p[0]+p[5])||mod(p[0]*p[5]-p[1]*p[4]+p[2]*p[3]))throw Error("plucker");if(p.find(x=>x)===2)p=p.map(x=>mod(2*x));pl.add(p.join(","))}if(pl.size!==40)throw Error("plucker cardinal");console.log(JSON.stringify({rays:rays.length,L:L.size,n:keys.size,counts,idem,comm,wit}));
