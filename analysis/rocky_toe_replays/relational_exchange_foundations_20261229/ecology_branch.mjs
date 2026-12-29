// True branching control: remove sibling guard, allowing every branch to record independently.
// One forced-marked seed; independent child subtree factors; finite unitary Taylor solver.
const assert=(x,m)=>{if(!x)throw Error(m)};
function tree(b,L){const p=[-1],c=[[]],d=[0];for(let u=0;u<p.length;u++)if(d[u]<L)for(let j=0;j<b;j++){let v=p.length;p.push(u);c[u].push(v);c.push([]);d.push(d[u]+1)}return {p,c,d}}
function mc(b,L){let T=tree(b,L),n=T.p.length,masks=[],wt=[],adj=[],index=new Map(),counts=new Map();
 const pop=x=>x.toString(2).split('1').length-1;
 for(let m=0;m<2**n;m++)if(T.p.every((p,i)=>p<0||!(m>>i&1)||m>>p&1)){index.set(m,masks.length);masks.push(m);wt.push(pop(m));}
 let expected=2;for(let i=1;i<=L;i++)expected=1+expected**b;
 assert(masks.length===expected,"ideal recurrence");
 let reversals=0,maxDegree=0;
 for(let i=0;i<masks.length;i++){let m=masks[i],out=[];
  for(let v=0;v<n;v++)if((T.p[v]<0 || m>>T.p[v]&1) && T.c[v].every(j=>!(m>>j&1))){
   let m1=m^(1<<v);assert(index.has(m1),"reachable");out.push([index.get(m1),m>>v&1?1:-1]);reversals++;
   // f'_x positive from count-1 state, negative from count+1
  }adj.push(out);maxDegree=Math.max(maxDegree,out.length);
 }
 for(let i=0;i<adj.length;i++)for(let [j,s]of adj[i])assert(adj[j].some(([k,t])=>k===i&&t===-s),"skew generator");
 return {b,L,n,masks,wt,adj,reversals,maxDegree};
}
function evolve(S,times){
 const n=S.masks.length,dt=.02,order=12;
 let f=new Float64Array(n);f[0]=1;
 function step(){let sum=f.slice(),term=f;
  for(let k=1;k<=order;k++){let nxt=new Float64Array(n),scale=dt/k;
   for(let i=0;i<n;i++){let z=0;for(let [j,s]of S.adj[i])z+=s*term[j];nxt[i]=z*scale;sum[i]+=nxt[i];}term=nxt;
  }f=sum;
 }
 let out=[],k=0;
 for(let t of times){
  let steps=Math.round(t/dt);while(k<steps)step(),k++;
  let norm=0,mean=0,mean2=0,nonempty=0,parity=0;
  for(let i=0;i<n;i++){let p=f[i]**2,w=S.wt[i];norm+=p;mean+=p*w;mean2+=p*w*w;parity+=p*((w%2)?-1:1);if(w>0)nonempty+=p}
  assert(Math.abs(norm-1)<1e-10,"norm");
  // Seed fixed, b identical independent branches. Full capture count mean & variance from factorization.
  let total=S.b*mean,totalNodes=S.b*S.n;
  out.push({b:S.b,depth:S.L+1,t,branchStates:n,fullStatesLog:S.b*Math.log(n),physicalNonRootNodes:totalNodes,mean:total,density:total/totalNodes,var:S.b*(mean2-mean*mean),probAllEmpty:(1-nonempty)**S.b,echo:Math.abs(parity)**S.b,norm});
 }return out;
}
const times=[.5,1,2,4,6,8,10],cases=[];
for(const [b,L]of [[2,0],[2,1],[2,2],[2,3],[3,0],[3,1],[3,2],[4,0],[4,1]]){
 const S=mc(b,L),results=evolve(S,times);
 cases.push({b,L,branchStates:S.masks.length,reversals:S.reversals,maxDegree:S.maxDegree,results});
}
// One-level stars: each leaf independently oscillates between blank and marked, exact product.
for(const C of cases.filter(c=>c.L===0))for(const x of C.results)assert(Math.abs(x.mean-C.b*Math.sin(x.t)**2)<1e-10,"star product");
// Taylor one-step remainder bound <= exp(dt*maxDegree) (dt*maxDegree)^(order+1)/(order+1)!
const result={cases,totalInverseEdges:cases.reduce((s,c)=>s+c.reversals,0)};
if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
