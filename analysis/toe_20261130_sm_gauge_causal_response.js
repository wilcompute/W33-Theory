function run(){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),mod=x=>(x%3+3)%3,ok=(v,m)=>{if(!v)throw Error(m)},tup=(n,p=3)=>I(p**n).map(i=>I(n).map(j=>Math.floor(i/p**j)%p)),comb=(a,k)=>k===0?[[]]:a.flatMap((x,i)=>comb(a.slice(i+1),k-1).map(y=>[x,...y]));
// Rebuild SM code using the electroweak twist c=-w5 (overall sign irrelevant).
const W=tup(5,2).map(x=>x.map(v=>1-2*v)).filter(x=>x.filter(v=>v===-1).length%2===0&&!x.every(v=>v===1)),c=W.map(w=>mod(-w[4])),G=I(4).map(i=>W.map((w,j)=>mod(c[j]*(1-w[i])/2))),rep=[];
for(const s of comb(I(15),3))for(const a of tup(3,2).map(x=>x.map(v=>v+1))){if(G.every(r=>mod(sum(s.map((i,j)=>r[i]*a[j])))===0)&&mod(sum(s.map((i,j)=>c[i]*a[j])))===1){let w=s.map(i=>G.filter(r=>r[i]!==0).length);ok(w.every(Boolean),"syndrome");let J=(1/w[0]/w[1]+1/w[0]/w[2]+1/w[1]/w[2])/2,K=1.5*sum(w.map(x=>1/x**2));rep.push({support:s,a,syndrome_weights:w,J,K,ratio:K/J})}}
ok(rep.length===25&&rep.every(r=>r.ratio>=3-1e-12),"SM reps");const ratios={};for(const r of rep){let k=r.ratio.toFixed(9);ratios[k]=(ratios[k]||0)+1}
// Direct real-time Kubo responses on the actual two-branch 486 state model.
const edges=[[[0,1],[1,2],[2,3],[0,3],[0,2]],[[0,1],[1,2],[2,3],[0,3],[1,3]]],faces=[[[1,1,0,0,-1],[0,0,1,-1,1]],[[1,0,0,-1,1],[0,1,1,0,-1]]],states=tup(5),D=states.length,N=2*D,id=x=>sum(x.map((v,i)=>v*3**i)),cos=[1,-.5,-.5];
function charge(b,x){let q=Array(4).fill(0);edges[b].forEach(([i,j],k)=>{q[i]=mod(q[i]-x[k]);q[j]=mod(q[j]+x[k])});return q}
const Q=I(N).map(i=>charge(+(i>=D),states[i%D])),move=Int32Array.from(I(N).map(i=>{let b=+(i>=D),x=states[i%D],s=b?-1:1;return (1-b)*D+id([mod(x[0]+s*x[4]),x[1],mod(x[2]-s*x[4]),x[3],x[4]])}));ok(I(N).every(i=>Q[i].join()===Q[move[i]].join()),"charge");
const adj=[];for(let k=0;k<7;k++)for(let s of [1,2])adj.push(Int32Array.from(I(N).map(i=>{let b=+(i>=D),x=states[i%D],v=k<2?faces[b][k]:I(5).map(j=>+(j===k-2));return b*D+id(x.map((z,j)=>mod(z+s*v[j])))})));
const pars=[{U:.1,J:.02,gamma:.1},{U:.1,J:.3,gamma:.1},{U:.1,J:.3,gamma:1},{U:1,J:.3,gamma:.1}],rows=[];
for(const {U,J,gamma} of pars){const weights=[1,1.25,.75,1,1],di=I(N).map(i=>Q[i].filter(Boolean).length-2*U*sum(states[i%D].map((v,k)=>weights[k]*cos[v]))+(i>=D?.2:0));const apply=(x,y)=>{for(let i=0;i<N;i++){let v=di[i]*x[i]-gamma*x[move[i]];for(let k=0;k<7;k++)v-=(k<2?1:J)*(x[adj[2*k][i]]+x[adj[2*k+1][i]]);y[i]=v}};
let shift=Math.max(...di)+4+10*J+gamma+1,x=Float64Array.from(I(N).map(()=>1/Math.sqrt(N))),y=new Float64Array(N),E=0,res=1;
for(let k=0;k<16000;k++){apply(x,y);E=dot(x,y);res=Math.sqrt(sum(y.map((v,i)=>(v-E*x[i])**2)));if(res<1e-10)break;for(let i=0;i<N;i++)y[i]=shift*x[i]-y[i];let n=Math.sqrt(dot(y,y));for(let i=0;i<N;i++)y[i]/=n;[x,y]=[y,x]}ok(res<2e-9,"ground");
const obs={q0:x.map((v,i)=>v*cos[Q[i][0]]),q1:x.map((v,i)=>v*cos[Q[i][1]]),q2:x.map((v,i)=>v*cos[Q[i][2]]),e01:x.map((v,i)=>v*cos[states[i%D][0]]),e23:x.map((v,i)=>v*cos[states[i%D][2]]),g:x.map((v,i)=>v*(i<D?1:-1)),b0:x.map((v,i)=>(x[adj[0][i]]+x[adj[1][i]])/2),b1:x.map((v,i)=>(x[adj[2][i]]+x[adj[3][i]])/2)};
function evolve(b,t){let re=Float64Array.from(b),im=new Float64Array(N),dt=t/Math.max(1,Math.ceil(t/.025)),n=Math.max(1,Math.ceil(t/.025));let tmpR=new Float64Array(N),tmpI=new Float64Array(N);
for(let k=0;k<n;k++){let r=Float64Array.from(re),u=Float64Array.from(im);for(let j=1;j<=18;j++){apply(r,tmpR);apply(u,tmpI);for(let i=0;i<N;i++){let a=(tmpI[i]-E*u[i])*dt/j,b=-(tmpR[i]-E*r[i])*dt/j;tmpR[i]=a;tmpI[i]=b}for(let i=0;i<N;i++){re[i]+=tmpR[i];im[i]+=tmpI[i]}[r,tmpR]=[tmpR,r];[u,tmpI]=[tmpI,u]}}return {im,norm:dot(re,re)+dot(im,im)}}
let responses={};const pairs=[["q0","q1"],["q0","q2"],["e01","e23"],["b0","b1"],["g","q0"],["g","e01"],["g","g"]];
for(const [a,b] of pairs){let rr=[];for(const t of [.05,.1,.25,.5,1,2,4]){let z=evolve(obs[b],t);ok(Math.abs(z.norm-dot(obs[b],obs[b]))<1e-9,"unitary");rr.push({t,response:2*dot(obs[a],z.im)})}responses[a+"_"+b]=rr}
rows.push({U,J,gamma,E,res,responses})}
return {SM_distance3:{weights:W,checks:G,logical_charge:c,representatives:rep,ratio_census:ratios},causal:{dimension:N,rows}}
}
console.log(JSON.stringify(run(),null,2));
