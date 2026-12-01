function dynamics(){
const sum=a=>a.reduce((s,x)=>s+x,0), mod=x=>(x%3+3)%3, dot=(a,b)=>sum(a.map((x,i)=>x*b[i])), assert=(x,m)=>{if(!x)throw Error(m)}, norm=v=>Math.sqrt(dot(v,v)), tup=(n)=>Array.from({length:3**n},(_,i)=>Array.from({length:n},(_,j)=>Math.floor(i/3**j)%3));
function solve(diag,adj,g,init,project=null,maxit=10000,tol=1e-11){let n=diag.length,x=Float64Array.from(init),nn=norm(x);x=x.map(v=>v/nn);const s=Math.max(...diag)+g*adj[0].length+1;let y=new Float64Array(n),res=Infinity,E=0,it=0;
function H(x,y){for(let i=0;i<n;i++){let t=0;for(const j of adj[i])t+=x[j];y[i]=diag[i]*x[i]-g*t}}
for(;it<maxit;it++){H(x,y);E=dot(x,y);res=Math.sqrt(sum(y.map((v,i)=>(v-E*x[i])**2)));if(res<tol)break;for(let i=0;i<n;i++)y[i]=s*x[i]-y[i];if(project)project(y);nn=norm(y);for(let i=0;i<n;i++)y[i]/=nn;[x,y]=[y,x]}H(x,y);E=dot(x,y);res=Math.sqrt(sum(y.map((v,i)=>(v-E*x[i])**2)));return {E,res,it}}
const check=[[1,2,2,2,1,0,1,0,0,0,0],[1,0,1,1,0,1,1,1,0,0,0],[1,0,2,0,2,0,2,1,1,0,0],[1,0,2,1,1,2,1,2,1,1,0],[1,0,2,1,2,1,0,1,2,1,1]],supp=[0,2,3,4,5],a=[1,2,1,2,2],v=tup(5),id=x=>sum(x.map((v,i)=>v*3**i));
const ds=v.map(e=>check.filter(c=>mod(sum(e.map((x,i)=>x*a[i]*c[supp[i]])))!==0).length);
const adj=v.map(e=>e.flatMap((x,i)=>[1,2].map(d=>id(e.map((y,j)=>j===i?mod(y+d):y)))));
const orb=v.map(e=>[0,1,2].map(k=>id(e.map(x=>mod(x+k))))).filter(o=>o[0]===Math.min(...o));
assert(ds.filter(x=>x===0).length===3&&orb.length===81,"quotient");
function sector(q){return x=>{for(const o of orb){let m=sum(o.map(i=>x[i]))/3;for(const i of o)x[i]=q===0?m:x[i]-m}}}
const init0=ds.map(x=>x===0?1:0),init1=ds.map((x,i)=>x===0?(i===0?2:-1):0),micro=[];
for(const k of [1,2])for(const g of [.03,.05,.1,.15,.2,.3,.4]){let d=ds.map(x=>k*x),p=solve(d,adj,g,init0,sector(0)),q=solve(d,adj,g,init1,sector(1)),t=(q.E-p.E)/3,pred=293/400*g**5/k**4;micro.push({blocks:k,g,E0:p.E,Echarged:q.E,exact_t:t,fifth_order_t:pred,ratio:t/pred,residual:Math.max(p.res,q.res),iterations:Math.max(p.it,q.it)})}
const potts=[];
for(let L=3;L<=8;L++){const n=3**(L-1),digits=tup(L-1);const sectors=[];for(let q=0;q<2;q++){const states=digits.map(x=>[...x,mod(q-sum(x))]),di=states.map(x=>-sum(x.map(a=>a===0?2:-1))),ad=states.map(x=>Array.from({length:L},(_,i)=>[1,2].map(d=>{let y=x.slice();y[i]=mod(y[i]+d);y[(i+1)%L]=mod(y[(i+1)%L]-d);return id(y.slice(0,-1))})).flat());sectors.push(solve(di,ad,1,Array(n).fill(1),null,6000,1e-10))}const gap=sectors[1].E-sectors[0].E;potts.push({L,sector_dimension:n,E0:sectors[0].E,Echarged:sectors[1].E,gap,Lgap:L*gap,residual:Math.max(...sectors.map(x=>x.res)),iterations:Math.max(...sectors.map(x=>x.it))})}
const velocity=3*Math.sqrt(3)/2, target=2*Math.PI*velocity*2/15;
function fit(rows){const x=rows.map(r=>1/r.L**2),y=rows.map(r=>r.E0/r.L),xm=sum(x)/x.length,ym=sum(y)/y.length,b=sum(x.map((v,i)=>(v-xm)*(y[i]-ym)))/sum(x.map(v=>(v-xm)**2));return {e_infty:ym-b*xm,central_charge:-6*b/(Math.PI*velocity)}}
return {microscopic:micro,potts:{data:potts,known_velocity:velocity,known_CFT_gap_times_L:target,central_charge_fits:[fit(potts),fit(potts.slice(2)),fit(potts.slice(3))],critical_microscopic_coupling_ratio:16**.2,scope:"exact symmetry-sector numerical spectra; leading-order encoded Potts construction; no finite-g many-block criticality proof"}}
}
console.log(JSON.stringify(dynamics(),null,2));
