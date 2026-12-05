function gauge(){
 const ok=(x,s)=>{if(!x)throw Error(s)},add=(a,b)=>a.map((x,i)=>x+b[i]),scale=(a,k)=>a.map(x=>k*x),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),norm=a=>Math.hypot(...a),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
 const mul=(a,b)=>[a[0]*b[0]-dot(a.slice(1),b.slice(1)),...add(add(scale(b.slice(1),a[0]),scale(a.slice(1),b[0])),cross(a.slice(1),b.slice(1)))],inv=a=>[a[0],...scale(a.slice(1),-1)],exp=a=>{let n=norm(a);return [Math.cos(n),...scale(a,n?Math.sin(n)/n:1)]},adj=(u,e)=>mul(mul(u,[0,...e]),inv(u)).slice(1),I=[1,0,0,0];
 const n=3,N=n**3,shift=(x,i)=>{let p=n**i,v=Math.floor(x/p)%n;return x+(v===n-1?1-n:1)*p},links=3*N,plaquettes=[];
 for(let x=0;x<N;x++)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)plaquettes.push([[3*x+i,1],[3*shift(x,i)+j,1],[3*shift(x,j)+i,-1],[3*x+j,-1]]);
 let seed=4321;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296-.5},U=Array.from({length:links},()=>exp(Array.from({length:3},()=>.65*rand()))),E=Array.from({length:links},()=>[0,0,0]);
 const loop=(u,p)=>p.map(([l,s])=>s===1?u[l]:inv(u[l])),prod=a=>a.reduce(mul,I);
 function grad(u){let g=Array.from({length:links},()=>[0,0,0]);for(let p of plaquettes){let f=loop(u,p);for(let j=0;j<4;j++){let [l,s]=p[j],k=s===1?j:(j+1)%4;let q=prod(f.slice(k).concat(f.slice(0,k)));g[l]=add(g[l],scale(q.slice(1),s))}}return g}
 function gauss(u,e){let g=Array.from({length:N},()=>[0,0,0]);for(let x=0;x<N;x++)for(let i=0;i<3;i++){let l=3*x+i,y=shift(x,i);g[x]=add(g[x],e[l]);g[y]=add(g[y],scale(adj(inv(u[l]),e[l]),-1))}return Math.max(...g.map(norm))}
 const energy=(u,e)=>e.reduce((s,v)=>s+dot(v,v)/2,0)+plaquettes.reduce((s,p)=>s+1-prod(loop(u,p))[0],0);
 function step(u,e,h){let g=grad(u);e=e.map((v,i)=>add(v,scale(g[i],-h/2)));u=u.map((v,i)=>mul(exp(scale(e[i],h)),v));g=grad(u);e=e.map((v,i)=>add(v,scale(g[i],-h/2)));return [u,e]}
 let runs=[];for(let h of [.1,.05,.025]){let u=U,e=E,H=energy(u,e),maxE=0,maxG=0,maxUnit=0,steps=Math.round(10/h);for(let j=0;j<steps;j++){[u,e]=step(u,e,h);maxE=Math.max(maxE,Math.abs(energy(u,e)-H)/H);maxG=Math.max(maxG,gauss(u,e));maxUnit=Math.max(maxUnit,...u.map(v=>Math.abs(norm(v)-1)))}for(let j=0;j<steps;j++)[u,e]=step(u,e,-h);let rev=Math.max(...u.map((v,i)=>norm(add(v,scale(U[i],-1)))),...e.map((v,i)=>norm(add(v,scale(E[i],-1)))));runs.push({h,steps,maxRelativeEnergyDrift:maxE,maxGaussResidual:maxG,maxUnitResidual:maxUnit,reversalResidual:rev})}
 ok(runs.every(r=>r.maxGaussResidual<1e-10&&r.reversalResidual<1e-9),"gauge");
 // Gauge covariance under independently selected vertex rotations.
 let T=Array.from({length:N},()=>exp(Array.from({length:3},()=>rand()))),transform=(u,e)=>[u.map((v,l)=>mul(mul(T[Math.floor(l/3)],v),inv(T[shift(Math.floor(l/3),l%3)]))),e.map((v,l)=>adj(T[Math.floor(l/3)],v))];
 let [u,e]=step(U,E,.1),[ug,eg]=transform(U,E),[v,w]=step(ug,eg,.1),[tu,te]=transform(u,e),cov=Math.max(...v.map((a,i)=>norm(add(a,scale(tu[i],-1)))),...w.map((a,i)=>norm(add(a,scale(te[i],-1)))));
 // Six cube faces via adjacent swaps of three path directions, exact nonabelian closure.
 const paths=["012","102","120","210","201","021"],path=p=>{let x=0,acc=I;for(let s of p){let i=+s;acc=mul(acc,U[3*x+i]);x=shift(x,i)}return acc};
 let H=paths.map((p,i)=>mul(path(p),inv(path(paths[(i+1)%6])))),closure=norm(add(prod(H),scale(I,-1))),shuffled=norm(add(prod([H[0],H[2],H[1],...H.slice(3)]),scale(I,-1)));
 ok(closure<1e-12&&cov<1e-12,"covariance");
 // Abelian linear oscillator modes of staggered update.
 let maxwell=[];for(let h of [.2,.4,.55,.6]){let unstable=0,err=0,minInvariant=Infinity;for(let a=0;a<16;a++)for(let b=0;b<16;b++)for(let c=0;c<16;c++){let s=2*Math.hypot(...[a,b,c].map(x=>Math.sin(Math.PI*x/16))),z=h*s;if(z>2)unstable++;minInvariant=Math.min(minInvariant,1-z/2);let e=.7,B=-.4,q=e*e+B*B+z*e*B;let ep=e+z*B,bp=B-z*ep;err=Math.max(err,Math.abs(ep*ep+bp*bp+z*ep*bp-q))}maxwell.push({h,unstableModes:unstable,minInvariantEigenvalue:minInvariant,maxEnergyIdentityResidual:err})}
 return {lattice:{vertices:N,links,plaquettes:plaquettes.length,runs,covarianceResidual:cov},cube:{closure,shuffledResidual:shuffled,faceQuaternions:H},maxwell};
}
console.log(JSON.stringify(gauge(),null,2));
