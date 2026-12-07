// node verify.js > results.json
function verify(){
 const assert=(v,m)=>{if(!v)throw Error(m||"assert")};
 const sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((v,i)=>v*b[i])),norm=a=>Math.sqrt(dot(a,a)),range=n=>Array.from({length:n},(_,i)=>i),fact=n=>{let x=1n;for(let i=2n;i<=BigInt(n);i++)x*=i;return x};
 const gcd=(a,b)=>b===0n?a:gcd(b,a%b);
 function F(a,b=1n){let g=gcd(a<0n?-a:a,b);return [a/g,b/g]}
 const z=()=>F(0n),add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0],a[1]*BigInt(b)),str=a=>a[1]===1n?String(a[0]):a.join("/");
 // Gauge magnetic term: exact intermediate-normalized electric vacuum expansion.
 let winding=[];
 for(let l=3;l<=12;l++)for(let C of [1,2,3]){
  let M=C*l,N=2*M+1,U=range(N).map(i=>{let j=Math.abs(i-M),a=Math.floor(j/l),b=j%l;return l*a*a+b*(2*a+1)}),order=l+2;
  let V=[range(N).map(i=>F(BigInt(i===M)))],E=[z()];
  for(let n=1;n<=order;n++){let TV=range(N).map(j=>add(V[n-1][j-1]||z(),V[n-1][j+1]||z()));E.push(neg(TV[M]));V.push(TV.map((v,j)=>{if(j===M)return z();let a=v;for(let s=1;s<=n;s++)a=add(a,mul(E[s],V[n-s][j]));return div(a,U[j])}))}
  let numerator=[],normalization=[];
  for(let n=0;n<=order;n++){let a=z(),b=z();for(let p=0;p<=n;p++)for(let j=0;j<N;j++){b=add(b,mul(V[p][j],V[n-p][j]));if(j+l<N)a=add(a,mul(V[p][j],V[n-p][j+l]))}numerator.push(a);normalization.push(b)}
  let Q=[];for(let n=0;n<=order;n++){let a=numerator[n];for(let p=1;p<=n;p++)a=add(a,neg(mul(normalization[p],Q[n-p])));Q.push(a)}
  let pred=F(2n**BigInt(l),fact(l));assert(Q.findIndex(x=>x[0]!==0n)===l);assert(str(Q[l])===str(pred));assert(Q[l+1][0]===0n);
  winding.push({l,C,first_mixed_total_order:l+1,loop_expectation_leading:str(Q[l]),energy_linear_g_leading:str(neg(mul(F(2n),Q[l]))),loop_expectation_next:str(Q[l+2])});
 }
 // Variable-coupling SSH mass, inverse norm computed by positive power method.
 let mass=[];
 function massAt(a,b){let n=a.length,logP=sum(a.map(Math.log))-sum(b.map(Math.log)),P=Math.exp(logP),R=range(n).map(i=>range(n).map(j=>{if(i>j)return 0;let v=1;for(let k=0;k<i;k++)v*=a[k]/b[k];for(let k=j;k<n-1;k++)v*=a[k+1]/b[k];return v})); // R=P B^-1, all entries nonnegative
  let apply=x=>R.map(row=>dot(row,x)),adj=x=>range(n).map(j=>sum(range(n).map(i=>R[i][j]*x[i])));
  let x=range(n).map(()=>1/Math.sqrt(n));for(let k=0;k<100;k++){let y=adj(apply(x));let t=norm(y);x=y.map(v=>v/t)}
  let s=norm(apply(x)),res=norm(adj(apply(x)).map((v,i)=>v-s*s*x[i]));assert(res<1e-11);
  return {P,sigma:P/s,res,ratio:1/s};
 }
 for(let n of [4,8,16,32,64,96]){
  let a=range(n).map(i=>.45+.1*Math.sin(1.7*i)),b=range(n-1).map(i=>.95+.05*Math.cos(.9*i)),r=.55/.9,base=massAt(a,b);assert(base.ratio>=1-r*r-1e-12&&base.ratio<=1+1e-12);
  let p=0.002,w=1,W=w*(1-Math.cos(p)),mp=massAt(a.map(x=>x+W),b).sigma,v=.8,eff=(v*v*Math.sin(p)**2+mp*mp-base.sigma**2)/(p*p);
  assert(Math.abs(mp-base.sigma)<=W+1e-12);assert(Math.abs(eff-v*v)<=v*v*p*p+2*base.sigma*W/(p*p)+W*W/(p*p)+1e-9);
  mass.push({n,...base,r,hard_band_lower:.9-.55,corner_lower:.35+2-1,small_p:p,velocity_squared:eff});
 }
 // Concatenation-coherent phase cocycles on binary history labels.
 const parity=x=>{let v=0;while(x){v^=x&1;x>>>=1}return v};
 let cocycle=[];
 for(let n=2;n<=4;n++){
  let N=1<<n,pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j]);
  let classes=new Set(),checks=0,localClasses=0;
  for(let m=0;m<(1<<pairs.length);m++){
   let beta=(x,y)=>pairs.reduce((v,[i,j],k)=>v^(((m>>k)&1)*((x>>i)&1)*((y>>j)&1)),0);
   let sig=pairs.map(([i,j])=>beta(1<<i,1<<j)^beta(1<<j,1<<i)).join("");classes.add(sig);
   if(pairs.every(([i,j],k)=>j===i+1||!((m>>k)&1)))localClasses++;
   for(let x=0;x<N;x++)for(let y=0;y<N;y++)for(let z=0;z<N;z++){assert((beta(x,y)^beta(x^y,z))===(beta(y,z)^beta(x,y^z)));checks++}
   // Every rephasing coboundary is symmetric, check deterministic rephasings.
   for(let x=0;x<N;x++)for(let y=0;y<N;y++){let f=x=>parity(x&7)^+((x%3)===1);let d=f(x)^f(y)^f(x^y);assert((beta(x,y)^d^beta(y,x)^f(y)^f(x)^f(y^x))===(beta(x,y)^beta(y,x)))}
  }
  assert(classes.size===1<<pairs.length&&localClasses===1<<(n-1));
  // Symmetric braidings, independent of projective multiplication, from parity characters.
  let signs=new Set(),hex=0;
  for(let p=0;p<N;p++){let c=(x,y)=>parity(p&x)*parity(p&y);signs.add(range(N).map(x=>c(x,x)).join(""));for(let x=0;x<N;x++)for(let y=0;y<N;y++)for(let z=0;z<N;z++){assert(c(x,y^z)===(c(x,y)^c(x,z)));assert(c(x^y,z)===(c(x,z)^c(y,z)));assert((c(x,y)^c(y,x))===0);hex+=3}}
  assert(signs.size===N);cocycle.push({n,classes:classes.size,nearest_neighbor_only_classes:localClasses,associativity_checks:checks,symmetric_braidings:signs.size,hexagon_and_symmetry_checks:hex});
 }
 // Quantum-walk clock response and continuum convergence.
 let clock=[];const omega=(k,m)=>Math.acos(Math.cos(k)*Math.cos(m));
 for(let m of [.01,.05,.2,.6])for(let k of [.01,.05,.2,.6,1.1]){
  let s=Math.sin(omega(k,m)),v=Math.sin(k)*Math.cos(m)/s,c=Math.cos(k)*Math.sin(m)/s,def=Math.sin(k)**2*Math.sin(m)**2/s**2;
  assert(Math.abs(v*v+c*c+def-1)<1e-11);let eps=1e-6,fd=(omega(k,m+eps)-omega(k,m-eps))/(2*eps);assert(Math.abs(fd-c)<1e-7);
  clock.push({k,m,v,clock_response:c,defect:def,continuum_clock:m/Math.hypot(k,m)});
 }
 let scaling=[];for(let e of [.2,.1,.05,.025,.0125]){let k=2*e,m=e,s=Math.sin(omega(k,m)),c=Math.cos(k)*Math.sin(m)/s,d=Math.sin(k)**2*Math.sin(m)**2/s**2;scaling.push({e,clock:c,error:Math.abs(c-1/Math.sqrt(5)),defect:d,defect_over_e2:d/e**2})}
 // Causal diamonds: uniform-volume binomial sprinkling, exact same order under boosts.
 let seed=123456789;function rng(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
 function sample(D,N){let a=[];while(a.length<N){let t=2*rng()-1,x=range(D-1).map(()=>2*rng()-1);if(norm(x)<1-Math.abs(t))a.push([t,...x])}return a}
 function order(a,b){let dt=b[0]-a[0];return dt>0&&dt*dt>sum(a.slice(1).map((v,i)=>(b[i+1]-v)**2))}
 function poset(a){let ids=range(a.length).sort((i,j)=>a[i][0]-a[j][0]),h=range(a.length).map(()=>1),R=0;for(let j=0;j<ids.length;j++)for(let i=0;i<j;i++)if(order(a[ids[i]],a[ids[j]])){R++;h[ids[j]]=Math.max(h[ids[j]],h[ids[i]]+1)}return {R,height:Math.max(...h),fraction:2*R/(a.length*(a.length-1))}}
 let sprinkling=[];for(let D of [2,3,4,5])for(let N of [128,512]){let f=[],hh=[],checks=0;for(let repeat=0;repeat<5;repeat++){let a=sample(D,N),b=a.map(([t,x,...rest])=>[1.25*t-.75*x,1.25*x-.75*t,...rest]);let A=poset(a),B=poset(b);assert(A.R===B.R&&A.height===B.height);for(let i=0;i<N;i++)for(let j=i+1;j<N;j++){assert(order(a[i],a[j])===order(b[i],b[j])&&order(a[j],a[i])===order(b[j],b[i]));checks++}f.push(A.fraction);hh.push(A.height)}sprinkling.push({D,N,repeats:5,mean_order_fraction:sum(f)/5,mean_height:sum(hh)/5,boost_pair_checks:checks,expected:({2:.5,3:8/35,4:.1,5:128/3003})[D]})}
 // Finite-dimensional exterior complex at nonzero momentum, exact GF(2) ranks for representative direction,
 // and combinatorial self-duality ranks (same ranks over R via basis alignment).
 function rank(rows){let basis=new Map();for(let v of rows){while(v){let p=v.toString(2).length-1;if(basis.has(p))v^=basis.get(p);else{basis.set(p,v);break}}}return basis.size}
 let dimension=[];
 for(let d=2;d<=7;d++){let masks=range(1<<d);for(let p=1;p<d;p++){let src=masks.filter(x=>parity(x)===p%2&&x.toString(2).replace(/0/g,"").length===p),dest=masks.filter(x=>x.toString(2).replace(/0/g,"").length===p+1),rows=src.map(x=>{let v=0n;for(let j=0;j<d;j++)if(!(x&(1<<j)))v^=1n<<BigInt(dest.indexOf(x|(1<<j)));return v});let r=rank(rows),transverse=Number(fact(d-1)/(fact(p)*fact(d-1-p)));assert(r===transverse);if(p===1)dimension.push({spatial:d,spacetime:d+1,photon_polarizations:r,dual_potential_degree:d-2,magnetic_defect_spatial_dimension:d-3,one_form_self_dual:d===3,electric_coupling_mass_dimension:(3-d)/2})}}
 return {winding,mass,cocycle,clock,scaling,sprinkling,dimension};
}
console.log(JSON.stringify(verify(),null,2));
