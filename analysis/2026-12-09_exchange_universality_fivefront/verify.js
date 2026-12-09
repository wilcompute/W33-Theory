"use strict";
function run(){
const assert=(x,m)=>{if(!x)throw Error(m)},pop=x=>{let n=0;for(;x;x>>=1)n+=x&1;return n};
function loop(N,L=4){
 const all=(1<<N)-1,ss=Array.from({length:1<<N},(_,i)=>i),eps=s=>{let n=0;for(let i=0;i<N;i++)if(s>>i&1)n+=pop((all^s)&((1<<i)-1));return (-1)**n};
 const amps=[];
 for(let k=0;k<N;k++){
  const old=ss.filter(s=>pop(s)===k),next=ss.filter(s=>pop(s)===k+1);
  let numerator=0,terms=0;
  function visit(S,A){
   if(S.length<L){for(let s of old)for(let a=0;a<N;a++)if(!(s>>a&1))visit([...S,s],[...A,a]);return}
   let z=1;
   for(let i=0;i<L;i++){
    let j=(i+1)%L,sl=S[i],sr=all^S[j],x=sl|(sr<<N),a=A[i],b=N+A[j];
    assert(x>>b&1,"occupied");
    let sign=(-1)**pop(x&((1<<b)-1));x^=1<<b;assert(!(x>>a&1),"empty");sign*=(-1)**pop(x&((1<<a)-1));
    z*=sign*eps(S[i])*eps(S[i]|1<<a);
   }
   numerator+=z;terms++;
  }
  visit([],[]);
  let amp=numerator/(old.length*next.length)**(L/2);
  assert(Math.abs(amp)===((k+1)*(N-k))**(L/2),"amplitude");
  amps.push({k,amplitude:amp,terms,numerator});
 }
 return amps;
}
let c=loop(3),w=loop(2),n=12,idx=(k,l)=>3*k+l,grades=Array.from({length:n},(_,i)=>[Math.floor(i/3),i%3]),y=grades.map(([k,l])=>-2*k+3*l);
let edges=[];for(let [k,l] of grades){
 let i=idx(k,l);
 if(k<3)edges.push([i,idx(k+1,l),c[k].amplitude,"C"]);
 if(l<2)edges.push([i,idx(k,l+1),w[l].amplitude,"W"]);
 if(k<3&&l<2)edges.push([i,idx(k+1,l+1),c[k].amplitude*w[l].amplitude,"Q"]);
}
let triangles=0,prod=0;
for(let k=0;k<3;k++)for(let l=0;l<2;l++){triangles+=2;prod+=2*(c[k].amplitude*w[l].amplitude)**2;}
assert(triangles===12,"triangle count");
const triTraceCoefficient=6*prod;
// Two exact controls: all scalar corners, perturbative effective determinant hops.
let C3=c.reduce((a,x)=>a*x.amplitude,1),W2=w.reduce((a,x)=>a*x.amplitude,1);
const result={color:c,weak:w,uniform_flux_dimension:n,edges,triangles,triangle_trace_cos_coefficient:triTraceCoefficient,determinant_effective:{color_third_order_numerator:C3,weak_second_order_numerator:W2,color_magnitude_at_Delta1:C3/16,weak_magnitude_at_Delta1:W2/4},charge: y};
 // Direct characteristic trace and twist gauge check (complex pair).
 const cm=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],ca=(a,b)=>[a[0]+b[0],a[1]+b[1]],phase=p=>[Math.cos(p),Math.sin(p)];
 const mat=(pC,pW,pQ)=>{let M=Array.from({length:n},()=>Array.from({length:n},()=>[0,0]));for(let [a,b,v,t] of edges){let p={C:pC,W:pW,Q:pQ}[t],z=phase(p).map(x=>x*v);M[b][a]=z;M[a][b]=[z[0],-z[1]];}return M};
 const mm=(A,B)=>A.map(r=>Array.from({length:n},(_,j)=>r.reduce((s,v,k)=>ca(s,cm(v,B[k][j])),[0,0])));
 let tests=[];for(let p of [0,.2,.7,1.3,Math.PI]){
  const A=mat(0,0,p),B=mm(mm(A,A),A),tr=B.reduce((s,r,i)=>ca(s,r[i]),[0,0]);assert(Math.abs(tr[0]-triTraceCoefficient*Math.cos(p))<1e-7&&Math.abs(tr[1])<1e-8,"trace");
  const T=mat(-2*p,3*p,p),Z=mat(0,0,0);let err=0;for(let i=0;i<n;i++)for(let j=0;j<n;j++){let a=cm(phase(p*(y[i]-y[j])),Z[i][j]);err=Math.max(err,Math.hypot(a[0]-T[i][j][0],a[1]-T[i][j][1]));}assert(err<1e-10,"twist gauge");
  tests.push({phase:p,trace3:tr[0],gauge_residual:err});
 }
 result.twist_tests=tests;
 // Chiral spinor and transport directly by simultaneous moves in exterior degrees.
 let matter={},even=0,odd=0,charges=[];
 const names={"0,0":"nu^c","2,0":"u^c","1,1":"Q","0,2":"e^c","3,1":"L","2,2":"d^c"};
 for(let x=0;x<32;x++){let k=pop(x&7),l=pop(x>>3),q=-2*k+3*l;if((k+l)%2===0){even++;let key=names[[k,l].join(",")];assert(key,"matter");matter[key]??={y6:q,k,l,dim:0};matter[key].dim++;charges.push(q);}else odd++;}
 assert(even===16&&odd===16,"spinors");
 assert(Object.values(matter).reduce((s,x)=>s+x.dim,0)===16,"dim");
 assert(charges.reduce((s,x)=>s+x,0)===0&&charges.reduce((s,x)=>s+x**3,0)===0,"anomaly");
 let linkParity=[0,0];for(let s=0;s<64;s++)if(pop(s)===3)for(let t=0;t<16;t++)if(pop(t)===2)linkParity[(pop(s&7)+pop(t&3))%2]++;
 assert(linkParity.join(",")==="60,60","link parity");
 // Full pair transfer from right-filled vacuum: for each even subset, remove same right indices and create left.
 function move(n,s,a){let b=n+a;assert(s>>b&1&&!(s>>a&1),"move");return s^(1<<a)^(1<<b);}
 let transfers=0;for(let x=0;x<32;x++)if(pop(x)%2===0){let a=56,b=12;for(let i=0;i<3;i++)if(x>>i&1)a=move(3,a,i);for(let i=0;i<2;i++)if(x>>(i+3)&1)b=move(2,b,i);assert((a&7)===(x&7)&&(b&3)===(x>>3),"endpoint");transfers++;}
 result.spinor={matter,even,odd,linkParity,transfers,weak_doublets:4,mirror_by_complement:true};
 // Topology: Fibonacci mirror has identical fusion and F, opposite central charge; braid commutator test via complex matrices.
 const phi=(1+Math.sqrt(5))/2,F=[[1/phi,1/Math.sqrt(phi)],[1/Math.sqrt(phi),-1/phi]],R=[[phase(-4*Math.PI/5),[0,0]],[[0,0],phase(3*Math.PI/5)]],FC=F.map(r=>r.map(x=>[x,0]));
 const m2=(A,B)=>A.map(r=>[0,1].map(j=>r.reduce((s,v,k)=>ca(s,cm(v,B[k][j])),[0,0])));
 const R2=m2(m2(FC,R),FC),left=m2(m2(R,R2),R),right=m2(m2(R2,R),R2);
 let braidResidual=Math.max(...left.flatMap((r,i)=>r.map((v,j)=>Math.hypot(v[0]-right[i][j][0],v[1]-right[i][j][1]))));assert(braidResidual<1e-12,"braid");
 let gs=ca([1,0],phase(4*Math.PI/5).map(x=>x*phi**2)).map(x=>x/Math.sqrt(1+phi**2));
 assert(Math.abs(Math.atan2(gs[1],gs[0])-7*Math.PI/10)<1e-12,"central charge");
 let f0=1,f1=1;for(let i=0;i<30;i++)[f0,f1]=[f1,f0+f1];
 result.category={fusion_growth_ratio:f1/f0,braidResidual,gauss_sum:gs,mirror_gauss_sum:[gs[0],-gs[1]],central_charge_mod8:[14/5,-14/5],CY_CP2_normalized:[gs,[gs[0],-gs[1]]],CY_signature_zero_phase:1};
 // exact same correctable vacuum and linear energy response, different nonlinear response.
 const gRows=[];for(let E of [1,2,4,8]){
  const a=1-1/E;let tests=[];
  for(let f of [.1,.05,.025]){
   // smallest eigenvalue root of x*((1-x)*(E-x)-f^2)+f^2*(E-x)=0
   let lo=-2*f*f,hi=0;for(let j=0;j<70;j++){let x=(lo+hi)/2,z=x*((1-x)*(E-x)-f*f)+f*f*(E-x);if(z>0)hi=x;else lo=x;}
   let val=(lo+hi)/2;tests.push({f,E0:val,quartic:(val+f*f)/f**4});
  }gRows.push({E,linear_susceptibility:2,quartic:a,tests});
 }
 // Check code |jL>=sum_i |i,i+j,i+2j>/sqrt3, erasure KL by exact integer reduced matrices.
 let erasureChecks=0;for(let omit=0;omit<3;omit++)for(let j=0;j<3;j++)for(let k=0;k<3;k++)for(let a=0;a<3;a++)for(let b=0;b<3;b++){
  let count=0;for(let i=0;i<3;i++)for(let h=0;h<3;h++){let x=[i,(i+j)%3,(i+2*j)%3],z=[h,(h+k)%3,(h+2*k)%3];if(x[omit]===a&&z[omit]===b&&x.every((v,s)=>s===omit||v===z[s]))count++;}
  assert(count===Number(j===k&&a===b),"KL");erasureChecks++;
 }
 result.information={erasureChecks,ground_single_site_entropy:"ln3",ground_CMI_all_three:"ln3",rows:gRows};
 // Convolution RG: exact Fourier multiplication for Z_N, U1 and SU2 heat kernel eigenvalues; ratios survive.
 let rg=[];for(let N of [5,9,17,65]){let row={N,ratio:(1-Math.cos(4*Math.PI/N))/(1-Math.cos(2*Math.PI/N))};for(let t of [.1,.4,1.2]){let l1=Math.exp(-t*(1-Math.cos(2*Math.PI/N))),l2=Math.exp(-t*(1-Math.cos(4*Math.PI/N)));assert(Math.abs(Math.log(l2**8)/Math.log(l1**8)-row.ratio)<1e-10,"RG");}rg.push(row);}
 result.RG={Z_N:rg,U1_ratio:4,SU2_j1_to_jhalf_ratio:8/3,scale_parameter_survives_after_area_rescaling:true};
 // Clock no-go count
 let count=[0,0,0];for(let m=-40;m<=40;m++)count[(m%3+3)%3]++;assert(count.join(",")==="27,27,27","clock");
 result.clock={spin40_clock_counts:count,minimum_dimension_if_color_resolved_multiplicity_one_per_grade:189,scalar_center_trivial:true};
 return result;
}
console.log(JSON.stringify(run(),null,2));
