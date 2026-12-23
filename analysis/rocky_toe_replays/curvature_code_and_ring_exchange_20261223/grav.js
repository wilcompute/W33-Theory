function run(){
const assert=(x,m='assert')=>{if(!x)throw Error(m)};
const range=n=>Array.from({length:n},(_,i)=>i), z=(n,m)=>range(n).map(()=>Array(m).fill(0)), eye=n=>z(n,n).map((r,i)=>r.map((x,j)=>+(i===j))), tr=A=>A[0].map((_,j)=>A.map(r=>r[j])), mm=(A,B)=>A.map(r=>tr(B).map(c=>r.reduce((s,x,i)=>s+x*c[i],0))), add=(A,B,a=1,b=1)=>A.map((r,i)=>r.map((x,j)=>a*x+b*B[i][j])), scale=(A,a)=>A.map(r=>r.map(x=>a*x)), stack=(A,B)=>A.map((r,i)=>r.concat(B[i])), norm=A=>Math.max(...A.flat().map(Math.abs)), dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const coords=[[0,0],[1,1],[2,2],[0,1],[0,2],[1,2]], basis=coords.map(([i,j])=>{let A=z(3,3);A[i][j]=A[j][i]=1;return A}), enc=X=>coords.map(([i,j])=>X[i][j]), op=f=>tr(basis.map(X=>enc(f(X)))), row=f=>[basis.map(X=>f(X))], rank=(A,q)=>{let a=A.map(r=>r.map(x=>((x%q)+q)%q)),n=0;for(let j=0;j<a[0].length;j++){let k=a.findIndex((r,i)=>i>=n&&r[j]);if(k<0)continue;[a[n],a[k]]=[a[k],a[n]];let inv=range(q).find(x=>x*a[n][j]%q===1);a[n]=a[n].map(x=>x*inv%q);for(let i=0;i<a.length;i++)if(i!==n){let v=a[i][j];a[i]=a[i].map((x,l)=>((x-v*a[n][l])%q+q)%q)}n++;if(n===a.length)break;}return n;};
let tests=0, hist={}, characteristic=[];
for(let prime of [3,5,7,11]){
let h={};
for(let x=0;x<prime;x++)for(let y=0;y<prime;y++)for(let zz=0;zz<prime;zz++){
let p=[x,y,zz],r=dot(p,p);if(!r&&!x&&!y&&!zz)continue;
let R=[[0,-zz,y],[zz,0,-x],[-y,x,0]],L=op(X=>add(mm(R,X),mm(X,R),1,-1)),E=op(X=>mm(mm(R,X),R)), K=scale(mm(E,L),-1),M=tr(basis.map(X=>mm(X,p.map(v=>[v])).flat())),C=row(X=>{let Y=mm(mm(R,X),R);return Y[0][0]+Y[1][1]+Y[2][2]}),D=tr(eye(3).map(v=>enc(add(mm(p.map(a=>[a]),[v]),mm(v.map(a=>[a]),[p]))))), W=eye(6).map((r,i)=>r.map(x=>x*(i<3?2:1))); // twice inverse metric
assert(norm(add(mm(E,L),mm(L,E),1,-1))===0);
assert(norm(add(mm(L,add(mm(L,L),eye(6),1,r)), K,1,-3))===0);
assert(norm(mm(E,D))===0);assert(norm(mm(M,E))===0);assert(norm(mm(C,L))===0);
assert(norm(mm(M,tr([C[0].map((v,i)=>v*(i<3?2:1))])))===0);
assert(rank(E,prime)===3 && rank(M,prime)===3 && rank(C,prime)===1 && rank(D,prime)===3);
assert(rank(stack(L,D),prime)===5);assert(rank(K,prime)===2);
let kr=Object.keys(h).length;let key=String(r%prime===0?'null':'nonnull');h[key]=(h[key]||0)+1;
if(r%prime===0){assert(rank(mm(K,K),prime)===0);}else{assert(rank(mm(K,K),prime)===2);}
tests++;
}characteristic.push({prime,...h});
}
// Exact lattice collision Ward obstruction on R=9: P(k)=.5 grad (sum sin² + (sum(1-cos))²/3), momenta k=a p/R.
let R=9,pts=[];for(let i=-R;i<=R;i++)for(let j=-R;j<=R;j++)for(let k=-R;k<=R;k++)if(i*i+j*j+k*k===R*R)pts.push([i,j,k]);
let pairs=new Map();for(let i=0;i<pts.length;i++)for(let j=i;j<pts.length;j++){let key=pts[i].map((v,l)=>v+pts[j][l]).join(',');if(!pairs.has(key))pairs.set(key,[]);pairs.get(key).push([i,j]);}
const grad=(p,a)=>{let k=p.map(x=>a*x/R),w=k.reduce((s,t)=>s+1-Math.cos(t),0);return k.map(t=>Math.sin(t)*Math.cos(t)+w*Math.sin(t)/3)};
const cubic=p=>p.map(x=>-2*x*x*x); // shell-specific 3R³ times cubic leading defect, linear term cancels
let collisions=0,violating=0,maxC=0,witness=null,records=[], exactEnergyCollisions=0,exactEnergyViolating=0,exactEnergyWitness=null, exactMax=0;const signature=p=>p.map(Math.abs).sort((a,b)=>a-b).join(',');const pairSig=(u,v)=>[signature(u),signature(v)].sort().join(';');
for(let pp of pairs.values())for(let i=0;i<pp.length;i++)for(let j=i+1;j<pp.length;j++){
let [u,v]=pp[i].map(k=>pts[k]),[x,y]=pp[j].map(k=>pts[k]),d=cubic(u).map((z,l)=>z+cubic(v)[l]-cubic(x)[l]-cubic(y)[l]);collisions++;if(pairSig(u,v)===pairSig(x,y)){exactEnergyCollisions++;if(d.some(Boolean)){exactEnergyViolating++;if(dot(d,d)>exactMax){exactMax=dot(d,d);exactEnergyWitness=[u,v,x,y,d]}}}if(d.some(Boolean)){violating++;let b=dot(d,d);if(b>maxC){maxC=b;witness=[u,v,x,y,d]}}
}
assert(exactEnergyViolating>0);for(let a of [.5,.25,.125,.0625,.03125]){let [u,v,x,y,d]=exactEnergyWitness,err=grad(u,a).map((z,l)=>z+grad(v,a)[l]-grad(x,a)[l]-grad(y,a)[l]), rel=err.map(z=>z/a**3);records.push({a,scaled:rel,norm:Math.sqrt(dot(err,err)),pred:d.map(z=>z/(3*R**3))})}
assert(violating>0);assert(Math.max(...records.at(-1).scaled.map((x,i)=>Math.abs(x-records.at(-1).pred[i])))<.001);
return {filter:{tests,characteristic},ward:{R,velocities:pts.length,collisions,violating,maxC,witness,exactEnergyCollisions,exactEnergyViolating,exactEnergyWitness,exactMax,records}};
}
if(typeof module!=='undefined'&&module.exports){module.exports=run;if(require.main===module)console.log(JSON.stringify(run(),null,2));}