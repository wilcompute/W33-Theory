const A=require('node:assert/strict'),R=[0,1,2,3,4,5,6],v=x=>(x+7)%7,q=x=>(x%3+3)%3;
const faces=R.flatMap(i=>[[i,v(i+1),v(i+3)],[i,v(i+3),v(i+2)]]);
const groups=[0,1,2], pivots=R.flatMap(i=>[1,2,3].flatMap(d=>{const t=[v(i-d),i,v(i+d)];return t.map((x,j)=>[x,t[(j+1)%3],t[(j+2)%3],d]);}));
const J=1,t=1/Math.sqrt(3),tau=Math.PI/(2*t);
let checks=0,terms=[], faceChecks=0;
for(const [x,y,z,d] of pivots)for(const a of groups)for(const b of groups){
 const w={1:a,2:b,4:q(-a-b)};for(const k of [1,2,4])w[7-k]=q(-w[k]);
 const U=(x,y)=>w[v(y-x)],P=q(U(x,z)+U(z,y)),h=q(U(x,y)-P);
 const post=(i,j)=>i===x&&j===y?P:i===y&&j===x?q(-P):U(i,j);
 const get=(f,fn)=>q(f.reduce((s,k,j)=>s+fn(k,f[(j+1)%3]),0));
 A.ok(faces.every(f=>get(f,U)===0));
 A.equal(faces.filter(f=>get(f,post)!==0).length,h===0?0:2);faceChecks++;
 if(a===1&&b===0||a===0&&b===1)terms.push([d,a,b,h]);
 for(let init=0;init<2;init++){
  let pos=init, phase=0;
  for(const center of groups){
   const delta=center===h?0:J,r=Math.hypot(delta,t);
   if(center===h){A.ok(Math.abs(Math.cos(r*tau))<1e-12);pos^=1;phase-=Math.PI/2;}
   else{A.ok(Math.abs(Math.sin(r*tau))<1e-12);phase+=Math.PI-delta*tau;}
  }
  A.equal(pos,1-init);A.ok(Math.abs(phase-(-Math.PI/2+2*(Math.PI-J*tau)))<1e-12);checks++;
 }
}
const rows=[1,2,3].map(d=>[terms.find(k=>k[0]===d&&k[1]===1)[3],terms.find(k=>k[0]===d&&k[2]===1)[3]]);
A.ok(q(rows[0][0]*rows[1][1]-rows[0][1]*rows[1][0])!==0);
console.log(JSON.stringify({rows,checks,faceChecks,maxSingleUnknownSectorTransfer:t*t/(t*t+J*J)}));