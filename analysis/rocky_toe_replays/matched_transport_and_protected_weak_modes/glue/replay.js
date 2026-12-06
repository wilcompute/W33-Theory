'use strict';
const A=[...Array(8).keys()];
function perm(a){return a.length?a.flatMap(x=>perm(a.filter(y=>x!==y)).map(r=>[x,...r])):[[]];}
const P=perm([0,1,2,3]), ids=new Map(P.map((p,i)=>[p.join(''),i])), W=[...P.keys()], id=0;
const M=P.map(p=>P.map(q=>ids.get(q.map(i=>p[i]).join('')))), inv=M.map(row=>row.indexOf(id));
const can=x=>Math.min(x,x^15);
const act=(p,a)=>can(P[p].reduce((b,z,i)=>b|(((a>>i)&1)<<z),0));
const mod=x=>(x%3+3)%3;
const T=new Set(A.slice(0,0));for(let x=0;x<3;x++)for(let y=0;y<3;y++)T.add([x,y,mod(x+y),mod(x+2*y)].join(''));
const c=P.map(p=>{
  const v=A.filter(a=>[...T].every(w=>T.has(p.map((_,i)=>mod((a>>i&1?-1:1)*Number(w[p.indexOf(i)]))).join(''))));
  if(v.length!==1)throw Error('tetracode');return v[0];
});
let cog=0;for(const p of W)for(const q of W){if(c[M[p][q]]!==(c[p]^act(p,c[q])))throw Error('cocycle');cog++;}
const C=W.filter(p=>!c[p]), g=C[1], exp=new Map([[0,0],[g,1],[M[g][g],2]]), sec=A.map(y=>c.indexOf(y));
const roots=[[1,0],[0,1],[-1,-1]], out={};
const key=(a,b)=>a*24+b, raw=[];
for(const a of W)for(const b of W)if(c[a]===c[b])raw.push([a,b]);
let equiv=0, gateChecks=0, comparatorViolation=null;
for(const p of W)for(const h of W)for(const a of W){
  const hp=M[M[h][p]][inv[h]];
  if(M[hp][M[h][a]]!==M[h][M[p][a]])throw Error('gauge equivariance');
  for(const r of C)if(M[p][M[a][r]]!==M[M[p][a]][r])throw Error('probe tag');
  equiv++;
}
for(const [a,b] of raw){
  const put=(m,k,w)=>m.set(k,(m.get(k)||0)+w);
  const expected=new Map();put(expected,key(a,b),24);
  for(const k of W)put(expected,key(M[k][a],M[k][b]),-2);
  for(const p of W){
    const pa=M[p][a],pb=M[p][b];
    if(c[pa]!==c[pb])throw Error('combined gate glue');
    if(c[pa]!==c[b]&&!comparatorViolation)comparatorViolation=[p,a,b];
    const actual=new Map();put(actual,key(M[inv[p]][pa],M[inv[p]][pb]),24);
    for(const k of W)put(actual,key(M[inv[p]][M[k][a]],M[inv[p]][M[k][b]]),-2);
    const keys=new Set([...actual.keys(),...expected.keys()]);
    for(const z of keys)if((actual.get(z)||0)!==(expected.get(z)||0))throw Error('ancilla return');
    gateChecks++;
  }
}
for(let j=0;j<3;j++)for(let k=0;k<3;k++){
  for(const y of A)for(const z of A){
    const sum=[0,0];
    for(const p of W){
      const lift=M[p][sec[y]], yp=c[lift];
      if(yp!==z)continue;
      const q=exp.get(M[inv[sec[yp]]][lift]), v=roots[mod((j-k)*q)];
      sum[0]+=v[0];sum[1]+=v[1];
    }
    if(sum[0]!==(j===k?3:0)||sum[1])throw Error('vacuum projector');
  }
  out[j+','+k]=j===k?1:0;
}

const assert=require('node:assert/strict');
const chainKey=(p,s,a,b)=>((p*3+s)*24+a)*24+b;
let chains=0,flatMiddle=0,badMiddle=0;
const seen=new Set;
for(const p of W)for(const a of W)for(const b of W){
  const pa=M[p][a],pb=M[p][b];
  const labels=[[p,0,a,b],[p,1,pa,b],[p,2,pa,pb]];
  for(const label of labels){
    const v=chainKey(...label);
    assert(!seen.has(v),'transport chains must partition full space'); seen.add(v);
  }
  if(c[a]!==c[b])continue;
  assert.equal(c[pa],c[pb]);
  chains++;
  if(c[pa]===c[b])flatMiddle++;else badMiddle++;
}
assert.equal(seen.size,3*24**3);
assert.deepEqual([chains,flatMiddle,badMiddle],[1728,216,1512]);
const rows=[];
let transferResidual=0, maxIntermediateCheck=0;
const D=1;
for(const r of [1,2,3,4,8,16]){
 const n=2*r+1,k=2*r*(r+1),m=k+1,T=2*k*Math.PI/D,J=n*D/(2*Math.sqrt(2)*k);
 assert.equal(n*n+k*k,m*m);
 assert.equal(n%2,1);assert.equal((m+k)%2,1);
 for(const d of [0,D]){
   const Om=Math.hypot(Math.sqrt(2)*J,d/2);
   const x=Om*T,cs=Math.cos(x),sn=Math.sin(x),p=d*T/2;
   // Bright survival, including the dynamical phase.
   const br=Math.cos(p)*cs+Math.sin(p)*sn*d/(2*Om);
   const bi=Math.cos(p)*sn*d/(2*Om)-Math.sin(p)*cs;
   const a0res=Math.hypot((br+1)/2,bi/2);
   const a2res=Math.hypot((br-1)/2+1,bi/2);
   const a1res=J/Om*Math.abs(sn);
   transferResidual=Math.max(transferResidual,a0res,a1res,a2res);
   if(d){
     const tFirst=Math.PI/(2*Om);
     const prob=7/8*(J/Om)**2*Math.sin(Om*tFirst)**2;
     maxIntermediateCheck=Math.max(maxIntermediateCheck,Math.abs(prob-7*n*n/(16*m*m)));
   }
 }
 rows.push({r,n,k,m,J_over_Delta:J,Delta_T:2*k*Math.PI,wrongGluePeak:7*n*n/(16*m*m),endpointWrongGlue:0});
}
assert(transferResidual<2e-12);
assert(maxIntermediateCheck<1e-14);
console.log(JSON.stringify({cocycle:cog,rawMicrostates:raw.length,fullDirectSumSize:seen.size,chains,flatMiddle,badMiddle,finiteGlue:{rows,transferResidual,maxIntermediateCheck},probeVacuumRanks:out,gaugeEquivarianceChecks:equiv,reflectionAmplitudeChecks:gateChecks},null,2));

