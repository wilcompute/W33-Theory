// Exact finite K4 certificate. Run: node verify.mjs
import assert from 'node:assert/strict';
const a=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],edges=[],pairs=[];
for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
  edges.push(a[i].map((v,k)=>v-a[j][k]));pairs.push([i,j]);
}
const det=(a,b,c)=>a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]);
const terms=[];
for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)for(let k=j+1;k<6;k++){
  const v=det(edges[i],edges[j],edges[k]);
  assert([0,16,-16].includes(v));terms.push({indices:[i,j,k],det:v});
}
const trees=terms.filter(t=>t.det);assert.equal(trees.length,16);
const H=Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>-edges[i].reduce((s,v,k)=>s+v*edges[j][k],0)));
const F=Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>trees.filter(t=>t.indices.includes(i)&&t.indices.includes(j)).length/16-1/4));
let checks=0;
for(let i=0;i<6;i++)for(let j=0;j<6;j++){
  assert.equal(H[i].reduce((s,v,k)=>s+v*H[k][j],0),-16*H[i][j] || 0);
  assert.equal(F[i][j],(i===j?1/2:0)-H[i][j]**2/256);
  checks+=2;
}
const collisions=[];
for(let p=0;p<100;p++){
  const u=edges.map((_,i)=>(p*13+i*17+i*i*p)%19-9);
  const z=p===0?edges.map(()=>1):edges.map((_,i)=>1+(p*7+i*11+i*i)%13);
  let T=0n,E2=0n,B=0n,d2=0n,Tsq=0n;
  for(const {indices} of trees){
    const w=indices.reduce((s,i)=>s*BigInt(z[i]),1n);
    const S=indices.reduce((s,i)=>s+BigInt(u[i]),0n);
    const R=indices.reduce((s,i)=>s+BigInt(u[i]**2),0n);
    T+=w;Tsq+=w*w;E2+=w*S*S;B+=w*R;
    for(const i of indices)for(const j of indices)if(i!==j)d2+=w*BigInt(u[i]*u[j]);
  }
  assert.equal(d2,E2-B);assert(16n*Tsq>=T*T);
  if(p===0)assert.equal(16n*Tsq,T*T);
  checks+=2; collisions.push(Number(Tsq)/Number(T*T));
}
console.log(JSON.stringify({trees:trees.length,terms,H,F,checks,collision_min:Math.min(...collisions),collision_max:Math.max(...collisions),uniform_double_match:1/256,uniform_relative_amplitude:1/16},null,2));
