function run(){
const assert=(v,m)=>{if(!v)throw Error(m)},sum=a=>a.reduce((s,x)=>s+x,0),mod=x=>(x%3+3)%3,tuple=(n)=>Array.from({length:3**n},(_,i)=>Array.from({length:n},(_,j)=>Math.floor(i/3**j)%3)),dot=(a,b)=>sum(a.map((x,i)=>x*b[i]));
// Auxiliary triangle: characteristic polynomial of H with diagonal 0,1,1 and hopping -h with one Z phase.
function ground(h,c){let a=-2*h-1,b=0;const f=e=>e*(e-1)**2-h*h*(3*e-2)+2*h**3*c;assert(f(a)<0&&f(b)>0,"bracket");for(let i=0;i<100;i++){let m=(a+b)/2;if(f(m)>0)b=m;else a=m}return (a+b)/2}
const aux=[.01,.03,.05,.1,.2,.3].map(h=>{let e0=ground(h,1),e1=ground(h,-.5),u=(e1-e0)/3;return {h,E0:e0,E1:e1,U:u,U_over_h3:u/h**3,constant:(e0+2*e1)/3}});
function solve(diag,adj,weights,init,maxit=9000,tol=2e-10){let n=diag.length,x=Float64Array.from(init),y=new Float64Array(n),norm=Math.sqrt(dot(x,x));for(let i=0;i<n;i++)x[i]/=norm;let shift=Math.max(...diag)+2*sum(weights)+1,E,res,it=0;
function apply(){for(let i=0;i<n;i++){let v=diag[i]*x[i];for(let j=0;j<weights.length;j++)v-=weights[j]*(x[adj[2*j][i]]+x[adj[2*j+1][i]]);y[i]=v}}
for(;it<maxit;it++){apply();E=dot(x,y);res=Math.sqrt(sum(y.map((v,i)=>(v-E*x[i])**2)));if(res<tol)break;for(let i=0;i<n;i++)y[i]=shift*x[i]-y[i];norm=Math.sqrt(dot(y,y));for(let i=0;i<n;i++)y[i]/=norm;[x,y]=[y,x]}apply();E=dot(x,y);res=Math.sqrt(sum(y.map((v,i)=>(v-E*x[i])**2)));return {E,res,it,x}}
const ids=(n)=>Array.from({length:n},(_,i)=>i),cos=[2,-1,-1];
// Triangular torus 2x2 with distinct oriented parallel edges.
const L=2,V=4,at=(x,y)=>mod2(x)+2*mod2(y);function mod2(x){return (x%2+2)%2}
const E=[],F=[];for(let y=0;y<L;y++)for(let x=0;x<L;x++){let v=at(x,y);E.push([v,at(x+1,y)],[v,at(x,y+1)],[v,at(x+1,y+1)])}
const edge=(x,y,d)=>3*at(x,y)+d;
for(let y=0;y<L;y++)for(let x=0;x<L;x++){let a=Array(12).fill(0),b=a.slice();a[edge(x,y,0)]=1;a[edge(x+1,y,1)]=1;a[edge(x,y,2)]=-1;b[edge(x,y,2)]=1;b[edge(x,y+1,0)]=-1;b[edge(x,y,1)]=-1;F.push(a,b)}
const boundary=e=>{let b=Array(V).fill(0);E.forEach(([u,v],i)=>{b[u]+=e[i];b[v]-=e[i]});return b};
assert(F.every(f=>boundary(f).every(x=>x===0))&&ids(12).every(i=>sum(F.map(f=>f[i]))===0),"chain");
const wx=Array(12).fill(0),wy=wx.slice();wx[edge(0,0,0)]=wx[edge(1,0,0)]=1;wy[edge(0,0,1)]=wy[edge(0,1,1)]=1;
const states=tuple(7),id=x=>sum(x.map((v,i)=>v*3**i)),adj=[];
for(let j=0;j<8;j++)for(let d of [1,2])adj.push(Int32Array.from(states.map(x=>id(x.map((v,i)=>mod(v+(j===7?-d:i===j?d:0)))))));
const flux=states.map(x=>ids(12).map(i=>mod(sum(x.map((v,j)=>v*F[j][i])))));
assert(new Set(flux.map(x=>x.join(""))).size===2187,"face independence");
let all=new Set;for(const [u,v] of tuple(2))for(const f of flux){let k=f.map((x,i)=>mod(x+u*wx[i]+v*wy[i]));assert(boundary(k).every(x=>mod(x)===0),"Gauss");all.add(k.join(""))}assert(all.size===3**9,"all sectors");
const torus=[];for(const ratio of [0,.03,.1,.25,.5,1,2,4]){let sectors=[];for(const [u,v] of [[0,0],[1,0],[0,1],[1,1],[1,2]]){let diag=flux.map(f=>-ratio*sum(f.map((x,i)=>cos[mod(x+u*wx[i]+v*wy[i])])));let r=solve(diag,adj,Array(8).fill(1),Array(states.length).fill(1));let W=sum(adj.filter((_,i)=>i%2===0).map(a=>sum(r.x.map((x,i)=>x*r.x[a[i]]))))/8;let el=ratio?dot(r.x.map(x=>x*x),diag)/(-2*ratio*12):0;sectors.push({sector:[u,v],energy:r.E,residual:r.res,iterations:r.it,mean_plaquette:W,electric_cosine:el})}torus.push({U_over_K:ratio,sectors,sector_spread:Math.max(...sectors.map(x=>x.energy))-sectors[0].energy})}
// Integrated matter/gauge: eliminate vertex charge by Gauss on tetrahedron. E=6, all link flux labels retained.
const te=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)te.push([i,j]);const tf=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)for(let k=j+1;k<4;k++)tf.push(te.map(([a,b])=>a===i&&b===j||a===j&&b===k?1:a===i&&b===k?-1:0));
const ts=tuple(6),ta=[];for(const f of [...tf,...ids(6).map(j=>ids(6).map(i=>+(i===j)))])for(let d of [1,2])ta.push(Int32Array.from(ts.map(x=>id(x.map((v,i)=>mod(v+d*f[i]))))));
const q=ts.map(x=>{let a=Array(4).fill(0);te.forEach(([v,w],i)=>{a[v]-=x[i];a[w]+=x[i]});return a.map(mod)});
const ncharge=q.map(x=>x.filter(Boolean).length),integrated=[];
for(const m of [.1,1,4])for(const u of [.1,1,4])for(const j of [.001,.1,.5]){let di=ts.map((x,i)=>m*ncharge[i]-u*sum(x.map(v=>cos[v]))),r=solve(di,ta,[...Array(4).fill(1),...Array(6).fill(j)],Array(ts.length).fill(1));let obs=k=>sum(ta.filter((_,i)=>i%2===0&&i/2>=k[0]&&i/2<k[1]).map(a=>sum(r.x.map((x,i)=>x*r.x[a[i]]))))/(k[1]-k[0]);integrated.push({mass:m,U:u,J:j,energy:r.E,charge_density:dot(r.x.map(x=>x*x),ncharge)/4,plaquette:obs([0,4]),dressed_hop:obs([4,10]),residual:r.res})}
// Positive local mass/edge gauge operators and third order scale matching.
const g=.05,K=569/1200*g**3,J=293/6400*g**5,h=Math.cbrt(K),match={g,K,J,h,exact_aux_U:(ground(h,-.5)-ground(h,1))/3,leading_U:K};
return {aux,torus:{vertices:V,edges:E,faces:F,sector_dim:2187,physical_dim:all.size,rows:torus},integrated:{dimension:729,edges:te,rows:integrated},match};
}
console.log(JSON.stringify(run(),null,2));
