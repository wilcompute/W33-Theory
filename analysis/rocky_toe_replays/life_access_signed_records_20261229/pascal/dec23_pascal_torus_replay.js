
const n=7, B=[],F=x=>x.join(",");
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++)B.push([i,j,k]);
const idx=new Map(B.map((x,i)=>[F(x),i]));
const at=x=>idx.get(F(x));
const S=B.map(x=>at(x.map(i=>(i+1)%n).sort((a,b)=>a-b)));
const U=B.map(([i,j,k])=>[i,j-i-1,k-j-1,n-1-k]);
const tr=(a,b)=>U.map(u=>{if(!u[b])return -1;let [i,j,k]=u.map((q,r)=>q+(r==a)-(r==b));return at([i,i+j+1,i+j+k+2]);});
const A=tr(0,3), C=tr(1,2), T00=tr(0,2),T11=tr(1,3);
const steps=[S,A,C];
function reach(start,rev){const d=Array(35).fill(Infinity);const Q=[start];d[start]=0;for(let h=0;h<Q.length;h++){const x=Q[h];for(const g of steps){const y=rev?g.indexOf(x):g[x];if(y>=0&&d[y]===Infinity){d[y]=d[x]+1;Q.push(y);}}}return [Q.length,Math.max(...d.filter(Number.isFinite))];}
let hist={};for(let x=0;x<35;x++){const key=reach(x,false).join(",");hist[key]=(hist[key]||0)+1;}
const faces=(a,b)=>Array.from({length:n},(_,t)=>at([t,(t+a)%n,(t+b)%n].sort((a,b)=>a-b)));
const ff=new Set([...faces(1,3),...faces(2,3)]);
let cross=[];
for(const g of [A,T11,T00,C]){let z=[0,0,0,0];for(let i=0;i<35;i++)if(g[i]>=0)z[2*Number(ff.has(i))+Number(ff.has(g[i]))]++;cross.push(z);}
let seen=new Set,orbits=[];for(let i=0;i<35;i++)if(!seen.has(i)){const orbit=[];for(let j=i;!seen.has(j);j=S[j]){seen.add(j);orbit.push(j);}orbits.push({base:F(B[i]),faces:orbit.filter(x=>ff.has(x)).length,q:orbit.map(x=>B[x].reduce((s,v)=>s+v,0)-3).sort((a,b)=>a-b)});}
function rank(cols){const piv=[];for(let v of cols){for(let i=0;i<v.length;i++){if(!v[i])continue;if(!piv[i]){if(v[i]==2)v=v.map(y=>(2*y)%3);piv[i]=v;break;}const f=v[i],p=piv[i];for(let j=i;j<v.length;j++)v[j]=(v[j]+6-f*p[j])%3;}}return piv.filter(Boolean).length;}
let cols=[],subs=Object.fromEntries(["A","B","C"].map(k=>[k,[]]));
let ss=[0,1,2,3,4,5,6].flatMap((_,k)=>[S.reduce((v,w,i)=>(v[i]=i,v),[])]).slice(0,1)[0];
for(let k=0;k<7;k++){for(let [l,terms] of [["A",[[A,1]]],["B",[[T11,1],[T00,-1]]],["C",[[C,-1]]]]){const z=Array(1225).fill(0);for(const [g,c] of terms)for(let i=0;i<35;i++)if(g[i]>=0){let h=ss[g[i]]*35+ss[i];z[h]=(z[h]+c+3)%3;}cols.push(z);subs[l].push(z.slice());}ss=ss.map(i=>S[i]);}
const p=[at([0,1,2]),at([4,5,6])];console.log(JSON.stringify({hist,rank:rank(cols.map(x=>x.slice())), individual:Object.fromEntries(Object.entries(subs).map(([k,v])=>[k,rank(v)])),orbits,cross, p, fwd:reach(p[1],false),rev:reach(p[0],true)},null,2));

