// Exact streaming graph emitter, gauge-conserving matter clock and holomorphic spurion constraints.
const mod=x=>(x%3+3)%3, assert=(b,m)=>{if(!b)throw Error(m)},key=a=>a.join(''),V=n=>Array.from({length:3**n},(_,i)=>Array.from({length:n},(_,j)=>Math.floor(i/3**j)%3)),dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0));
function emitter(){
 const n=20,A=Array.from({length:n},()=>Array(n).fill(0));
 const add=(i,j,c)=>{A[i][j]=A[j][i]=mod(A[i][j]+c)};
 for(let b=0;b<4;b++)for(let i=0;i<5;i++)add(5*b+i,5*b+(i+1)%5,b<2?-1:1);
 for(let i of [...Array(5).keys(),...Array.from({length:5},(_,i)=>10+i)])for(let j of [...Array.from({length:5},(_,i)=>5+i),...Array.from({length:5},(_,i)=>15+i)])add(i,j,-(i<10?-1:1)*(j<10?-1:1));
 const order=[...Array(5).keys(),...Array.from({length:5},(_,i)=>10+i),...Array.from({length:5},(_,i)=>5+i),...Array.from({length:5},(_,i)=>15+i)];
 // verify original encoded amplitude from two-logical-qutrit sum vs graph phase, all roots represented exactly.
 let phaseChecks=0;
 for(let seed=0;seed<729;seed++){
  let x=Array.from({length:n},(_,i)=>mod(Math.floor(seed/3**(i%6))+i*i+seed*(i%4))),u=0,v=0,local=0,graph=0;
  for(let i=0;i<n;i++){if(i<5)u-=x[i];else if(i<10)v-=x[i];else if(i<15)u+=x[i];else v+=x[i];for(let j=i+1;j<n;j++)graph+=A[i][j]*x[i]*x[j]}
  for(let b=0;b<4;b++)for(let i=0;i<5;i++)local+=(b<2?-1:1)*x[5*b+i]*x[5*b+(i+1)%5];
  let counts=[0,0,0];for(let a=0;a<3;a++)for(let b=0;b<3;b++)counts[mod(a*b+a*u+b*v+local-graph)]++;
  assert(counts.join()==='5,2,2','logical Fourier graph identity');phaseChecks++;
 }
 function span(rows,len){let S=[Array(len).fill(0)],B=[];for(const r of rows){if(S.some(x=>key(x)===key(r)))continue;B.push(r);S=[...S,...S.map(x=>x.map((a,i)=>mod(a+r[i]))),...S.map(x=>x.map((a,i)=>mod(a+2*r[i])))];}return {S,B}}
 let cuts=[];
 for(let k=0;k<=n;k++){
  let past=order.slice(0,k),future=order.slice(k),rows=past.map(i=>future.map(j=>A[i][j])),{S,B}=span(rows,future.length);
  const labels=V(B.length),by=new Map();
  for(const c of labels){const a=future.map((_,i)=>dot(c,B.map(b=>b[i])));by.set(key(a),c)}
  cuts.push({past,future,S,B,labels,by})
 }
 let isoChecks=0,phasePaths=0,transitions=0,steps=[],faults=[];
 for(let k=0;k<n;k++){
  const a=cuts[k],b=cuts[k+1],j=order[k],row=b.future.map(l=>A[j][l]),maps=[];
  for(const c of a.labels){const h=a.future.map((_,i)=>dot(c,a.B.map(r=>r[i]))),m=[];
   for(let x=0;x<3;x++){const hp=h.slice(1).map((u,i)=>mod(u+x*row[i])),cp=b.by.get(key(hp));assert(cp!==undefined,'next span');m.push({x,next:cp,phase:mod(x*h[0])});transitions++}maps.push(m)
  }
  // Gram entries sums of cube roots: diagonal3; off-diagonal zero iff equal counts for all roots.
  for(let i=0;i<maps.length;i++)for(let j=0;j<maps.length;j++){
   let cnt=[0,0,0];for(let x=0;x<3;x++)if(key(maps[i][x].next)===key(maps[j][x].next))cnt[mod(maps[i][x].phase-maps[j][x].phase)]++;
   assert(i===j?cnt.join()==='3,0,0':cnt[0]===cnt[1]&&cnt[1]===cnt[2],'isometry');isoChecks++
  }
  steps.push({vertex:j,inputRank:a.B.length,outputRank:b.B.length,inputBasis:a.B,outputBasis:b.B,maps})
 }
 for(let seed=0;seed<729;seed++){let x=Array.from({length:n},(_,i)=>mod(Math.floor(seed/3**(i%6))+seed*i+i)),c=[],phase=0,expected=0;
  for(let k=0;k<n;k++){let s=steps[k],idx=cuts[k].labels.findIndex(a=>key(a)===key(c)),m=s.maps[idx][x[s.vertex]];c=m.next;phase+=m.phase}
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)expected+=A[i][j]*x[i]*x[j];assert(c.length===0&&mod(phase-expected)===0,'stream path');phasePaths++
 }
 // Memory Pauli faults: X yields future Z pattern (basis vector); Z yields past Z pattern
 // from dual coordinate map. Check each combined one-memory-qutrit Pauli against block code.
 const hist={};
 for(let k=1;k<n;k++){
  const c=cuts[k];for(let j=0;j<c.B.length;j++)for(const [x,z] of V(2).filter(a=>a.some(Boolean))){
   let err=Array(n).fill(0);for(let l=0;l<c.future.length;l++)err[c.future[l]]=mod(x*c.B[j][l]);
   for(let l=0;l<c.past.length;l++){let i=c.past[l],coeff=c.by.get(key(c.future.map(h=>A[i][h])));err[i]=mod(z*coeff[j])}
   const weight=err.filter(Boolean).length,undetected=Array.from({length:4},(_,b)=>err.slice(5*b,5*b+5)).every(a=>a.every(x=>x===a[0]));
   let tag=undetected?'undetectedLogical':'detected';hist[tag]=(hist[tag]||0)+1;
   faults.push({cut:k,memory:j,x,z,weight,undetected,error:err})
  }
 }
 return {adjacency:A,order,steps,phaseChecks,phasePaths,isoChecks,transitions,peak:Math.max(...cuts.map(c=>c.B.length)),faultHistogram:hist,maxFaultWeight:Math.max(...faults.map(f=>f.weight)),faults}
}
function gauge(){
 // W33 incidence graph, exact decomposition into four matchings.
 const norm=v=>{let t=v.find(Boolean);return key(v.map(x=>mod(x*t)))};
 const P=[...new Set(V(4).filter(v=>v.some(Boolean)).map(norm))].sort().map(s=>s.split('').map(Number)),L=new Map();
 for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){let a=P[i],b=P[j];if(mod(a[0]*b[1]-a[1]*b[0]+a[2]*b[3]-a[3]*b[2]))continue;let l=[...new Set(V(2).filter(v=>v.some(Boolean)).map(([x,y])=>norm(a.map((z,k)=>mod(x*z+y*b[k])))))].sort().map(s=>P.findIndex(p=>key(p)===s));L.set(key(l),l)}
 const ls=[...L.values()],E=[];for(let i=0;i<40;i++)for(let j=0;j<40;j++)if(ls[j].includes(i))E.push([i,j+40]);
 assert(E.length===160,'edges');
 let remaining=E.map((_,i)=>i),matchings=[];
 for(let k=0;k<4;k++){
  const M=Array(80).fill(-1),adj=Array.from({length:40},()=>[]);for(let e of remaining)adj[E[e][0]].push(e);
  function aug(a,seen){for(let e of adj[a]){let b=E[e][1];if(seen.has(b))continue;seen.add(b);if(M[b]<0||aug(E[M[b]][0],seen)){M[b]=e;return true}}return false}
  for(let a=0;a<40;a++)assert(aug(a,new Set()),'matching');
  const m=M.slice(40);assert(m.length===40&&new Set(m.map(e=>E[e][0])).size===40,'cover');matchings.push(m);remaining=remaining.filter(e=>!m.includes(e));
 }
 assert(!remaining.length,'partition');
 // Gauss on directed edge: B E = charge minus fixed static source. Test all local 3x3 states on every edge.
 let checks=0;for(let e=0;e<E.length;e++)for(let f of [-1,0,1])for(let side of [0,1]){
  const [a,b]=E[e],D=Array(80).fill(0);D[a]=-f-(side===0?1:0);D[b]=f-(side===1?1:0);
  let fp=mod(f+(side===0?1:-1)+1)-1,Dp=Array(80).fill(0);Dp[a]=-fp-(side===1?1:0);Dp[b]=fp-(side===0?1:0);
  assert(D.every((x,i)=>mod(x-Dp[i])===0),'mod Gauss');
  if(Math.abs(f+(side===0?1:-1))<=1)assert(D.every((x,i)=>x===Dp[i]),'integer Gauss');checks++
 }
 // On square, all physical states with one charge and fixed opposite charge at0.
 const edges=[[0,1],[1,2],[2,3],[3,0]],states=[];
 function G(pos,f){let g=Array(4).fill(0);edges.forEach(([a,b],e)=>{g[a]-=f[e];g[b]+=f[e]});g[pos]--;g[0]++;return g}
 for(let pos=0;pos<4;pos++)for(let f of V(4))if(G(pos,f).every(x=>mod(x)===0))states.push({pos,f});assert(states.length===12,'square dimension');
 const ix=new Map(states.map((s,i)=>[s.pos+':'+key(s.f),i]));
 const zeros=()=>Array(states.length).fill(0),state0=ix.get('0:0000');
 function run(r,dt,n,open=false){
  let re=zeros(),im=zeros();re[state0]=1;
  const rot=(i,j,a)=>{let c=Math.cos(a),s=Math.sin(a),x=re[i],y=im[i],u=re[j],v=im[j];re[i]=c*x+s*v;im[i]=c*y-s*u;re[j]=c*u+s*y;im[j]=c*v-s*x};
  const hop=(e,a)=>{let [u,v]=edges[e];for(let i=0;i<states.length;i++){let s=states[i];if(s.pos!==u)continue;let f=s.f.slice();f[e]=mod(f[e]+1);if(open&&s.f[e]===1)continue;let j=ix.get(v+':'+key(f));rot(i,j,a)}};
  // Exact cyclic plaquette shift: exp[-i a (S+S^dag)] with S^3=I.
  const plaquette=a=>{let rr=zeros(),ii=zeros(),coef=[[ (Math.cos(2*a)+2*Math.cos(a))/3,(-Math.sin(2*a)+2*Math.sin(a))/3],[(Math.cos(2*a)-Math.cos(a))/3,(-Math.sin(2*a)-Math.sin(a))/3]];
   for(let i=0;i<states.length;i++)for(let k=0;k<3;k++){let st=states[i],j=ix.get(st.pos+':'+key(st.f.map(x=>mod(x+k)))),[c,s]=coef[+(k!==0)];rr[j]+=c*re[i]-s*im[i];ii[j]+=s*re[i]+c*im[i]}re=rr;im=ii};
  const electric=a=>{for(let i=0;i<states.length;i++){let f=states[i].f.map(x=>x===2?-1:x),phi=a*r*f.reduce((s,x)=>s+x*x,0)/2,c=Math.cos(phi),s=Math.sin(phi),x=re[i],y=im[i];re[i]=c*x+s*y;im[i]=c*y-s*x}};
  const step=d=>{electric(d/2);plaquette(-d/(4*r));for(let e=0;e<4;e++)hop(e,d/2);for(let e=3;e>=0;e--)hop(e,d/2);plaquette(-d/(4*r));electric(d/2)};
  for(let i=0;i<n;i++)step(dt);
  let probs=Array(4).fill(0),norm=0;for(let i=0;i<states.length;i++){let p=re[i]**2+im[i]**2;norm+=p;probs[states[i].pos]+=p}
  for(let i=0;i<n;i++)step(-dt);let returnF=re[state0]**2+im[state0]**2;
  assert(Math.abs(norm-1)<1e-11&&Math.abs(returnF-1)<1e-11,'reversible');
  return {r,dt,n,norm,probs,returnF}
 }
 return {nativeEdges:E,matchings,gaussChecks:checks,squarePhysicalDimension:states.length,rows:[.05,.2,1,4].map(r=>run(r,.05,40)),scope:'Z3 dynamic matter and flux; open integer link pair gates also preserve U1 but full square simulation cyclic'}
}
function spurion(){
 // a=(1,-1,0), b=(0,1,-1); cubic coefficient charge sum minus field charges.
 const wanted={A:[1,-1,0],B:[0,1,-1],C:[1,0,-1],D:[1,1,-2]},found={};
 for(const [name,q] of Object.entries(wanted)){let arr=[];for(let i=0;i<=12;i++)for(let j=0;j<=12;j++)if([i,-i+j,-j].every((x,k)=>x===q[k]))arr.push([i,j]);assert(arr.length===1,'unique weight');found[name]=arr[0]}
 const degree=found.D;assert(degree.join()==='1,2'&&found.A[0]+2*found.B[0]===1&&found.A[1]+2*found.B[1]===2,'kappa');
 return {weights:found,kappaBidegree:degree,rawCoefficientDimension:8*36,yonedaIdealDimensionUpper:2*8,quotientDimensionLower:8*36-16,scope:'equivariant holomorphic expansion on two-arrow branch with neutral moduli fixed; actual cubic coefficient not evaluated'}
}
function main(){return {emitter:emitter(),gauge:gauge(),spurion:spurion()}}

console.log(JSON.stringify(main(),null,2));
