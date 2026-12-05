/* Standalone Node.js replay; no dependencies. */
function verify(){
 const M=(a,p)=>((a%p)+p)%p,ok=(a,s)=>{if(!a)throw Error(s)},hist=a=>a.reduce((h,x)=>(h[x]=(h[x]||0)+1,h),{});
 function singer(q,n){
  let m=n/2,F=q**n,N=(F-1)/(q-1),Q=q**(n-1),poly,seq;
  for(let c=1;c<F;c++){if(c%q===0)continue;let ds=Array.from({length:n},(_,i)=>Math.floor(c/q**i)%q);
   function step(x){let t=Math.floor(x/Q),y=x%Q;if(!t)return q*y;let z=0;for(let i=0;i<n;i++)z+=M((i?Math.floor(y/q**(i-1))%q:0)-t*ds[i],q)*q**i;return z}
   let a=[1],x=step(1);while(x!==1&&x!==0&&a.length<F-1){a.push(x);x=step(x)}if(a.length===F-1&&x===1){poly=c;seq=a;break}}
  ok(seq,"primitive");let log=new Int32Array(F);seq.forEach((x,i)=>log[x]=i);
  let U=new Set(Array.from({length:q**m-1},(_,i)=>log[i+1]%N)),a=[0,...Array.from({length:q},(_,i)=>log[q+M(-i,q)]%N)],axes=a.slice(1),root=new Set();
  for(let x of a)for(let y of a)if(x!==y)root.add(M(x-y,N));
  let overlaps=[],contact=[];for(let k=0;k<N;k++){let c=0;for(let x of U)if(U.has(M(x+k,N)))c++;overlaps.push(c);if(k&&c===(q**(m-1)-1)/(q-1))contact.push(k)}
  ok(root.size===q*(q+1)&&contact.length===root.size&&contact.every(x=>root.has(x)),"adjacency");
  let gap=Infinity,cubicGap=Infinity,gapMode=0;for(let k=1;k<N;k++){let g=contact.reduce((s,a)=>s+1-Math.cos(2*Math.PI*k*a/N),0),c=axes.reduce((s,a)=>s+4*Math.sin(Math.PI*k*a/N)**2,0);gap=Math.min(gap,g);if(c<cubicGap){cubicGap=c;gapMode=k}}
  let shortest=Infinity,relation=null;function rec(v){if(v.length===q){if(!v.some(Boolean))return;let w=Math.max(v.reduce((s,x)=>s+Math.max(0,x),0),v.reduce((s,x)=>s+Math.max(0,-x),0));if(w<shortest&&M(v.reduce((s,x,i)=>s+x*axes[i],0),N)===0){shortest=w;relation=v}return}for(let x=-2*n;x<=2*n;x++)rec([...v,x])}rec([]);ok(shortest>=n,"relation");
  const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],add=([a,b],[c,d])=>[a+c,b+d],conj=([a,b])=>[a,-b];let gauge=0,projector=0;
  for(let k=1;k<N;k++){let d=axes.map(a=>[Math.cos(2*Math.PI*k*a/N)-1,Math.sin(2*Math.PI*k*a/N)]),s=d.reduce((t,[a,b])=>t+a*a+b*b,0),C=d.map((a,i)=>d.map((b,j)=>add([i===j?s:0,0],mul([-a[0],-a[1]],conj(b)))));
   for(let i=0;i<q;i++){let v=[0,0];for(let j=0;j<q;j++)v=add(v,mul(C[i][j],d[j]));gauge=Math.max(gauge,Math.hypot(...v));for(let j=0;j<q;j++){let t=[0,0];for(let l=0;l<q;l++)t=add(t,mul(C[i][l],C[l][j]));projector=Math.max(projector,Math.hypot(t[0]-s*C[i][j][0],t[1]-s*C[i][j][1]))}}}
  let dirs=contact.filter(a=>a<M(-a,N)),w=dirs.map(()=>1),tau=.8,err=1,it=0;function resistance(w){let r=dirs.map(()=>0);for(let k=1;k<N;k++){let v=dirs.map(a=>2-2*Math.cos(2*Math.PI*k*a/N)),D=v.reduce((s,x,i)=>s+x*w[i],0);for(let j=0;j<r.length;j++)r[j]+=v[j]/(N*D)}return r}
  while(err>1e-13&&it<1000){let r=resistance(w),v=r.map(x=>1/(1+tau*x/2));err=Math.max(...v.map((x,i)=>Math.abs(x-w[i])));w=v;it++}let r=resistance(w),res=Math.max(...w.map((x,i)=>Math.abs(x-1+tau*x*r[i]/2)));ok(res<1e-11&&w.every(x=>x>=1-tau/2&&x<=1),"stable");
  return {q,n,N,poly,axes,contact,overlaps:hist(overlaps),shortest,relation,gap,cubicGap,gapMode,transverse:q-1,gauge,projector,stableWeights:w,res,iterations:it};
 }
 function small(){
  let L=[];for(let a=1;a<16;a++)for(let b=a+1;b<16;b++){let u=[a,b,a^b].sort((x,y)=>x-y);if(u[0]===a&&u[1]===b)L.push(u)}L.sort((a,b)=>a[0]-b[0]||a[1]-b[1]||a[2]-b[2]);
  let P=Array.from({length:15},(_,i)=>i+1),A=P.map(p=>L.map(u=>+u.includes(p))),G=P.map(p=>L.map(u=>+u.every(x=>((p&x).toString(2).replace(/0/g,"").length%2)===0))),N=35;
  function rank(a){a=a.map(v=>v.slice());let r=0;for(let j=0;j<a[0].length&&r<a.length;j++){let i=a.findIndex((v,k)=>k>=r&&v[j]);if(i<0)continue;[a[i],a[r]]=[a[r],a[i]];let c=a[r][j];a[r]=a[r].map(x=>M(x*c,3));for(let k=r+1;k<a.length;k++)if(a[k][j]){let d=a[k][j];a[k]=a[k].map((x,l)=>M(x-d*a[r][l],3))}r++}return r}
  const zero=()=>Array(N).fill(0),synd=z=>{let s=Array(15).fill(0);z.forEach((c,i)=>{if(c)for(let x of L[i])s[x-1]=(s[x-1]+c)%3});return s},wt=z=>z.filter(Boolean).length;
  let seen=new Map(),cyc=new Map(),count=0,coll=0;
  function scan(z){count++;let key=synd(z).join(""),v=seen.get(key)||[];for(let w of v){let a=z.map((x,i)=>M(x-w[i],3));ok(wt(a)===6,"distance");coll++;cyc.set(a.join(""),a);let b=a.map(x=>M(-x,3));cyc.set(b.join(""),b)}v.push(z.slice());seen.set(key,v)}
  function enumerate(start,rem,z){if(!rem){scan(z);return}for(let i=start;i<=N-rem;i++)for(let c=1;c<=2;c++){z[i]=c;enumerate(i+1,rem-1,z);z[i]=0}}
  for(let w=0;w<=3;w++)enumerate(0,w,zero());let r=rank(G),supports=new Map();for(let z of cyc.values()){ok(rank([...G,z])===r+1,"nonboundary");let s=z.flatMap((x,i)=>x?[i]:[]).join(",");supports.set(s,(supports.get(s)||0)+1)}ok(count===54811&&cyc.size===560&&supports.size===280&&[...supports.values()].every(x=>x===2),"support");
  // Separate signs even for disjoint pairs; lumpability verified exhaustively.
  const cls=z=>{let v=z.filter(Boolean),w=v.length;if(w>=3)return 6;if(w<2)return w;let E=wt(synd(z));return E<6?E-2:v[0]===v[1]?4:5};
  let patterns=Array(6).fill(null),reps=Array(6).fill(null),sizes=Array(6).fill(0),ener=[0,3,4,5,6,6];
  function lump(z){let k=cls(z);sizes[k]++;let c={};for(let i=0;i<N;i++)for(let a=1;a<=2;a++){let v=z.slice();v[i]=(v[i]+a)%3;let j=cls(v),E=wt(synd(v)),key=j+","+E;c[key]=(c[key]||0)+1}let s=JSON.stringify(Object.entries(c).sort());if(patterns[k]===null){patterns[k]=s;reps[k]=c}else ok(patterns[k]===s,"lump "+k)}
  lump(zero());for(let i=0;i<N;i++)for(let a=1;a<=2;a++){let z=zero();z[i]=a;lump(z);for(let j=i+1;j<N;j++)for(let b=1;b<=2;b++){z[j]=b;lump(z);z[j]=0}}
  function solve(A,b){A=A.map((r,i)=>[...r,b[i]]);for(let j=0;j<A.length;j++){let i=j;for(let k=j+1;k<A.length;k++)if(Math.abs(A[k][j])>Math.abs(A[i][j]))i=k;[A[i],A[j]]=[A[j],A[i]];let d=A[j][j];A[j]=A[j].map(x=>x/d);for(let k=0;k<A.length;k++)if(k!==j){let t=A[k][j];A[k]=A[k].map((x,l)=>x-t*A[j][l])}}return A.map(r=>r.at(-1))}
  let exit=[];for(let beta of [0,.5,1,1.5,2,3,4]){let Q=Array.from({length:6},()=>Array(6).fill(0));reps.forEach((c,i)=>{for(let [key,num] of Object.entries(c)){let [j,E]=key.split(",").map(Number);if(j===i)continue;let rate=num*Math.exp(-beta*Math.max(0,E-ener[i]));Q[i][i]+=rate;if(j<6)Q[i][j]-=rate}});exit.push([beta,solve(Q,Array(6).fill(1))[0]])}
  let z=zero(),priorPath=[[1,1],[19,2],[3,1],[24,2],[17,1],[6,2],[11,1],[0,2]],priorEnergy=[];for(let [i,c] of priorPath){z[i]=(z[i]+c)%3;priorEnergy.push(wt(synd(z)))}
  // Independent low-energy syndrome traversal; store physical lift and check boundary differences.
  let barriers=[];for(let bound of [3,4]){let q=[zero()],labels=new Map([[synd(q[0]).join(""),q[0]]]),parents=new Map(),edges=0,witness=null;outer:for(let u of q){let key=synd(u).join("");for(let i=0;i<N;i++)for(let c=1;c<=2;c++){let v=u.slice();v[i]=(v[i]+c)%3;let s=synd(v);if(wt(s)>bound)continue;edges++;let k=s.join("");if(labels.has(k)){let w=labels.get(k),d=v.map((x,i)=>M(x-w[i],3));if(wt(d)&&rank([...G,d])>r){function path(k){let p=[];while(parents.has(k)){let [k0,i,c]=parents.get(k);p.push([i,c]);k=k0}return p.reverse()}let path2=path(key).concat([[i,c]],path(k).reverse().map(([i,c])=>[i,3-c]));let e=zero(),energy=[];for(let [j,b] of path2){e[j]=(e[j]+b)%3;energy.push(wt(synd(e)))}ok(wt(synd(e))===0&&rank([...G,e])>r,"witness");witness={path:path2,energy,weight:wt(e)};break outer}}else{labels.set(k,v);parents.set(k,[key,i,c]);q.push(v)}}}barriers.push({bound,states:q.length,edges,witness})}
  ok(!barriers[0].witness&&barriers[1].witness,"barrier");
  return {count,coll,signedCycles:cyc.size,supports:supports.size,lumpSizes:sizes,lumpTransitions:reps,firstExit:exit,priorWitness:{valid:wt(synd(z))===0&&rank([...G,z])>r,energy:priorEnergy},barriers};
 }
 let result={orbits:[],small:small()};for(let q of [2,3])for(let n of [4,6,8])result.orbits.push(singer(q,n));return result;
}
console.log(JSON.stringify(verify(),null,2));
