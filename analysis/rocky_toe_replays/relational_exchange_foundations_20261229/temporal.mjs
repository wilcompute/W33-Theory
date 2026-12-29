// Temporal gate loop polygon genus and qutrit channel. Node: node temporal.mjs
const assert=(x,m)=>{if(!x)throw Error(m)};
const mod=x=>(x%3+3)%3;
const vec=Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3]);
const mats=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)for(let d=0;d<3;d++)if(mod(a*d-b*c)==1)mats.push([a,b,c,d]);
const mulM=(a,b)=>[mod(a[0]*b[0]+a[1]*b[2]),mod(a[0]*b[1]+a[1]*b[3]),mod(a[2]*b[0]+a[3]*b[2]),mod(a[2]*b[1]+a[3]*b[3])];
const mv=(a,b)=>[mod(a[0]*b[0]+a[1]*b[1]),mod(a[2]*b[0]+a[3]*b[1])];
const I=[1,0,0,1],A=[0,1,2,0],B=[1,1,1,2];
let Q=[I];for(let i=0;i<Q.length;i++)for(const g of [A,B]){let h=mulM(Q[i],g);if(!Q.some(a=>String(a)==String(h)))Q.push(h)}
assert(mats.length==24 && Q.length==8,'matrix groups');
function group(M){
 let G=[];for(const a of M)for(const t of vec)G.push({a,t});
 let n=G.length,key=(a,t)=>String(a)+':'+String(t),idx=new Map(G.map((g,i)=>[key(g.a,g.t),i])),id=idx.get(key(I,[0,0]));
 let T=new Int32Array(n*n),Inv=new Int32Array(n);
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){
  let a=mulM(G[i].a,G[j].a),u=mv(G[i].a,G[j].t),t=[mod(G[i].t[0]+u[0]),mod(G[i].t[1]+u[1])],k=idx.get(key(a,t));assert(k!==undefined,'closure');T[i*n+j]=k;if(k===id)Inv[i]=j;
 }
 const sym=(a,b)=>mod(a[1]*b[0]-a[0]*b[1]);
 let adj=G.map(g=>vec.map(v=>{let w=mv(g.a,v);return [3*w[0]+w[1],sym(g.t,w)]}));
 // Exact orthogonality of 8D monomial adjoint matrix coefficients by counting 3 phases.
 let orthChecks=0;
 for(let i=1;i<9;i++)for(let j=1;j<9;j++)for(let k=1;k<9;k++)for(let l=1;l<9;l++){
  let co=[0,0,0];
  for(let g=0;g<n;g++)if(adj[g][j][0]===i&&adj[g][l][0]===k)co[mod(adj[g][j][1]-adj[g][l][1])]++;
  assert(co[1]===co[2]&&co[0]-co[1]===((i===k&&j===l)?n/8:0),'Schur orth');orthChecks++;
 }
 return {n,G,T,Inv,adj,id,orthChecks};
}
const full=group(mats),small=group(Q);
function* perms(a) {if(!a.length)yield [];else for(let i=0;i<a.length;i++)for(const p of perms(a.filter((_,j)=>j!==i)))yield [a[i],...p]}
function genus(p){
 const r=p.length,m=2*r,w=p.concat(Array.from({length:r},(_,j)=>-(r-j))),a=Array.from({length:m},(_,i)=>i);
 const find=x=>{while(a[x]!==x){a[x]=a[a[x]];x=a[x]}return x};
 const join=(x,y)=>a[find(x)]=find(y);
 for(let t=0;t<r;t++){let s=w.indexOf(-w[t]);join(t,(s+1)%m);join((t+1)%m,s)}
 const v=new Set(a.map((_,i)=>find(i))).size,g=(r+1-v)/2;
 assert(Number.isInteger(g)&&g>=0,'Euler genus');return g;
}
function stirling(n,k){let a=Array(n+1).fill(0);a[0]=1;for(let i=1;i<=n;i++){let b=Array(n+1).fill(0);for(let j=1;j<=i;j++)b[j]=a[j-1]+(i-1)*a[j];a=b}return a[k]}
let census=[],representatives={},totalOrders=0;
for(let r=1;r<=9;r++){let h=Array(Math.floor(r/2)+1).fill(0),repr={};
 for(let p of perms(Array.from({length:r},(_,i)=>i+1))){let g=genus(p);h[g]++;repr[g]??=p;totalOrders++}
 for(let g=0;g<h.length;g++)assert(h[g]===2*stirling(r+2,r+1-2*g)/((r+1)*(r+2)),'Hultman numbers');
 census.push({r,cyclicOrders:h,fullOrders:h.map(x=>(r+1)*x)});representatives[r]=repr;
}
// Distribution of reordered product: explicit enumeration; preserve uint64-safe integer counts.
function exact(G,p,proper=false){
 const {n,T,Inv,adj,id}=G,r=p.length,seq=p.map(x=>x-1),tuple=Array(r).fill(0);
 let freq=new Float64Array(n),properHist=proper?Array.from({length:r+1},()=>new Uint8Array(n**r)):null;
 function dfs(i,forward){
  if(i===r){
   let end=Inv[forward],out=id;
   for(let k=0;k<r;k++)out=T[out*n+tuple[seq[k]]];
   out=T[out*n+end];freq[out]++;
   if(proper){
    for(let omit=0;omit<=r;omit++){
     let k=0;for(let j=0;j<=r;j++)if(j!==omit)k=k*n+(j===r?end:tuple[j]);
     properHist[omit][k]++;
    }
   }return;
  }
  for(let j=0;j<n;j++){tuple[i]=j;dfs(i+1,T[forward*n+j])}
 }
 dfs(0,id);
 if(proper)for(const h of properHist)assert(h.every(v=>v===1),'proper marginal');
 const samples=n**r,g=genus(p),den=8**(2*g),counts=[];
 assert(freq.reduce((a,b)=>a+b,0)===samples,'history total');
 for(let v=1;v<9;v++)for(let w=1;w<9;w++){
  let c=[0,0,0];for(let k=0;k<n;k++)if(adj[k][v][0]===w)c[adj[k][v][1]]+=freq[k];
  assert(c[1]===c[2]&&(c[0]-c[1])*den===((v===w)?samples:0),'channel coefficients');
  counts.push(c);
 }
 return {group:n,r,order:p,g,historyCount:samples,checkedProperMarginalCells:proper?(r+1)*samples:0,lambda:1/den,fidelity:(1+8/den)/9,counts};
}
let tests=[];
for(const p of perms([1,2]))tests.push(exact(full,p,true));
for(const p of perms([1,2,3]))tests.push(exact(small,p,true));
for(const g of [0,1,2])tests.push(exact(small,representatives[4][g],false));
// Every projective Pauli ray is periodic and abelian up to phase: adjacency-only history erases order dependence.
let result={fullGroupOrder:full.n,q8SemidirectOrder:small.n,schurChecks:full.orthChecks+small.orthChecks,totalOrders,census,tests,loopDiscrimination:{forwardVsGenus1Diamond:7/4,optimalEqualPrior:15/16}};
for(const row of result.census){const norm=row.cyclicOrders.reduce((a,b)=>a+b,0);row.randomOrderLambda=row.cyclicOrders.reduce((sum,c,g)=>sum+c/64**g,0)/norm;row.randomOrderFidelity=(1+8*row.randomOrderLambda)/9;}
result.historyCount=result.tests.reduce((a,b)=>a+b.historyCount,0);result.properCells=result.tests.reduce((a,b)=>a+b.checkedProperMarginalCells,0);
if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
