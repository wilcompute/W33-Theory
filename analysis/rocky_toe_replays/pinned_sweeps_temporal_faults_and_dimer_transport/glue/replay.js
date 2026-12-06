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

// Analytical 3x3 propagator and full group-register composition.
const z=(x=0,y=0)=>[x,y], ca=(a,b)=>[a[0]+b[0],a[1]+b[1]], cs=(a,s)=>[a[0]*s,a[1]*s], 
cm=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], cc=a=>[a[0],-a[1]], ph=t=>[Math.cos(t),Math.sin(t)], sq=a=>a[0]**2+a[1]**2;
const I=()=>Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>z(+(i===j))));
const mm=(A,B)=>A.map(row=>B[0].map((_,j)=>row.reduce((s,a,i)=>ca(s,cm(a,B[i][j])),z())));
const plus=(A,B)=>A.map((r,i)=>r.map((v,j)=>ca(v,B[i][j])));
const op=(x,y,a)=>x.map(v=>y.map(w=>cm(a,cm(v,cc(w)))));
const e1=[z(),z(1),z()], b0=[z(Math.SQRT1_2),z(),z(Math.SQRT1_2)];
const t=8*Math.PI,hop=3/8;
function primitive(d,theta,phi,T=t){
 const b=[z(Math.SQRT1_2),z(),cs(ph(theta),Math.SQRT1_2)];
 const om=Math.hypot(hop,d/2), co=Math.cos(om*T),si=Math.sin(om*T),f=ph(-d*T/2);
 const bb=cm(f,z(co,d*si/(2*om))),ee=cm(f,z(co,-d*si/(2*om)));
 const be=cm(cm(f,z(0,-hop*si/om)),ph(phi)),eb=cm(cm(f,z(0,-hop*si/om)),ph(-phi));
 return [bb,ee,be,eb].reduce((a,v,i)=>plus(a,op([b,e1,b,e1][i],[b,e1,e1,b][i],i<2?ca(v,z(-1)):v)),I());
}
function ideal(theta){
 const b=[z(Math.SQRT1_2),z(),cs(ph(theta),Math.SQRT1_2)];
 return plus(plus(I(),op(b,b,z(-2))),op(e1,e1,z(-2)));
}
function composite(d){
 let E=I();
 for(let j=0;j<3;j++){const th=2*Math.PI*j/3;E=mm(mm(ideal(th),primitive(d,th,th)),E);}
 return mm(ideal(0),E);
}
const check=(kind)=>kind(0).map((r,i)=>r.map((a,j)=>sq(ca(a,cs(ideal(0)[i][j],-1))))).flat().reduce((s,n)=>s+n,0);
assert(check(composite)<1e-24&&check(d=>primitive(d,0,0))<1e-24);
const fixtures=[];
for(const p of W)for(const a of W)for(const b of W){
 const pa=M[p][a], pb=M[p][b];
 fixtures.push({sg:+(c[pa]!==c[b]),idx:[chainKey(p,0,a,b),chainKey(p,1,pa,b),chainKey(p,2,pa,pb)]});
}
function transport(v,A,B){
 const o=new Float64Array(v.length);
 for(const f of fixtures){
  const G=f.sg?B:A;
  for(let i=0;i<3;i++)for(let j=0;j<3;j++){
    const a=G[i][j],k=f.idx[i]*2,l=f.idx[j]*2;
    o[k]+=a[0]*v[l]-a[1]*v[l+1];o[k+1]+=a[0]*v[l+1]+a[1]*v[l];
  }
 }
 return o;
}
function refl(v){
 for(const a of W)for(const b of W){
  let x=0,y=0;
  for(const p of W){const i=2*chainKey(p,2,a,b);x+=v[i];y+=v[i+1];}
  for(const p of W){const i=2*chainKey(p,2,a,b);v[i]-=x/12;v[i+1]-=y/12;}
 }
 return v;
}
const idealTarget=(a,b)=>{const C=new Map();for(const p of W){const h=key(M[p][a],M[p][b]);C.set(h,(C.get(h)||0)-1/12);}C.set(key(a,b),(C.get(key(a,b))||0)+1);return C;};
function test(kind,e,ai,bi){
 const n=2*3*24**3,v=new Float64Array(n),a=ai,b=bi;
 for(const p of W)v[2*chainKey(p,0,a,b)]=1/Math.sqrt(24);
 const A=kind(0),B=kind(1+e);
 const mid=transport(v,A,B),out=transport(refl(mid),A,B),target=idealTarget(a,b);
 let stage=0,glue=0,good=0,fid=[0,0],norm=0;
 for(const x of W)for(const y of W){
  let rr=0,ii=0;
  for(const p of W)for(let s=0;s<3;s++){
   const i=2*chainKey(p,s,x,y),r=out[i],h=out[i+1];const p2=r*r+h*h;
   norm+=p2;if(s!==0)stage+=p2;if(c[x]!==c[y])glue+=p2;
   if(s===0){rr+=r/Math.sqrt(24);ii+=h/Math.sqrt(24);}
  }
  if(c[x]===c[y]){good+=rr*rr+ii*ii;fid=ca(fid,cs([rr,ii],target.get(key(x,y))||0));}
 }
 assert(Math.abs(norm-1)<3e-11);
 return {e,stage,glue,undetectedAncilla:1-good-stage,
         conditionalInfidelity:Math.max(0,1-sq(fid)/good)};
}
for(const [a,b] of raw){const t=test(composite,0,a,b);assert(t.stage<1e-20&&t.glue<1e-20&&t.conditionalInfidelity<1e-12);}
const report={verifiedIdealMicroscopicInputs:raw.length,measurements:[]};
for(const e of [1e-2,3e-3,1e-3,3e-4,1e-4]){
 const base=test(d=>primitive(d,0,0),e,raw[1][0],raw[1][1]);
 const protectedResult=test(composite,e,raw[1][0],raw[1][1]);
 report.measurements.push({base,protected:protectedResult});
}
const r=report.measurements.at(-1);
assert(r.protected.glue<r.base.glue/10000);
assert(r.protected.stage<r.base.stage/10000);
console.log(JSON.stringify(report,null,2));

