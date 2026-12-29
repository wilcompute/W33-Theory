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

function test(mu,kind='diamond'){
let ed=[[0,1],[1,2],[0,2],[2,3],[0,3]];if(kind==='tetra')ed.push([1,3]);let n=ed.length,N=3**n,b=ed.map((_,i)=>3**i);
let states=[],charge=[],ids=new Map();
for(let k=0;k<N;k++){let e=b.map(x=>Math.floor(k/x)%3-1),d=[0,0,0,0];ed.forEach(([a,c],i)=>{d[a]-=e[i];d[c]+=e[i]});if(d.some(x=>Math.abs(x)>1))continue;ids.set(k,states.length);states.push({k,e,d});charge.push(d.reduce((a,x)=>a+Math.abs(x),0));}
let A=states.map(({k,e},i)=>Float64Array.from(states,(_,j)=>+(i===j)*mu*charge[i]));for(let i=0;i<states.length;i++){let {k,e}=states[i];for(let j=0;j<n;j++)for(let s of [-1,1]){if(Math.abs(e[j]+s)>1)continue;let q=ids.get(k+s*b[j]);if(q!==undefined)A[i][q]=-1;}}
let A0=A.map(v=>v.slice()),ev=eig(A),res=Math.max(...ev.map(o=>norm(Float64Array.from(A0,(r,i)=>dot(r,o.v)-o.e*o.v[i])))),g=ev[0].v,ground=g.reduce((s,x,i)=>s+x*x*charge[i],0),neutral=g.reduce((s,x,i)=>s+x*x*+(charge[i]===0),0);
let flux=l=>{let v=new Float64Array(states.length);for(let i=0;i<states.length;i++){let {k,e}=states[i];for(let s of [-1,1]){if(e.some((x,j)=>Math.abs(x+s*l[j])>1))continue;let j=ids.get(k+s*dot(b,l));if(j!==undefined)v[j]+=s*g[i]/2;}}return v;};
let l1=[1,1,-1,0,0],l2=[0,0,1,1,-1];if(n===6){l1.push(0);l2.push(0);}let u=flux(l1),v=flux(l2);
let spec=q=>{let W=dot(q,q);let modes=ev.map(e=>[e.e-ev[0].e,dot(e.v,q)**2/W]);return {W,peak:modes.sort((a,b)=>b[1]-a[1]).slice(0,3),mean:modes.reduce((s,[x,w])=>s+x*w,0)};};
return {kind,mu,N:states.length,res,ground:ev[0].e,gap:ev[1].e-ev[0].e,charge:ground,neutral,flux1:spec(u.map((x,i)=>x+v[i])),flux2:spec(u.map((x,i)=>x-v[i]))};}

console.log(JSON.stringify([0,.1,1,4,20].map(x=>test(x)).concat([0,1,4].map(x=>test(x,'tetra'))),null,2));

