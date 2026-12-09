function info(){
 const ck=(x,m)=>{if(!x)throw Error(m)},mod=x=>(x%3+3)%3,vec=Array.from({length:81},(_,i)=>Array.from({length:4},(_,j)=>Math.floor(i/3**j)%3)),key=x=>x.join(""),idx=new Map(vec.map((x,i)=>[key(x),i])),add=(a,b)=>a.map((x,i)=>mod(x+b[i])),mul=(a,k)=>a.map(x=>mod(x*k)),sym=(a,b)=>mod(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1]),dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0)),rep=a=>{let k=a.find(x=>x);return k===2?mul(a,2):a},P=vec.filter(a=>a.find(x=>x)===1),pi=new Map(P.map((a,i)=>[key(a),i])),row=(a)=>{let r=Array(40).fill(0);if(a.some(x=>x))r[pi.get(key(rep(a)))]=a.find(x=>x);return r};
 const rows=[],planes=new Map();for(let a of vec)for(let b of vec)if(sym(a,b)===0){let c=add(a,b),A=row(a),B=row(b),C=row(c);rows.push(A.map((x,i)=>mod(x+B[i]-C[i])));let pts=new Set();for(let i=0;i<3;i++)for(let j=0;j<3;j++)pts.add(idx.get(key(add(mul(a,i),mul(b,j)))));if(pts.size===9){let v=[...pts].sort((x,y)=>x-y);planes.set(v.join(","),{a,b,v})}}
 function rank(M,p){let A=M.map(r=>r.map(x=>(x%p+p)%p)),n=0;for(let j=0;j<A[0].length;j++){let i=n;while(i<A.length&&!A[i][j])i++;if(i===A.length)continue;[A[i],A[n]]=[A[n],A[i]];let z=1;while(z*A[n][j]%p!==1)z++;for(let k=j;k<A[n].length;k++)A[n][k]=A[n][k]*z%p;for(let i=n+1;i<A.length;i++){let z=A[i][j];if(z)for(let k=j;k<A[i].length;k++)A[i][k]=(A[i][k]-z*A[n][k]+p*p)%p;}n++;}return n}
 const r=rank(rows,3);ck(r===36&&planes.size===40,"global sections");
 const incidence=[];for(let {a,b} of planes.values())for(let x=0;x<3;x++)for(let y=0;y<3;y++)incidence.push(vec.map(v=>Number(dot(a,v)===x&&dot(b,v)===y)));
 const gram=Array.from({length:81},(_,i)=>Array.from({length:81},(_,j)=>incidence.reduce((s,r)=>s+r[i]*r[j],0)));
 ck(gram.every((r,i)=>r.every((v,j)=>v===(i===j?40:4))),"Gram");
 // Wigner of strange qutrit (|1>-|2>)/sqrt2 times |0> : integer units 1/18.
 // q coords first two, p coords last two. single W = -1/3 at origin, 1/6 elsewhere.
 const W=vec.map(v=>v[1]!==0?0:(v[0]===0&&v[2]===0?-2:1)), probs=incidence.map(r=>r.reduce((s,x,i)=>s+x*W[i],0));
 ck(W.reduce((s,x)=>s+x,0)===18&&Math.min(...probs)>=0,"physical marginals");
 const recovered=vec.map((v,i)=>incidence.reduce((s,r,j)=>s+r[i]*probs[j],0)-72);
 ck(recovered.every((x,i)=>x===36*W[i]),"inverse");
 return {points:P.length,contexts:planes.size,compatibilityRows:rows.length,rank:r,globalKeys:3**(40-r),marginalRows:incidence.length,gramDiag:40,gramOffdiag:4,negativeWignerPoints:W.filter(x=>x<0).length,negativeMass:-W.filter(x=>x<0).reduce((s,x)=>s+x,0)/18,minimumWigner:Math.min(...W)/18,depolarizingThreshold:0.9,probabilityHistogram:probs.reduce((m,x)=>(m[x]=(m[x]||0)+1,m),{}),WignerNumerators:W};
}
function gravity(){
 const ck=(x,m)=>{if(!x)throw Error(m)},pairs=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)pairs.push([i,j]);let entries=[];for(let i=0;i<6;i++)for(let j=i;j<6;j++)if(!(i===2&&j===3))entries.push([i,j]);
 const row=(u,v)=>{let b=pairs.map(([i,j])=>u[i]*v[j]-u[j]*v[i]);return entries.map(([i,j])=>(i===j?1:2)*b[i]*b[j]+(i===0&&j===5?-2*b[2]*b[3]:i===1&&j===4?2*b[2]*b[3]:0))};
 // Bianchi R01,23 - R02,13 + R03,12=0.
 const e=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>Number(i===j))),vel=[];for(let x=-1;x<=1;x++)for(let y=-1;y<=1;y++)for(let z=-1;z<=1;z++)vel.push([2,x,y,z]);vel.sort((a,b)=>a.slice(1).reduce((s,x)=>s+x*x,0)-b.slice(1).reduce((s,x)=>s+x*x,0));
 const rank=A=>{if(!A.length)return 0;let M=A.map(r=>r.map(x=>(x%101+101)%101)),n=0;for(let j=0;j<20;j++){let i=n;while(i<M.length&&!M[i][j])i++;if(i===M.length)continue;[M[n],M[i]]=[M[i],M[n]];let inv=1;while(inv*M[n][j]%101!==1)inv++;for(let k=j;k<20;k++)M[n][k]=M[n][k]*inv%101;for(let i=n+1;i<M.length;i++){let z=M[i][j];for(let k=j;k<20;k++)M[i][k]=(M[i][k]-z*M[n][k]+10201)%101;}n++;}return n};
 let probes=[],M=[],progress=[];for(let u of vel){for(let i=1;i<4;i++)for(let j=i;j<4;j++){let v=e[i].map((x,k)=>x+(i===j?0:e[j][k]));let r=row(u,v);if(rank([...M,r])>M.length){M.push(r);probes.push({u,v});}}progress.push({u,rank:M.length});if(M.length===20)break;}
 ck(M.length===20,"full reconstruction");
 const truth=entries.map((_,i)=>(i*7%13)-6),obs=M.map(r=>r.reduce((s,x,i)=>s+x*truth[i],0)),A=M.map((r,i)=>[...r,obs[i]]);for(let j=0;j<20;j++){let p=j;while(p<20&&Math.abs(A[p][j])<1e-10)p++;ck(p<20,"pivot");[A[p],A[j]]=[A[j],A[p]];let z=A[j][j];A[j]=A[j].map(x=>x/z);for(let i=0;i<20;i++)if(i!==j){let z=A[i][j];A[i]=A[i].map((x,k)=>x-z*A[j][k]);}}
 let residual=Math.max(...A.map((r,i)=>Math.abs(r[20]-truth[i])));ck(residual<1e-9,"reconstruct");
 return {curvatureComponents:20,singleRestFrameRank:6,probes,progress,rankMod101:rank(M),truth,obs,residual};
}
console.log(JSON.stringify({info:info(),gravity:gravity()},null,2));
