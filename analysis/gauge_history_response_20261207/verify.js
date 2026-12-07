// node verify.js > results.json
function verify(){
const assert=(x,m)=>{if(!x)throw Error(m||"assert")},R=n=>Array.from({length:n},(_,i)=>i),Z=n=>Array(n).fill(0),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),norm=a=>Math.sqrt(dot(a,a));
function cg(app,b){let x=Z(b.length),r=b.slice(),p=r.slice(),s=dot(r,r);for(let i=0;i<10*b.length&&s>1e-25;i++){let q=app(p),a=s/dot(p,q);x=x.map((v,j)=>v+a*p[j]);r=r.map((v,j)=>v-a*q[j]);let t=dot(r,r);p=r.map((v,j)=>v+t/s*p[j]);s=t}assert(norm(app(x).map((v,i)=>v-b[i]))<1e-9,"cg");return x}
function ground(diag,edges,theta=[],tol=2e-13){let N=diag.length,deg=Z(N);for(let [u,v,t] of edges){deg[u]+=Math.abs(t);deg[v]+=Math.abs(t)}let shift=Math.max(...diag.map((x,i)=>x+deg[i]))+1;
let re=R(N).map(i=>1/Math.sqrt(N)),im=Z(N),p=edges.map(([u,v,t,a])=>[u,v,t*Math.cos(a<0?0:theta[a]||0),t*Math.sin(a<0?0:theta[a]||0)]);
function apply(r,i){let x=r.map((v,j)=>(shift-diag[j])*v),y=i.map((v,j)=>(shift-diag[j])*v);for(let [u,v,c,s] of p){x[u]+=c*r[v]-s*i[v];y[u]+=c*i[v]+s*r[v];x[v]+=c*r[u]+s*i[u];y[v]+=c*i[u]-s*r[u]}return [x,y]}
let eig=0,res=1,it=0;for(;it<40000;it++){let [x,y]=apply(re,im);eig=dot(re,x)+dot(im,y);res=Math.hypot(norm(x.map((v,j)=>v-eig*re[j])),norm(y.map((v,j)=>v-eig*im[j])));if(res<tol)break;let n=Math.hypot(norm(x),norm(y));re=x.map(v=>v/n);im=y.map(v=>v/n)}
assert(res<1e-10,`ground ${N} ${res}`);return {E:shift-eig,re,im,res,it}}
let magnetic=[];
for(let root of [0,1,2]){let edges=[[0,1],[1,2],[2,0],[1,3],[3,0]],faces=[[1,1,1,0,0],[1,0,0,1,1]],states=[[root,0,0,0,0,0]],lookup=new Map([[states[0].join(","),0]]),links=[];
function add(s){let k=s.join(",");if(!lookup.has(k)){lookup.set(k,states.length);states.push(s)}return lookup.get(k)}
for(let i=0;i<states.length;i++){let [q,...E]=states[i];for(let e=0;e<edges.length;e++){let [u,v]=edges[e];if(q!==u&&q!==v)continue;let s=q===u?1:-1,F=E.slice();F[e]+=s;if(Math.abs(F[e])>1)continue;let j=add([s===1?v:u,...F]);if(s===1)links.push([i,j,.3,-1])}for(let f=0;f<2;f++)for(let s of [-1,1]){let F=E.map((x,k)=>x+s*faces[f][k]);if(F.some(x=>Math.abs(x)>1))continue;let j=add([q,...F]);if(s===1)links.push([i,j,.2,f])}}
let N=states.length,D=states.map(([q,...E])=>dot(E,E)),g=ground(D,links,[0,0]);assert(g.re.every(x=>x>0));let W=links.map(([u,v,t])=>t*g.re[u]*g.re[v]);
function response(a){let b=Z(N);links.forEach(([u,v],e)=>{b[u]+=W[e]*a[e];b[v]-=W[e]*a[e]});let app=x=>{let y=Z(N);links.forEach(([u,v],e)=>{let t=W[e]*(x[u]-x[v]);y[u]+=t;y[v]-=t});return y};let x=cg(app,b);return links.map(([u,v],e)=>a[e]-(x[u]-x[v]))}
let A=R(2).map(k=>links.map(e=>+(e[3]===k))),B=A.map(response),K=R(2).map(i=>R(2).map(j=>2*sum(W.map((w,e)=>w*B[i][e]*B[j][e]))));
let s=.001,E=(a,b)=>ground(D,links,[a,b]).E,base=g.E,fd=[[ (E(s,0)+E(-s,0)-2*base)/s**2, (E(s,s)-E(s,-s)-E(-s,s)+E(-s,-s))/(4*s*s)],[0,(E(0,s)+E(0,-s)-2*base)/s**2]];fd[1][0]=fd[0][1];let err=Math.max(...K.flatMap((row,i)=>row.map((x,j)=>Math.abs(x-fd[i][j]))));assert(err<1e-7&&K[0][0]*K[1][1]>K[0][1]**2,"hessian");let grad=links.map(([u,v])=>Math.sin(u)-Math.sin(v));assert(norm(response(grad))<1e-8);magnetic.push({root,states:N,transitions:links.length,configuration_cycle_rank:links.length-N+1,ground:base,K,finite_difference:fd,max_error:err,ground_residual:g.res})}
// Interacting dimerized hard-core fermions in doubled integer Gauss units.
// Half-filled basis, fixed zero boundary flux, each link cutoff 2.
let matter=[];
for(let n=2;n<=7;n++){let N=2*n,states=[],flux=[];function rec(bits,E,es){let j=es.length;if(j===N){if(E===0){states.push(bits);flux.push(es.slice(0,-1))}return}for(let o of [0,1]){let F=E+2*o-1;if(Math.abs(F)<=2)rec(bits|(o<<j),F,[...es,F])}}rec(0,0,[]);let mask=(1<<N)-1,idx=new Map(states.map((x,i)=>[x,i])),rep=states.filter(x=>x<(x^mask)),rid=new Map(rep.map((x,i)=>[x,i])),g=.25,b=1,lam=2*g-Math.hypot(2*g,b),E0=n*g+(n-1)*lam,hard=Math.min(-lam,8*g,2*Math.hypot(2*g,b));
function block(a,p){let diag=rep.map(x=>g*dot(flux[idx.get(x)],flux[idx.get(x)])),links=[];for(let i=0;i<rep.length;i++){let x=rep[i];for(let j=0;j<N-1;j++){if(((x>>j)^(x>>(j+1)))%2===0)continue;let y=x^(3<<j);if(!idx.has(y))continue;let k=rid.get(Math.min(y,y^mask)),t=(j%2===0?a:b)*(y===rep[k]?1:p);if(k===i)diag[i]-=t;else if(i<k&&t!==0)links.push([i,k,t,-1])}}// multiple edges intentional, aggregate implicitly
return ground(diag,links,[],3e-13)}
let a0p=block(0,1),a0m=block(0,-1);assert(Math.abs(a0p.E-E0)<1e-10&&Math.abs(a0m.E-E0)<1e-10,"dimer ground");
let rows=[];for(let a of [.08,.16,.24]){let p=block(a,1),m=block(a,-1),gap=m.E-p.E;assert(gap>0&&p.res<1e-10&&m.res<1e-10,"doublet");rows.push({a,gap,ratio:gap/a**n,residual:Math.max(p.res,m.res)})}
matter.push({n,physical_dim:states.length,zero_weak_ground:E0,zero_weak_hard_gap_bound:hard,rows})}
// Explicit finite group sector reconstruction ambiguity: D8 and Q8.
let groups=[];
for(let q of [false,true]){const mul=(x,y)=>{let a=x%4,b=x>>2,c=y%4,d=y>>2;return ((a+(b?-c:c)+(q&&b&&d?2:0)+8)%4)+4*(b^d)};let G=R(8),chars=[...R(4).map(k=>G.map(x=>((k&1)*(x%2)+((k>>1)*(x>>2)))%2?-1:1)),G.map(x=>x===0?2:x===2?-2:0)];
for(let a of G)for(let b of G)for(let c of G)assert(mul(mul(a,b),c)===mul(a,mul(b,c)));let fusion=R(5).map(i=>R(5).map(j=>R(5).map(k=>sum(G.map(g=>chars[i][g]*chars[j][g]*chars[k][g]))/8)));let fs=chars.map(c=>sum(G.map(g=>c[mul(g,g)]))/8);let squares=G.map(g=>mul(g,g));let invariants=R(9).map(k=>sum(chars[4].map(x=>x**k))/8);groups.push({name:q?"Q8":"D8",fusion,fs,squares,invariants})}
assert(JSON.stringify(groups[0].fusion)===JSON.stringify(groups[1].fusion));assert(groups[0].fs[4]===1&&groups[1].fs[4]===-1);
// 3-cocycle carry families on Z_N, exact all quadruples.
let twists=[];for(let n=2;n<=9;n++){let checks=0,signatures=[];for(let p=0;p<n;p++){let w=(a,b,c)=>p*a*Math.floor((b+c)/n)%n;for(let a=0;a<n;a++)for(let b=0;b<n;b++)for(let c=0;c<n;c++)for(let d=0;d<n;d++){assert((w(b,c,d)-w((a+b)%n,c,d)+w(a,(b+c)%n,d)-w(a,b,(c+d)%n)+w(a,b,c))%n===0);checks++}let sig=sum(R(n).map(j=>w(1,j,1)))%n;assert(sig===p);signatures.push(sig)}twists.push({n,classes:n,checks,signatures})}
// Ramsey readout of a phase derivative: quaternion product represents SU2.
const qm=(a,b)=>[a[0]*b[0]-dot(a.slice(1),b.slice(1)),a[0]*b[1]+b[0]*a[1]+a[2]*b[3]-a[3]*b[2],a[0]*b[2]+b[0]*a[2]+a[3]*b[1]-a[1]*b[3],a[0]*b[3]+b[0]*a[3]+a[1]*b[2]-a[2]*b[1]];
const U=(k,m)=>qm([Math.cos(k),0,0,Math.sin(k)],[Math.cos(m),Math.sin(m),0,0]),power=(q,n)=>{let w=Math.acos(q[0]),s=Math.sin(n*w)/Math.sin(w);return [Math.cos(n*w),...q.slice(1).map(x=>s*x)]},adj=q=>[q[0],...q.slice(1).map(x=>-x)];
let ramsey=[];for(let [k,m] of [[.2,.1],[.4,.2],[.6,.2],[.8,.1]]){let q=U(k,m),w=Math.acos(q[0]),axis=q.slice(1).map(x=>x/Math.sin(w)),chi=Math.cos(k)*Math.sin(m)/Math.sin(w);for(let d of [.02,.01,.005,.0025]){let ticks=50,over=qm(adj(power(U(k,m-d),ticks)),power(U(k,m+d),ticks)),re=over[0],im=-dot(over.slice(1),axis),pred=-2*ticks*d*chi,phase=Math.atan2(im,re),err=Math.abs(Math.atan2(Math.sin(phase-pred),Math.cos(phase-pred)));assert(Math.hypot(re,im)<=1+1e-10);ramsey.push({k,m,d,ticks,chi,phase,pred,error:err,contrast:Math.hypot(re,im)})}}
// Finite cyclic Weyl Fourier interchange and exact toroidal cellular cohomology.
function rank(A,p){A=A.map(r=>r.map(x=>(x%p+p)%p));let h=0;for(let j=0;j<A[0].length&&h<A.length;j++){let i=h;while(i<A.length&&!A[i][j])i++;if(i===A.length)continue;[A[i],A[h]]=[A[h],A[i]];let inv=1;while(A[h][j]*inv%p!==1)inv++;A[h]=A[h].map(x=>x*inv%p);for(let i=h+1;i<A.length;i++){let a=A[i][j];if(a)for(let k=j;k<A[i].length;k++)A[i][k]=(A[i][k]-a*A[h][k]+p*p)%p}h++}return h}
const pc=x=>x.toString(2).replace(/0/g,"").length;
let dimensions=[];
for(let d=2;d<=4;d++)for(let s of [2,3]){if(d===4&&s===3)continue;let n=s**d,masks=R(1<<d),cells=R(d+1).map(k=>masks.filter(x=>pc(x)===k).flatMap(m=>R(n).map(x=>[m,x]))),ranks=[];for(let p of [2,3]){let rs=[0];for(let k=1;k<=d;k++){let lookup=new Map(cells[k-1].map(([m,x],i)=>[m*n+x,i])),A=cells[k-1].map(()=>Z(cells[k].length));cells[k].forEach(([m,x],j)=>{let sg=1;for(let a=0;a<d;a++)if(m&(1<<a)){let base=s**a,xx=x+(Math.floor(x/base)%s===s-1?1-s:1)*base,f=m^(1<<a);A[lookup.get(f*n+xx)][j]+=sg;A[lookup.get(f*n+x)][j]-=sg;sg=-sg}});rs.push(rank(A,p))}rs.push(0);let betti=cells.map((v,k)=>v.length-rs[k]-rs[k+1]);assert(betti.every((b,k)=>b===masks.filter(m=>pc(m)===k).length));let E=cells[1].length-rs[1],magneticLocal=rs[2],dualGlobal=betti[1];assert(E===magneticLocal+dualGlobal);ranks.push({p,betti,physical_electric_exponent:E,plaquette_boundary_exponent:magneticLocal,global_flux_exponent:dualGlobal})}dimensions.push({d,side:s,ranks})}
let regulator=[];for(let C of [1,2,3,5,10,20]){let N=2*C+1;regulator.push({C,N,cyclic_commutator_defect_norm:N,hard_shift_commutator_defect_norm:0,hard_shift_unitarity_defect_norm:1})}
return {magnetic,matter,groups:groups.map(({name,fs,squares,invariants})=>({name,fs,squares,invariants})),twists,ramsey,dimensions,regulator}
}
console.log(JSON.stringify(verify(),null,2));
