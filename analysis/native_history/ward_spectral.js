function wardSpectral(){
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),norm=a=>Math.sqrt(dot(a,a)),wrap=x=>Math.atan2(Math.sin(x),Math.cos(x)),rows=[];
 for(let [N,axes] of [[40,[1,4,13]],[364,[1,6,237]],[3280,[1,1096,2647]]])for(let mass of [1,.2,.05]){
 let p=Array.from({length:N},(_,k)=>axes.map(a=>wrap(2*Math.PI*k*a/N))),h=p.map(a=>[...a.map(Math.sin),mass+a.reduce((s,x)=>s+1-Math.cos(x),0)]),E=h.map(norm),u=h.map((a,i)=>a.map(x=>x/E[i])),qindex=p.map((a,k)=>({k,lambda:a.reduce((s,x)=>s+4*Math.sin(x/2)**2,0)})).slice(1).filter(x=>2*x.k!==N).sort((a,b)=>a.lambda-b.lambda).slice(0,4),maxVertex=0,maxStatic=0,maxDynamic=0,tests=[];
 for(let {k,lambda} of qindex){let q=p[k],d=q.map(x=>2*Math.sin(x/2)),dia=0,terms=[];
 for(let i=0;i<N;i++){let j=(i+k)%N,D=E[i]+E[j],v=[...p[i].map((x,r)=>d[r]*Math.cos(x+q[r]/2)),p[i].reduce((s,x,r)=>s+d[r]*Math.sin(x+q[r]/2),0)],a=u[i],b=u[j],M=dot(v,v)*(1+dot(a,b))-2*dot(a,v)*dot(b,v),rho=1-dot(a,b);maxVertex=Math.max(maxVertex,norm(v.map((x,r)=>x-h[j][r]+h[i][r])),Math.abs(M-D*D*rho));dia+=d.reduce((s,x,r)=>s+x*x*(u[i][r]*Math.sin(p[i][r])-u[i][3]*Math.cos(p[i][r])),0);terms.push({D,M,rho})}
 let threshold=Math.min(...terms.map(x=>x.D)),staticBubble=terms.reduce((s,x)=>s+x.M/x.D,0),err=Math.abs(dia-staticBubble)/N;maxStatic=Math.max(maxStatic,err);
 for(let frac of [.1,.5,.9]){let w=threshold*frac,chi=terms.reduce((s,x)=>s-x.D*x.rho/(x.D*x.D-w*w),0)/N,K=(dia-terms.reduce((s,x)=>s+x.M*x.D/(x.D*x.D-w*w),0))/N;maxDynamic=Math.max(maxDynamic,Math.abs(K-w*w*chi));}
 tests.push({k,lambda,threshold,staticFsum:dia/N,staticResidual:err})}
 if(maxVertex>1e-9||maxStatic>1e-9||maxDynamic>1e-9)throw Error("Ward spectral");
 rows.push({N,mass,maxVertex,maxStatic,maxDynamic,tests})}
 return {rows,note:"Exact free-fermion vertex Ward relation and spectral sum rule, real cosine link perturbation; frequency-dependent density/current longitudinal kernel identity below interband threshold. No interacting chiral claim."};
}
console.log(JSON.stringify(wardSpectral(),null,2));
