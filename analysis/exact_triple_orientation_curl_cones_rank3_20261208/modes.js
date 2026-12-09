function modes(){
const R=n=>Array.from({length:n},(_,i)=>i),dot=(a,b)=>a.reduce((z,x,i)=>z+x*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],norm=a=>Math.sqrt(dot(a,a)),unit=a=>a.map(x=>x/norm(a)),outer=(a,b)=>a.map(x=>b.map(y=>x*y)),add=(a,b,s=1)=>a.map((r,i)=>r.map((x,j)=>x+s*b[i][j])),scale=(a,s)=>a.map(r=>r.map(x=>s*x)),flat=a=>a.flat(),out=[];
for(let q0 of [[0,0,1],[1,2,3],[-2,4,1],[3,0,2]]){let q=unit(q0),u=unit(cross(q,Math.abs(q[0])<.8?[1,0,0]:[0,1,0])),v=cross(q,u),tt=[scale(add(outer(u,u),outer(v,v),-1),1/Math.sqrt(2)),scale(add(outer(u,v),outer(v,u)),1/Math.sqrt(2))],zero=R(3).map(()=>[0,0,0]),zs=[0,0,0],coords=[...tt.map(h=>({h,f:zs})),...[u,v,q].map(f=>({h:zero,f}))],mom=[...tt.map(P=>({P,r:zs})),...[u,v,q].map(r=>{let b=cross(q,r).map(x=>x/2);return {P:add(outer(b,q),outer(q,b)),r}})],curlH=h=>R(3).map(i=>cross(q,h.map(r=>r[i]))),rel=({h,f})=>curlH(h).map((r,k)=>r.map((x,l)=>x-q[k]*f[l])),trace=P=>P.reduce((s,r,i)=>s+r[i],0);
let kin=mom.map(a=>mom.map(b=>dot(flat(a.P),flat(b.P))-trace(a.P)*trace(b.P)/2+dot(a.r,b.r))),pot=coords.map(a=>coords.map(b=>dot(flat(rel(a)),flat(rel(b))))),res=0;for(let i of R(5))for(let j of R(5)){res=Math.max(res,Math.abs(kin[i][j]-(i===j?[1,1,1.5,1.5,1][i]:0)),Math.abs(pot[i][j]-+(i===j)))}
if(res>1e-12)throw Error("mode matrices");out.push({q0,kin,pot,res})}
let speed=[.1,.5,1,2,10].map(g=>({g,tensor:Math.sqrt(1+g),vectorT:Math.sqrt(1.5*g),vectorL:Math.sqrt(g)}));return {out,speed,scope:"real Fourier comparator on gauge-fixed physical quotient, unit free tensor speed and vector kinetic coefficient; no finite-qutrit continuous spectral convergence"}
}


console.log(JSON.stringify(modes(),null,2));
