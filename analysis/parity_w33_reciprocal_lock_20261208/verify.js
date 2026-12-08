// node verify.js > results.json
function verify(){
const R=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),assert=(x,m)=>{if(!x)throw Error(m||"assert")},mod=x=>(x%3+3)%3;
const pts=R(81).map(x=>R(4).map(j=>Math.floor(x/3**j)%3)),key=x=>x.join(""),add=(a,b)=>a.map((x,j)=>mod(x+b[j])),neg=a=>a.map(x=>mod(-x)),can=a=>{let v=a.find(x=>x);return key(a.map(x=>mod(x*v)))},form=(a,b)=>mod(a[2]*b[0]+a[3]*b[1]-a[0]*b[2]-a[1]*b[3]);
let rays=[...new Set(pts.slice(1).map(can))].map(s=>s.split("").map(Number)),lines=new Map();
for(let i=0;i<40;i++)for(let j=i+1;j<40;j++)if(form(rays[i],rays[j])===0){let a=rays[i],b=rays[j],L=pts.filter(x=>R(3).some(s=>R(3).some(t=>key(x)===key(a.map((v,k)=>mod(s*v+t*b[k]))))));lines.set(L.map(key).sort().join(","),L)}
assert(lines.size===40);
 // Weyl phase convention W(a,b)|x> = zeta^(b dot (x+a/2)) |x+a>, exact group law.
let xy=R(9).map(i=>[i%3,Math.floor(i/3)]),wi=(v,i)=>{let x=xy[i],a=v.slice(0,2),b=v.slice(2),y=add(x,a);return [y[0]+3*y[1],mod(dot(b,x)+2*dot(a,b))]};
let checks=0;for(let v of pts)for(let w of pts)for(let i=0;i<9;i++){let [j,p]=wi(w,i),[k,q]=wi(v,j),[l,s]=wi(add(v,w),i);assert(k===l&&mod(p+q-s)===mod(2*form(v,w)));checks++}
const parity=i=>mod(-xy[i][0])+3*mod(-xy[i][1]);
for(let v of pts)for(let i=0;i<9;i++){let [j,p]=wi(v,parity(i)),[k,q]=wi(neg(v),i);assert(parity(j)===k&&p===q)}
 // Phase-point operators W(v) P W(-v), using complex matrix entries.
const mat=()=>R(9).map(()=>R(9).map(()=>[0,0])),cm=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],cp=k=>[Math.cos(2*Math.PI*k/3),Math.sin(2*Math.PI*k/3)],trace=A=>R(9).reduce((s,i)=>s+A[i][i][0],0);
let A=pts.map(v=>{let M=mat();for(let i=0;i<9;i++){let [j,p]=wi(neg(v),i),[k,q]=wi(v,parity(j));M[k][i]=cp(mod(p+q))}return M});
let inner=(A,B)=>sum(R(9).flatMap(i=>R(9).map(j=>dot(A[i][j],B[i][j])))),orth=0;
for(let i=0;i<81;i++){assert(Math.abs(trace(A[i])-1)<1e-12);for(let j=0;j<81;j++){assert(Math.abs(inner(A[i],A[j])-(i===j?9:0))<1e-12);orth++}}
let projectors=0,through=0;
for(let L of lines.values()){let cosets=new Map();for(let v of pts){let s=L.map(w=>key(add(v,w))).sort().join(",");cosets.set(s,s.split(","))}assert(cosets.size===9);for(let C of cosets.values()){let M=mat();for(let k of C){let P=A[pts.findIndex(x=>key(x)===k)];for(let i=0;i<9;i++)for(let j=0;j<9;j++)for(let s=0;s<2;s++)M[i][j][s]+=P[i][j][s]/9}assert(Math.abs(trace(M)-1)<1e-12);for(let i=0;i<9;i++)for(let j=0;j<9;j++){let z=[0,0];for(let k=0;k<9;k++){let p=cm(M[i][k],M[k][j]);z[0]+=p[0];z[1]+=p[1]}assert(Math.hypot(z[0]-M[i][j][0],z[1]-M[i][j][1])<1e-12)}if(C.includes("0000")){assert(Math.abs(inner(M,A[0])-1)<1e-12);through++}projectors++}}
 // rank of affine through-origin projector span = 40? each corresponds 4 rays; incidence rank 25? calculate rank real.
let inc=[...lines.values()].map(L=>rays.map(v=>+L.some(w=>key(w)===key(v))));
function rank(A){A=A.map(r=>r.slice());let k=0;for(let j=0;j<A[0].length&&k<A.length;j++){let i=k;while(i<A.length&&Math.abs(A[i][j])<1e-9)i++;if(i===A.length)continue;[A[i],A[k]]=[A[k],A[i]];let c=A[k][j];A[k]=A[k].map(x=>x/c);for(let i=k+1;i<A.length;i++){let f=A[i][j];A[i]=A[i].map((x,l)=>x-f*A[k][l])}k++}return k}
let incidenceRank=rank(inc);
 // Kinetic obstruction / stable massless fast channel, exact two-band harmonic spectra.
let mixing=[];for(let d of [.1,.01,.001,.0001])for(let rho of [.2,.8,1]){let O=1,g=rho*d*O,disc=Math.hypot(O*O-d*d,2*g),lam=(2*d*d*O*O*(1-rho*rho))/(O*O+d*d+disc),fast=(1-(O*O-d*d)/disc)/2;assert(fast<=d*d/(O*O-d*d)**2+1e-12);mixing.push({delta:d,rho,mass_squared:lam,fast_weight:fast,velocity_coefficient:Math.sqrt(fast)})}
 // Positive kinetic rescue requires changing soft mode: massless spring locking.
let lock=[];for(let d of [.1,.01,.001])for(let G of [.01,.1,1]){let q=.0001,lo=(d*d+2*G+q*q-Math.hypot(d*d-q*q,2*G))/2,l0=(d*d+2*G-Math.hypot(d*d,2*G))/2,fast=(1+d*d/Math.hypot(d*d,2*G))/2;assert(Math.abs((lo-l0)/(q*q)-fast)<1e-6);lock.push({delta:d,G,mass:Math.sqrt(l0),fast_weight:fast,hard:Math.sqrt((d*d+2*G+Math.hypot(d*d,2*G))/2)})}
 // Dynamic pure-gauge Ward cancellation, analytic spectral data on path 3 (unit hopping).
let ward=[];let e=[-Math.SQRT2,0,Math.SQRT2],v=[[.5,Math.SQRT1_2,.5],[Math.SQRT1_2,0,-Math.SQRT1_2],[.5,-Math.SQRT1_2,.5]],phi=[.3,-.7,.2],q=v.slice(1).map(w=>sum(w.map((x,i)=>x*phi[i]*v[0][i]))),ds=e.slice(1).map(x=>x-e[0]);let dia=2*sum(ds.map((d,i)=>d*q[i]**2));for(let w of [0,.01,.1,.4,.9]){let K=dia-2*sum(ds.map((d,i)=>d**3*q[i]**2/(d*d-w*w))),chi=2*sum(ds.map((d,i)=>d*q[i]**2/(d*d-w*w)));assert(Math.abs(K+w*w*chi)<1e-14);ward.push({w,K,chi,cancellation:K+w*w*chi})}
 // Clock energy shells for two ladders.
let clocks=[];for(let [p,q] of [[1,1],[2,3],[3,5],[5,8],[8,13]])for(let N of [8,24,64]){let shells=new Map();for(let a=0;a<N;a++)for(let b=0;b<N;b++){let E=p*a+q*b;if(!shells.has(E))shells.set(E,[]);shells.get(E).push([a,b])}let best=[...shells.entries()].sort((a,b)=>b[1].length-a[1].length)[0],L=best[1].length;assert(L===1+Math.floor((N-1)/Math.max(p,q)));let samples=[];for(let theta of [0,.01,.1,.3,1,2]){let r=sum(R(L).map(j=>Math.cos(j*theta))),i=sum(R(L).map(j=>Math.sin(j*theta))),f=(r*r+i*i)/L,pred=theta===0?L:Math.sin(L*theta/2)**2/(L*Math.sin(theta/2)**2);assert(Math.abs(f-pred)<1e-9);samples.push({theta,density:f})}clocks.push({p,q,N,shell:best[0],L,first_zero:2*Math.PI/L,samples})}
 // Exact spin raising uniqueness from affine commutator, and polynomial deformation residuals.
let link=[];for(let S of [1,2,4,8,16,32]){let m=R(2*S+1).map(i=>i-S),f=m.map(x=>S*(S+1)-x*(x+1)),err=0;for(let i=0;i<m.length;i++)err=Math.max(err,Math.abs((i?f[i-1]:0)-f[i]-2*m[i]));assert(err===0);for(let k of [.25,1,4]){let a=m.map(x=>x===S?0:Math.exp(-k*(x+.5)**2/(S+.5)**2)),c=m.map((x,i)=>(i?a[i-1]:0)-a[i]),slope=dot(m,c)/dot(m,m),res=Math.sqrt(sum(c.map((x,i)=>(x-slope*m[i])**2)));link.push({S,k,slope,affine_commutator_residual:res,spin_exact_residual:err})}}
 // Exact biaxial spin tunnelling leading coefficient, H=-D Sz² - h Sx.
let tunnel=[];for(let S=1;S<=20;S++){let logNum=0,logDen=0;for(let j=0;j<2*S;j++)logNum+=.5*Math.log((2*S-j)*(j+1)/4);for(let j=1;j<2*S;j++)logDen+=Math.log(j*(2*S-j));let coeff=2*Math.exp(logNum-logDen);let logFact=0;for(let j=1;j<2*S;j++)logFact+=Math.log(j);let pred=Math.exp(Math.log(4*S)-2*S*Math.log(2)-logFact);assert(Math.abs(coeff/pred-1)<1e-12);tunnel.push({S,order:2*S,coefficient:coeff,log10_gap_h_over_D_point1:Math.log10(coeff)-2*S,log10_gap_h_over_D_point2:Math.log10(coeff)+2*S*Math.log10(.2)})}
return {wigner:{rays:rays.length,lines:lines.size,weyl_checks:checks,phase_point_orthogonality_checks:orth,affine_projectors:projectors,origin_projectors:through,origin_incidence_rank:incidenceRank},mixing,lock,ward,clocks,link,tunnel}
}
console.log(JSON.stringify(verify(),null,2));
