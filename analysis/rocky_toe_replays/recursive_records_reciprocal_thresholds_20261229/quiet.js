// Node, exact triangular graph construction and finite output-tail quantum evolution.
function graph(L,R,J=1,K=2){
 const a=[],idx=new Map();for(let n=0;n<=L;n++)for(let k=0;k<=n;k++){idx.set(k+','+(n-k),a.length);a.push([k,n-k])}
 const core=a.length,boundary=[],N=core+(L+1)*R,adj=Array.from({length:N},()=>[]);
 function edge(i,j,w){adj[i].push([j,w]);adj[j].push([i,w])}
 for(let i=0;i<core;i++){let [l,r]=a[i];if(l+r<L){edge(i,idx.get(l+1+','+r),J);edge(i,idx.get(l+','+(r+1)),J)}
 else{boundary.push(i);let p=core+l*R;edge(i,p,J);for(let t=1;t<R;t++)edge(p+t-1,p+t,K)}}
 if(boundary.length!==L+1||adj.some(r=>r.reduce((s,[,w])=>s+w,0)>2*K+1e-12))throw Error('degree');
 return {adj,N,core}
}
function simulate(L,R,T=50,dt=.1){
 const {adj,N,core}=graph(L,R);
 let r=new Float64Array(N),i=new Float64Array(N);r[0]=1;
 let rr=new Float64Array(N),ii=new Float64Array(N),ar=new Float64Array(N),ai=new Float64Array(N),out=[];
 for(let step=1;step<=Math.round(T/dt);step++){
   rr.set(r);ii.set(i);
   for(let k=1;k<=13;k++){
     const d=dt/k;
     for(let x=0;x<N;x++){
       let u=0,v=0;for(let [y,w] of adj[x]){u+=w*ii[y];v-=w*rr[y]}
       ar[x]=d*u;ai[x]=d*v;r[x]+=ar[x];i[x]+=ai[x];
     }
     [rr,ar]=[ar,rr];[ii,ai]=[ai,ii];
   }
   if(step%50===0){let n=0,c=0;for(let x=0;x<N;x++){let p=r[x]**2+i[x]**2;n+=p;if(x<core)c+=p}
     if(Math.abs(n-1)>1e-9)throw Error('norm');out.push([step*dt,c]);}
 }
 return out
}
for(let L of [2,4,8,16,32]){
 const out=simulate(L,360);
 console.log('L',L,'core probabilities t=5,10,...,50',out.map(x=>x[1]));
}

