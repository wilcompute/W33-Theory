// Node.js standalone. Euclidean dual-face torsion and fixed-boundary curved Regge refinement.
const pi=Math.PI,A=[0,0,0,0],B=[1,0,0,0],C=[0,1,0,0];
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),sub=(a,b)=>a.map((x,i)=>x-b[i]);
const mag=a=>Math.sqrt(dot(a,a)),key=a=>[...a].sort((x,y)=>x-y).join(",");
const clamp=x=>Math.max(-1,Math.min(1,x));
function inv(M){
 const n=M.length,K=M.map((a,i)=>[...a,...a.map((_,j)=>+(i===j))]);
 for(let i=0;i<n;i++){
  let p=i;for(let j=i+1;j<n;j++)if(Math.abs(K[j][i])>Math.abs(K[p][i]))p=j;
  [K[i],K[p]]=[K[p],K[i]];
  if(Math.abs(K[i][i])<1e-13)throw Error("degenerate");
  const a=K[i][i];K[i]=K[i].map(x=>x/a);
  for(let j=0;j<n;j++)if(i!==j){const b=K[j][i];K[j]=K[j].map((x,k)=>x-b*K[i][k]);}
 }
 return K.map(r=>r.slice(n));
}
function calc(al,r,p){
 const tets=new Map,tri=new Map,edges=new Map;
 const facets=p?[[7,0,1],[7,1,2],[7,2,0]]:[[0,1,2]];
 let shared=0;
 for(let w=0;w<4;w++){
  const next=(w+1)%4,u=3+w,v=3+next;
  const x={0:A,1:B,2:C,[u]:[0,0,r[w],0],[v]:[0,0,r[next]*Math.cos(al[w]),r[next]*Math.sin(al[w])],7:p};
  for(const f of facets){
   const cell=[...f,u,v];
   const E=cell.slice(1).map(i=>sub(x[i],x[cell[0]]));
   const m=E[0].map((_,i)=>E.map(y=>y[i])),g=inv(m);
   const g0=g[0].map((_,j)=>-g.reduce((s,row)=>s+row[j],0));const G=[g0,...g];
   for(const i of cell){const k=key(cell.filter(j=>i!==j));tets.set(k,1+(tets.get(k)||0));}
   for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){
    const e=key([cell[i],cell[j]]), d=dot(sub(x[cell[i]],x[cell[j]]),sub(x[cell[i]],x[cell[j]]));
    if(edges.has(e))shared=Math.max(shared,Math.abs(d-edges.get(e)));else edges.set(e,d);
    const face=cell.filter((_,k)=>k!==i&&k!==j), k=key(face);
    const a=sub(x[face[1]],x[face[0]]),b=sub(x[face[2]],x[face[0]]);
    const ar=.5*Math.sqrt(dot(a,a)*dot(b,b)-dot(a,b)**2);
    const angle=Math.acos(clamp(-dot(G[i],G[j])/(mag(G[i])*mag(G[j]))));
    if(!tri.has(k))tri.set(k,{area:ar,sum:0,face});tri.get(k).sum+=angle;
   }
  }
 }
 const bd=[...tets].filter(([,z])=>z===1).map(([k])=>k.split(",").map(Number));
 let bulk=0,boundary=0,newFlat=0,hingeArea=0,hingeError=0;
 const deficit=2*pi-al.reduce((a,b)=>a+b,0);
 for(const {area,sum,face} of tri.values()){
  const bdFace=bd.some(f=>face.every(i=>f.includes(i)));
  if(bdFace)boundary+=area*(pi-sum);
  else{
   const d=2*pi-sum;
   bulk+=area*d;
   if(face.every(i=>i<=2||i===7)){hingeArea+=area;hingeError=Math.max(hingeError,Math.abs(d-deficit));}
   else newFlat=Math.max(newFlat,Math.abs(d));
  }
 }
 return {bulk,boundary,total:bulk+boundary,hingeArea,hingeError,maxNewFlatDeficit:newFlat,maxSharedLengthMismatch:shared,boundaryKeys:bd.map(key).sort().join(";")};
}
const c=19/181,s=180/181,alpha=Math.atan2(s,c),base=[alpha,alpha,alpha,alpha],rad=[1,1,1,1];
const eta=[.05,-.08,.03,.04],dst=base.map((x,i)=>x+eta[(i+1)%4]-eta[i]);
const rr=[1.13,.91,1.04,.98];
const b0=calc(base,rad),points=[[.2,.3,0,0],[.3,.5,0,0],[.07,.09,0,0]];
const cases=points.map(p=>calc(base,rad,p));
const moved=calc(dst,rr);
for(const v of cases)if(Math.abs(v.total-b0.total)>1e-11||v.maxNewFlatDeficit>1e-11||v.hingeError>1e-11||v.boundaryKeys!==b0.boundaryKeys)throw Error("refinement failure "+JSON.stringify(v));
const d=2*pi-4*alpha,hc=Math.cos(4*alpha),hs=Math.sin(4*alpha);
const anchor=[3/5,-2/7],HV=[hc*anchor[0]-hs*anchor[1],hs*anchor[0]+hc*anchor[1]],b=sub(anchor,HV);
const rigidNorm=Math.hypot(hc-1,hs);
if(Math.abs(rigidNorm-2*Math.abs(Math.sin(d/2)))>1e-14||moved.maxSharedLengthMismatch>1e-14||moved.hingeError>1e-13)throw Error("monodromy failure");
const D=181n**4n;
const Hreal=(19n**4n-6n*19n**2n*180n**2n+180n**4n);
const Himag=4n*19n*180n*(19n**2n-180n**2n);
if(Hreal**2n+Himag**2n!==D**2n)throw Error("exact rotation");
const summarize=({boundaryKeys,...rest})=>rest;
console.log(JSON.stringify({d,exactHolonomy:[Hreal.toString()+"/"+D.toString(),Himag.toString()+"/"+D.toString()],b,rigidNorm,reference:summarize(b0),refinements:cases.map(summarize),externalMoved:summarize(moved)},null,2));
function calcPerturbedLengths(al,r,p,u2){
 const tets=new Map,tri=new Map,edges=new Map;
 const facets=p?[[7,0,1],[7,1,2],[7,2,0]]:[[0,1,2]];
 let shared=0;
 for(let w=0;w<4;w++){
  const next=(w+1)%4,u=3+w,v=3+next;
  const x={0:A,1:B,2:C,[u]:[0,0,r[w],0],[v]:[0,0,r[next]*Math.cos(al[w]),r[next]*Math.sin(al[w])],7:p};
  for(const f of facets){
   const cell=[...f,u,v];
   const d2=(a,b)=>dot(sub(x[a],x[b]),sub(x[a],x[b]))+(a!==b&&(a===7||b===7)?u2:0);
   const ed=cell.slice(1),D=inv(ed.map(i=>ed.map(j=>(d2(cell[0],i)+d2(cell[0],j)-d2(i,j))/2)));
   const inner=(i,j)=>i&&j?D[i-1][j-1]:(i||j)?-D.reduce((s,row)=>s+row[(i||j)-1],0):D.flat().reduce((a,b)=>a+b,0);
   for(const i of cell){const k=key(cell.filter(j=>i!==j));tets.set(k,1+(tets.get(k)||0));}
   for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){
    const e=key([cell[i],cell[j]]), d=d2(cell[i],cell[j]);
    if(edges.has(e))shared=Math.max(shared,Math.abs(d-edges.get(e)));else edges.set(e,d);
    const face=cell.filter((_,k)=>k!==i&&k!==j), k=key(face);
    const a=d2(face[0],face[1]),b=d2(face[0],face[2]),ab=(a+b-d2(face[1],face[2]))/2;
    const ar=.5*Math.sqrt(a*b-ab**2);
    const angle=Math.acos(clamp(-inner(i,j)/Math.sqrt(inner(i,i)*inner(j,j))));
    if(!tri.has(k))tri.set(k,{area:ar,sum:0,face});tri.get(k).sum+=angle;
   }
  }
 }
 const bd=[...tets].filter(([,z])=>z===1).map(([k])=>k.split(",").map(Number));
 let bulk=0,boundary=0,newFlat=0,hingeArea=0,hingeError=0;
 const deficit=2*pi-al.reduce((a,b)=>a+b,0);
 for(const {area,sum,face} of tri.values()){
  const bdFace=bd.some(f=>face.every(i=>f.includes(i)));
  if(bdFace)boundary+=area*(pi-sum);
  else{
   const d=2*pi-sum;
   bulk+=area*d;
   if(face.every(i=>i<=2||i===7)){hingeArea+=area;hingeError=Math.max(hingeError,Math.abs(d-deficit));}
   else newFlat=Math.max(newFlat,Math.abs(d));
  }
 }
 return {bulk,boundary,total:bulk+boundary,hingeArea,hingeError,maxNewFlatDeficit:newFlat,maxSharedLengthMismatch:shared,boundaryKeys:bd.map(key).sort().join(";")};
}

const grad=[1e-3,1e-4,1e-5].map(u2=>({u2,dSdU:(calcPerturbedLengths(base,rad,points[0],u2).total-calcPerturbedLengths(base,rad,points[0],-u2).total)/(2*u2)}));
const exact=37*d/12;
if(Math.abs(grad[2].dSdU-exact)>5e-7)throw Error("off-shell derivative mismatch");
console.log(JSON.stringify({reggeOffShellInternalDerivative:exact,centralDifference:grad},null,2));
const m=.0001,p0=points[0],F=(x,y,u)=>calcPerturbedLengths(base,rad,[x,y,0,0],u).total;
const mix=(i)=>{
 const xp=p0.slice(),xm=p0.slice();xp[i]+=m;xm[i]-=m;
 return (F(xp[0],xp[1],m)-F(xp[0],xp[1],-m)-F(xm[0],xm[1],m)+F(xm[0],xm[1],-m))/(4*m*m);
};
const mixed=[mix(0),mix(1)],mixedExact=[-17*d/4,-7*d/9];
if(mixed.some((x,i)=>Math.abs(x-mixedExact[i])>5e-5))throw Error("mixed Ward coefficient mismatch");
console.log(JSON.stringify({mixedWardSlope:mixed,mixedExact,step:m},null,2));
