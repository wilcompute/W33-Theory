
const assert=require("node:assert/strict"), mod=(x,n)=>(x%n+n)%n;
const dist=(x,n)=>Math.min(mod(x,n),mod(-x,n));
function bfs(n,edges,r){let ad=Array.from({length:n},()=>[]);for(let i=0;i<edges.length;i++){let [u,v]=edges[i];ad[u].push([v,i]);ad[v].push([u,i]);}let par=Array(n).fill(-1),pe=Array(n).fill(-1),d=Array(n).fill(-1),q=[r];d[r]=0;for(let u of q)for(let [v,i] of ad[u])if(d[v]===-1){d[v]=d[u]+1;par[v]=u;pe[v]=i;q.push(v);}assert.equal(q.length,n);return {ad,par,pe,d,q,sum:d.reduce((a,b)=>a+b,0)};}
function moveFlow(n,edges){let roots=Array.from({length:n},(_,r)=>bfs(n,edges,r)),r=roots.reduce((a,b,i)=>b.sum<roots[a].sum?i:a,0),T=roots[r],cost=T.sum;
 let z=Array(n).fill(0),b=Array(edges.length).fill(0),size=Array(n).fill(1);
 for(let v of [...T.q].reverse())if(v!==r){let p=T.par[v],i=T.pe[v];size[p]+=size[v];b[i]=edges[i][1]===v?size[v]:-size[v];}
 const checkFlow=b=>{let q=Array(n).fill(0);edges.forEach(([u,v],i)=>{q[u]-=b[i];q[v]+=b[i]});return q;};
 assert(checkFlow(b).every(x=>mod(x,n)===1));assert.equal(b.reduce((s,x)=>s+dist(x,n),0),cost);
 let tree=new Set(T.pe.filter(i=>i>=0)),cycs=[];
 for(let i=0;i<edges.length;i++)if(!tree.has(i)){
   let [u,v]=edges[i],Tv=bfs(n,edges.filter((_,j)=>tree.has(j)),u); // tree path u→v, need flow v→u
   let c=Array(edges.length).fill(0);c[i]=1;let x=v;
   while(x!==u){let y=Tv.par[x],j=edges.findIndex(e=>(e[0]===x&&e[1]===y)||(e[1]===x&&e[0]===y));assert(tree.has(j));c[j]=edges[j][0]===x?1:-1;x=y;}
   assert(checkFlow(c).every(x=>x===0));cycs.push(c);
 }
 let best=Infinity,enumerated=0;
 function rec(j,B){if(j===cycs.length){best=Math.min(best,B.reduce((s,x)=>s+dist(x,n),0));enumerated++;return;}for(let x=0;x<n;x++)rec(j+1,B.map((y,i)=>y+x*cycs[j][i]));}
 rec(0,b);assert.equal(best,cost);
 // Combined path: assign each nonroot increment to first shift along its path;
 // attach root increment to last shift of any depth>=2 path, else append root flip.
 b.fill(0);let rootDone=false,maxViolations=0,combinedMoves=0;
 function check(){let q=checkFlow(b).map((x,i)=>mod(x-z[i],n));maxViolations=Math.max(maxViolations,q.filter(x=>x!==0).length);}
 for(let v of T.q)if(v!==r){let x=v,first=true;while(x!==r){
  let y=T.par[x],i=T.pe[x];b[i]+=edges[i][1]===x?1:-1;
  if(first)z[v]++;
  if(y===r&&!first&&!rootDone){z[r]++;rootDone=true;}
  x=y;first=false;combinedMoves++;check();
 }}
 if(!rootDone){z[r]++;combinedMoves++;check();}
 assert(checkFlow(b).every((x,i)=>mod(x-z[i],n)===0));assert(z.every(x=>x===1));assert.equal(combinedMoves,Math.max(n,cost));assert(maxViolations<=2);
 return {n,edges:edges.length,cycleRank:cycs.length,enumerated,cost,separate:n+cost,combined:combinedMoves,maxViolations};
}
let fixtures=[];
for(let n=2;n<=8;n++){
 let path=Array.from({length:n-1},(_,i)=>[i,i+1]),star=Array.from({length:n-1},(_,i)=>[0,i+1]);fixtures.push(moveFlow(n,path),moveFlow(n,star));if(n>2)fixtures.push(moveFlow(n,[...path,[0,n-1]]));
 for(let j=0;j<4;j++){let e=[...path];for(let u=0;u<n;u++)for(let v=u+2;v<n;v++)if(e.length<n+2&&((u*13+v*17+j*19)%5===0))e.push([u,v]);fixtures.push(moveFlow(n,e));}
}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a<0n?-a:a;}
function rat(a,b=1n){let g=gcd(a,b);return [a/g,b/g];}
function add(x,y){return rat(x[0]*y[1]+x[1]*y[0],x[1]*y[1]);}
function div(x,d){return rat(x[0],x[1]*BigInt(d));}
function same(a,b){return a[0]*b[1]===b[0]*a[1];}
function choose(n,k){let x=1n;for(let i=1n;i<=BigInt(k);i++)x=x*BigInt(n-k+Number(i))/i;return x;}
function fact(n){let x=1n;for(let i=1;i<=n;i++)x*=BigInt(i);return x;}
function C(n,edges){let f=Array(1<<n).fill(null);f[0]=rat(1n);for(let s=1;s<f.length;s++){let x=rat(0n);for(let v=0;v<n;v++)if((s>>v)&1)x=add(x,f[s^(1<<v)]);if(s!==f.length-1){let cut=edges.filter(([u,v])=>((s>>u)&1)!==((s>>v)&1)).length;assert(cut>0);x=div(x,cut);}f[s]=x;}return f.at(-1);}
let coeff=[];
for(let n=3;n<=10;n++){let tree=Array.from({length:n-1},(_,i)=>[i,i+1]),cycle=[...tree,[0,n-1]],K=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)K.push([i,j]);let a=C(n,tree),b=C(n,cycle),c=C(n,K);assert(same(a,rat(2n**BigInt(n-1))));assert(same(b,rat(choose(2*n-2,n-1),2n**BigInt(n-1))));assert(same(c,rat(BigInt(n),fact(n-1))));
 coeff.push({n,tree:a.map(String),cycle:b.map(String),complete:c.map(String)});
}
let hist={frame:{0:1,2:861,4:7232,1:14,3:5812,5:13440},cell:{2:399,4:5504,0:1,1:18,3:2814,5:18624},point:{1:140,3:4300,0:1,2:1015,4:21904},flag:{1:4,3:858,5:7232,2:25,4:5800,0:1,6:13440},triangle:{2:17,3:426,4:4128,5:12032,1:4,6:10752,0:1}};
let medianRows=Object.entries(hist).map(([kind,h])=>{assert.equal(Object.values(h).reduce((a,b)=>a+b,0),27360);return {kind,sum:Object.entries(h).reduce((s,[d,k])=>s+Number(d)*k,0)};});
let median=Math.min(...medianRows.map(o=>o.sum));assert.equal(median,102686);
let pt=[2,3,4,4,5],un=[2.8,4.6,5.6,6.4,0];let weights=pt.map((x,i)=>(14*x+15*un[i])/29);assert(weights.every(x=>x>=70/29-1e-12));
console.log(JSON.stringify({fixtures,flowEnumerationTotal:fixtures.reduce((s,x)=>s+x.enumerated,0),coeff,medianRows,native:{N:27360,modularShiftMinimum:median,separateOrder:27360+median,combinedOrder:median,packingLower:70/29,packingUpper:14/5,gradientCoefficientLog10Upper:27359*Math.log10(29/35),packingPartWeight:weights}},null,2));
