console.log(JSON.stringify((()=>{
const nrm=x=>Math.hypot(...x);
function eig(A){
 let n=A.length,V=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
 for(let it=0;it<60;it++){
 let worst=0;
 for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){
 const apq=A[p][q];worst=Math.max(worst,Math.abs(apq));if(Math.abs(apq)<1e-13)continue;
 const theta=.5*Math.atan2(2*apq,A[q][q]-A[p][p]),c=Math.cos(theta),s=Math.sin(theta);
 const app=A[p][p],aqq=A[q][q];
 A[p][p]=c*c*app+s*s*aqq-2*s*c*apq;A[q][q]=s*s*app+c*c*aqq+2*s*c*apq;A[p][q]=A[q][p]=0;
 for(let k=0;k<n;k++){if(k!==p&&k!==q){const a=A[k][p],b=A[k][q];A[k][p]=A[p][k]=c*a-s*b;A[k][q]=A[q][k]=s*a+c*b;}
 const a=V[k][p],b=V[k][q];V[k][p]=c*a-s*b;V[k][q]=s*a+c*b;}
 }
 if(worst<1e-12)return A.map((r,j)=>({v:r[j],u:V.map(k=>k[j])})).sort((a,b)=>a.v-b.v);
 }throw Error('Jacobi');
}
const mod=x=>(x%3+3)%3, dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
function ladder(shape,U,J=.4,K=.65){
 const [nx,ny,nz]=shape,V=nx*ny*nz, lin=(x,y,z)=>x+nx*(y+ny*z);
 const coords=Array.from({length:V},(_,i)=>[i%nx,Math.floor(i/nx)%ny,Math.floor(i/(nx*ny))]);
 let E=[],edges=new Map,P=[];
 for(let i=0;i<V;i++)for(let d=0;d<3;d++)if(coords[i][d]+1<shape[d]){
   let q=coords[i].slice();q[d]++;let j=lin(...q);edges.set(i+':'+d,E.length);E.push([i,j,d]);
 }
 for(let i=0;i<V;i++)for(let d=0;d<3;d++)for(let e=d+1;e<3;e++)if(coords[i][d]+1<shape[d]&&coords[i][e]+1<shape[e]){
   let a=coords[i].slice(),b=coords[i].slice();a[d]++;b[e]++;
   P.push({d,e,edges:[[edges.get(i+':'+d),1],[edges.get(lin(...a)+':'+e),1],[edges.get(lin(...b)+':'+d),-1],[edges.get(i+':'+e),-1]]});
 }
 const adj=Array.from({length:V},()=>[]);
 E.forEach(([i,j],e)=>{adj[i].push([j,e,1]);adj[j].push([i,e,-1]);});
 const refs=Array(V),tree=new Set(),q=[0];refs[0]=Array(E.length).fill(0);
 for(let i of q)for(let [j,e,d] of adj[i])if(!refs[j]){
   refs[j]=refs[i].slice();refs[j][e]-=d;tree.add(e);q.push(j);
 }
 const chords=E.map((_,i)=>i).filter(i=>!tree.has(i)),r=chords.length,R=3**r,N=R*V,ps=chords.map((_,i)=>3**i);
 const cycles=chords.map(e=>{const [u,v]=E[e],a=refs[v].map((x,j)=>x-refs[u][j]);a[e]++;return a;});
 const digit=(m,i)=>Math.floor(m/ps[i])%3,add=(m,ds)=>m+ds.reduce((s,[i,d])=>s+ps[i]*(mod(digit(m,i)+d)-digit(m,i)),0);
 const pd=P.map(p=>p.edges.filter(([e])=>chords.includes(e)).map(([e,d])=>[chords.indexOf(e),d]));
 const ix=(x,m)=>x*R+m,rows=Array.from({length:N},()=>[]),obs=Array.from({length:N},()=>[]);
 let edgesChecked=0;
 for(let x=0;x<V;x++)for(let m=0;m<R;m++){
  let i=ix(x,m),f=refs[x].map((z,e)=>mod(cycles.reduce((s,a,j)=>s+a[e]*digit(m,j),z)));
  const g=Array(V).fill(0);g[0]++;g[x]--;E.forEach(([a,b],j)=>{g[a]+=f[j];g[b]-=f[j];});
  if(g.some(y=>mod(y)))throw Error('Gauss');
  rows[i].push([i,U*f.filter(Boolean).length/2]);
  for(let [y,e,d] of adj[x]){
    let pos=chords.indexOf(e),j=ix(y,pos<0?m:add(m,[[pos,-d]]));
    const mid=mod(2*(f[e]+mod(f[e]-d)));
    rows[i].push([j,-J*(mid===1?1/3:1)]);edgesChecked++;
  }
  for(let p=0;p<P.length;p++)for(let d of [1,-1]){
    let j=ix(x,add(m,pd[p].map(([a,b])=>[a,b*d]))); rows[i].push([j,-K/2]);
    if(P[p].d===0&&P[p].e===1)obs[i].push([j,d/2]);
  }
 }
 for(let i=0;i<N;i++)for(let [j,w] of rows[i])if(!rows[j].some(a=>a[0]===i&&a[1]===w))throw Error('Hermiticity');
 const app=(M,v)=>M.map(r=>r.reduce((s,[j,a])=>s+a*v[j],0));
 function lan(app,seed,M){
  let v=seed.map(x=>x/nrm(seed)),u=null,b=0,beta=[],alpha=[],Q=[];
  for(let i=0;i<M;i++){
   Q.push(v);let w=app(v).map((x,k)=>x-b*(u?.[k]??0)),a=dot(w,v);
   alpha.push(a);w=w.map((x,k)=>x-a*v[k]);
   for(let rep=0;rep<2;rep++)for(let z of Q){let d=dot(w,z);for(let k=0;k<w.length;k++)w[k]-=d*z[k];}
   b=nrm(w);if(b<1e-12)break;
   beta.push(b);u=v;v=w.map(x=>x/b);
  }
  let T=alpha.map((a,i)=>alpha.map((_,j)=>i===j?a:Math.abs(i-j)===1?beta[Math.min(i,j)]:0));
  const es=eig(T);return {e:es,Q,b};
 }
 let l=lan(v=>app(rows,v),Array(N).fill(1),100);
 let g=l.e[0],v=Array(N).fill(0);l.Q.forEach((a,i)=>a.forEach((x,j)=>v[j]+=x*g.u[i]));
 let residual=nrm(app(rows,v).map((x,i)=>x-g.v*v[i]));
 let phi=app(obs,v),w=nrm(phi),probe=lan(v=>app(rows,v),phi,110);
 let poles=probe.e.map(a=>({gap:a.v-g.v,w:w*w*a.u[0]**2,residual:probe.b*Math.abs(a.u.at(-1))}));
 let p=poles.reduce((u,v)=>u.w>v.w?u:v), low=poles.filter(a=>a.gap<1).reduce((s,x)=>s+x.w,0);
 let sum=poles.reduce((s,x)=>s+x.w,0),mom=poles.reduce((s,x)=>s+x.w*x.gap,0),target=dot(phi,app(rows,phi))-g.v*w*w;
 if(Math.abs(sum-w*w)>1e-8||Math.abs(mom-target)>1e-8)throw Error('sum rule');
 const B=Math.max(...rows.map(r=>r.reduce((s,[j,w])=>s+Math.abs(w),0)))-g.v;
 let f=phi.slice(),filterUpper=sum,degree=0;
 for(let i=1;i<=150;i++){
   let Hu=app(rows,f);f=f.map((x,j)=>x-(Hu[j]-g.v*x)/B);
   const ub=dot(f,f)/(1-1/B)**(2*i);
   if(ub<filterUpper){filterUpper=ub;degree=2*i;}
 }
 if(low>filterUpper+1e-8)throw Error('polynomial window upper');
 return {shape,U,J,K,N,P:P.length,edgesChecked,E0:g.v,residual,total:sum,mom,low,filterUpper,degree,dominant:p};
}
return [[2,2,1],[3,3,1],[2,2,2]].flatMap(s=>[.35,2].map(U=>ladder(s,U)));
})(),null,2));
