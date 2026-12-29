// Autonomous finite-work record growth, rooted-tree exact sector and radial walk.
// Dependency-free Node.js. A clockless control Hamiltonian, not an emergent time law.
const assert=(p,m)=>{if(!p)throw Error(m)};
const q=3;
function tree(b,L){
 const parent=[-1], children=[[]], depth=[0];
 for(let u=0;u<parent.length;u++)if(depth[u]<L)for(let j=0;j<b;j++){
  const v=parent.length;parent.push(u);depth.push(depth[u]+1);children.push([]);children[u].push(v);
 }
 return {parent,children,depth}
}
function validPath(T,leaf,a){
 let x=Array(T.parent.length).fill(0);
 for(let v=leaf;v>=0;v=T.parent[v])x[v]=a;
 return x;
}
// Local parent-child exchange enabled by a marked parent, empty siblings and empty child descendants.
// It changes a work-filled blank into a marked cell with empty work, or reverses.
function transition(T,x,u,v){
 let a=x[u]; if(!a || (x[v]!==0 && x[v]!==a))return false;
 if(T.children[u].some(w=>w!==v && x[w]!==0) || T.children[v].some(w=>x[w]!==0))return false;
 return true;
}
function energy(x){return x.reduce((n,a)=>n+(a!==0?1:0)+(a===0?1:0),0)}
let micro=[];
for(let b=1;b<=4;b++)for(let L=1;L<=4;L++){
 let T=tree(b,L),n=T.parent.length,tests=0,edgeChecks=0;
 for(let a=1;a<=q;a++)for(let leaf=0;leaf<n;leaf++){
  const x=validPath(T,leaf,a);
  let reachable=[];
  for(let u=0;u<n;u++)for(let v of T.children[u]){
   tests++;
   if(!transition(T,x,u,v))continue;
   let y=x.slice();y[v]=y[v]===0?a:0;
   assert(energy(x)===energy(y),"finite energy");
   assert(transition(T,y,u,v),"inverse eligible");
   let z=y.slice();z[v]=z[v]===0?a:0;
   assert(x.every((d,i)=>d===z[i]),"inverse exact");
   let end=x[v]?u:v, y0=validPath(T,end,a);
   assert(y.every((d,i)=>d===y0[i]),"path invariant");
   reachable.push(end);edgeChecks++;
  }
  let expected=[...T.children[leaf],...(leaf===0?[]:[T.parent[leaf]])].sort((a,b)=>a-b);
  assert(reachable.sort((a,b)=>a-b).join()===expected.join(),"Hamiltonian exactly adjacency");
 }
 // Radial matrix element = b^{-(l+1)/2} b^{-l/2} b^{l+1} = sqrt(b)
 for(let k=0;k<L;k++){
  let edges=T.depth.reduce((s,d)=>s+(d===k+1),0),n0=T.depth.filter(d=>d===k).length,n1=T.depth.filter(d=>d===k+1).length;
  assert(Math.abs(edges/Math.sqrt(n0*n1)-Math.sqrt(b))<1e-12,"radial matrix");
 }
 micro.push({b,L,n,tests,edgeChecks});
}
function state(N,g,t){
 let re=new Float64Array(N),im=new Float64Array(N);
 for(let m=1;m<=N;m++){
  let k=Math.PI*m/(N+1),w=2*Math.sin(k)/(N+1),theta=2*g*t*Math.cos(k);
  let cr=w*Math.cos(theta),ci=-w*Math.sin(theta);
  for(let l=1;l<=N;l++){ let w=Math.sin(k*l);re[l-1]+=cr*w;im[l-1]+=ci*w; }
 }
 let p=Array.from(re,(x,i)=>x*x+im[i]*im[i]),norm=p.reduce((s,x)=>s+x,0);
 assert(Math.abs(norm-1)<1e-10,"normalization");
 let mean=p.reduce((s,x,i)=>s+i*x,0),second=p.reduce((s,x,i)=>s+i*i*x,0);
 // d <depth>/dt = 2g Im(conjugate(psi_{k+1}) psi_k)
 let current=0;
 for(let i=0;i<N-1;i++)current+=2*g*(re[i+1]*im[i]-im[i+1]*re[i]);
 // Evolution at -t is complex conjugate of same state.
 const echoR=re.reduce((s,x,i)=>s+x*x-im[i]*im[i],0),echoI=re.reduce((s,x,i)=>s+2*x*im[i],0);
 let echo=Math.hypot(echoR,echoI),helstrom=0.5*(1+Math.sqrt(Math.max(0,1-echo*echo)));
 return {p,norm,mean,second,current,echo,helstrom,re,im}
}
function limitCDF(y){if(y<=0)return 0;if(y>=1)return 1;return (2/Math.PI)*(Math.asin(y)-y*Math.sqrt(1-y*y));}
let walks=[];
for(let b of [1,2,3,4])for(let t of [4,10,20,40,80]){
 const N=1024,g=Math.sqrt(b),S=state(N,g,t),M=state(N,g,-t);
 let reversal=Math.max(...S.p.map((p,i)=>Math.abs(p-M.p[i])));
 assert(reversal<1e-12 && Math.abs(S.current+M.current)<1e-10,"time reversal");
 let norm=S.norm, r= Math.floor(g*t),tail=S.p.slice(r).reduce((s,x)=>s+x,0);
 let directTail=1-limitCDF(r/(2*g*t));
 let loss=.5,success=1-S.p.reduce((s,p,i)=>s+p*loss**i,0);
 let returnState=state(N,g,2*t);
 assert(Math.abs(S.echo**2-returnState.p[0])<1e-10,"echo");
 let fd=(state(N,g,t+1e-4).mean-state(N,g,t-1e-4).mean)/(2e-4);
 assert(Math.abs(fd-S.current)<1e-6,"current");
 let scaled=S.mean/(g*t);
 if(t>=40)assert(Math.abs(scaled-16/(3*Math.PI))<.05,"ballistic mean");
 walks.push({b,t,norm,depthMean:S.mean,scaled,depthMeanSquared:S.second,radialReturn:S.p[0],halfFrontDepth:r,tail,limitTail:directTail,fixedCellLogReadProbability:Math.log(tail)-r*Math.log(b),recordReadProbabilityAtHalfErasures:success,meanRedundantBits:S.mean*Math.log2(q),current:S.current,fdCurrent:fd,echo:S.echo,helstrom:S.helstrom,reversal});
}
const one=state(2,1,Math.PI/2),back=state(2,1,Math.PI);
assert(one.p[1]>1-1e-12 && back.p[0]>1-1e-12,"finite closed exact recurrence");
const result={micro,microCount:micro.reduce((s,x)=>s+x.tests,0),edgeChecks:micro.reduce((s,x)=>s+x.edgeChecks,0),walks,ballisticMeanCoefficient:16/(3*Math.PI),exactTwoCellCaptureReturn:[one.p,back.p]};
if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
