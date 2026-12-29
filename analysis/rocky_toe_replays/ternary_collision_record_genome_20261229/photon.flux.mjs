const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const norm=a=>Math.sqrt(dot(a,a));
const unit=a=>a.map(x=>x/norm(a));
function eig(A){let n=A.length,V=Array.from({length:n},(_,i)=>Float64Array.from({length:n},(_,j)=>+(i===j)));
for(let it=0;it<80;it++){let mx=0;for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){let a=A[p][q];mx=Math.max(mx,Math.abs(a));if(Math.abs(a)<1e-14)continue;let z=(A[q][q]-A[p][p])/(2*a),u=Math.sign(z||1)/(Math.abs(z)+Math.hypot(1,z)),c=1/Math.hypot(1,u),s=c*u;
A[p][p]-=u*a;A[q][q]+=u*a;A[p][q]=A[q][p]=0;
for(let k=0;k<n;k++){if(k!==p&&k!==q){let x=A[k][p],y=A[k][q];A[k][p]=A[p][k]=c*x-s*y;A[k][q]=A[q][k]=s*x+c*y;}let x=V[k][p],y=V[k][q];V[k][p]=c*x-s*y;V[k][q]=s*x+c*y;}}
if(mx<1e-12)break;}return Array.from({length:n},(_,j)=>({e:A[j][j],v:Float64Array.from(V,r=>r[j])})).sort((a,b)=>a.e-b.e);}
function lanczos(H,b,m=110){let Q=[unit(b)],d=[],sub=[],last=0;for(let k=0;k<m;k++){let z=H(Q[k]);d.push(dot(z,Q[k]));for(let j=0;j<=k;j++){let w=dot(z,Q[j]);for(let i=0;i<z.length;i++)z[i]-=w*Q[j][i];}for(let j=0;j<=k;j++){let w=dot(z,Q[j]);for(let i=0;i<z.length;i++)z[i]-=w*Q[j][i];}last=norm(z);if(last<1e-11||k===m-1)break;sub.push(last);Q.push(z.map(x=>x/last));}
let A=d.map((x,i)=>Float64Array.from(d,(_,j)=>i===j?x:Math.abs(i-j)===1?sub[Math.min(i,j)]:0));return eig(A).map(o=>({...o,w:o.v[0]**2,res:Math.abs(o.v.at(-1)*last),lift:()=>Float64Array.from(b,(_,i)=>Q.reduce((s,q,j)=>s+q[i]*o.v[j],0))}));}


function tetra(R,U,K,q,dt=null){let n=2*R+1,V=n**3,states=Array.from({length:V},(_,i)=>[Math.floor(i/n**2)-R,Math.floor(i/n)%n-R,i%n-R]),id=z=>z.some(x=>Math.abs(x)>R)?-1:((z[0]+R)*n+z[1]+R)*n+z[2]+R,loops=[[1,-1,1],[1,0,0],[0,1,0],[0,0,1]],diag=states.map(z=>{let [a,b,c]=z,dv=[-a-b,a-c,b+c],e=dv.map((x,i)=>x-q[i]);return U/2*(dot(z,z)+dot(e,e));});
let H;
if(dt===null){let rows=states.map(z=>loops.flatMap(l=>[-1,1].map(s=>id(z.map((x,i)=>x+s*l[i])))).filter(i=>i>=0));H=x=>Float64Array.from(x,(v,i)=>diag[i]*v-K/2*rows[i].reduce((s,j)=>s+x[j],0));}
else {let w=K*dt/2,map=new Map([["0,0,0",1]]);for(let l of loops){let out=new Map;for(let [key,v] of map){let a=key.split(",").map(Number);for(let m=-3;m<=3;m++){let k=a.map((x,i)=>x+m*l[i]).join(),z=v*w**(m*m);out.set(k,(out.get(k)||0)+z);}}map=out;}let shifts=[...map].map(([k,v])=>[k.split(",").map(Number),v]).filter(a=>a[1]>1e-15),d=diag.map(v=>Math.exp(-dt*v/2)),rows=states.map(z=>shifts.map(([a,v])=>[id(z.map((x,i)=>x+a[i])),v]).filter(a=>a[0]>=0));H=x=>Float64Array.from(x,(v,i)=>(v-d[i]*rows[i].reduce((s,[j,w])=>s+w*d[j]*x[j],0))/dt);}
let seed=Float64Array.from(states,z=>Math.exp(-dot(z,z)/4)),ev=lanczos(H,seed,Math.min(120,V))[0],v=unit(ev.lift()),res=norm(H(v).map((x,i)=>x-ev.e*v[i])),E=dt===null?ev.e:-Math.log(1-dt*ev.e)/dt,bound=v.reduce((s,x,i)=>s+x*x*+states[i].some(a=>Math.abs(a)===R),0);return {E,res,bound,v,states,id};}

function flux(R,K){let g=tetra(R,1,K,[0,0,0]),{states,id,v}=g,loops=[[1,-1,1],[1,0,0],[0,1,0],[0,0,1]],diag=states.map(z=>{let [a,b,c]=z,d=[-a-b,a-c,b+c];return (dot(z,z)+dot(d,d))/2;});let rows=states.map(z=>loops.flatMap(l=>[-1,1].map(s=>id(z.map((x,i)=>x+s*l[i])))).filter(i=>i>=0)),H=x=>Float64Array.from(x,(v,i)=>diag[i]*v-K/2*rows[i].reduce((s,j)=>s+x[j],0));return {R,K,ground:g.E,bound:g.bound,harmonic:2*Math.sqrt(K),probes:loops.slice(0,2).map(l=>{let b=Float64Array.from(v,(_,i)=>{let a=id(states[i].map((x,j)=>x-l[j])),b=id(states[i].map((x,j)=>x+l[j]));return ((a<0?0:v[a])-(b<0?0:v[b]))/2;}),r=lanczos(H,b,120),w=dot(b,b);return {weight:w,peak:r.filter(x=>x.w>1e-6).sort((a,b)=>b.w-a.w).slice(0,4).map(x=>[x.e-g.E,x.w,x.res])};})};}

console.log(JSON.stringify([[4,0],[4,.3],[4,1],[4,3],[6,8]].map(q=>flux(...q)),null,2));

