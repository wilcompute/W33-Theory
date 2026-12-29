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
function run(S,t,kind){let ed=[[0,1],[1,2],[0,2],[2,3],[0,3]];if(kind==='tetra')ed.push([1,3]);let n=ed.length,B=2*S+1,N=B**n,C=S*(S+1),p=ed.map((_,i)=>B**i);
let E=Array.from({length:N},(_,k)=>Int8Array.from(p,x=>Math.floor(k/x)%B-S)),D=E.map(e=>{let d=[0,0,0,0];ed.forEach(([a,b],i)=>{d[a]-=e[i];d[b]+=e[i]});return d}),V=D.map(d=>dot(d,d));
function step(k,i,s){let e=E[k][i];if(Math.abs(e+s)>S)return [0,0];return [k+s*p[i],Math.sqrt(1-e*(e+s)/C)];}
let rows=E.map((_,k)=>ed.flatMap((_,i)=>[step(k,i,1),step(k,i,-1)]).filter(x=>x[1]));
function H(v){return Float64Array.from(v,(x,k)=>V[k]*x-t*rows[k].reduce((a,[i,w])=>a+w*v[i],0));}
let start=Float64Array.from(E,e=>Math.exp(-dot(e,e)/4));let g=lanczos(H,start,120)[0],psi=unit(g.lift());let gres=norm(H(psi).map((x,i)=>x-g.e*psi[i]));
let loops=[[1,1,-1,0,0],[0,0,1,1,-1],[1,1,0,1,-1]];
if(kind==='tetra'){loops=loops.map(l=>[...l,0]);loops.push([1,0,0,0,-1,1]);}
function flux(v,l){let out=new Float64Array(N);for(let k=0;k<N;k++)if(v[k]!==0)for(let s of [-1,1]){let j=k,w=1;for(let i=0;i<n;i++)if(l[i]){let [q,a]=step(j,i,s*l[i]);j=q;w*=a;if(!w)break;}if(w)out[j]+=s*w*v[k]/2;}return out;}
function spec(v){let W=dot(v,v),r=lanczos(H,v,120);let low=r.filter(o=>o.e-g.e<.5);return {W,low:low.filter(o=>o.w>1e-8).map(o=>[o.e-g.e,o.w,o.res]),charge:r.filter(o=>o.e-g.e>1&&o.e-g.e<3).reduce((s,o)=>s+o.w,0),total:r.reduce((s,o)=>s+o.w,0),energyMoment:dot(v,H(v))/W-g.e};}
let vectors=loops.map(l=>flux(psi,l));
let modes=[spec(vectors[0].map((x,i)=>x+vectors[1][i])),spec(vectors[0].map((x,i)=>x-vectors[1][i])),spec(vectors[2])];
let charge=spec(psi.map((x,i)=>x*(D[i][0]-D[i][2])));
let z=E.findIndex(a=>a[0]===1&&a.slice(1).every(x=>!x));let pair=Float64Array.from(E,(_,i)=>+(i===z));let ps=spec(pair); // even & odd; charge sector projection not enforced
return {S,t,kind,N,g:gres,ground:g.e,pairEnergy:ps.energyMoment,pairBandWeight:ps.charge,groundCharge:psi.reduce((s,x,i)=>s+x*x*V[i],0),modes,charge,onePairHops:rows[z].filter(([i,w])=>V[i]===2).length};}

const runs=[[1,.01,'diamond'],[1,.02,'diamond'],[1,.04,'diamond'],[1,.02,'tetra']]; if(process.argv.includes('--include-rejected')) runs.push([2,.02,'diamond']); for(const q of runs)console.log(JSON.stringify(run(...q)));

