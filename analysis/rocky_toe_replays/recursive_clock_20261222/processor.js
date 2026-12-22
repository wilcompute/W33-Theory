const A=require('node:assert/strict'),q=x=>(x%3+3)%3,z=x=>(x%9+9)%9,R=[0,1,2],f=[0,1,-1];
const P=R.flatMap(x=>R.map(y=>[x,y])).slice(1),a=P.findIndex(p=>String(p)==='1,0'),b=P.findIndex(p=>String(p)==='0,1');
const syn=e=>P[0].map((_,j)=>q(P.reduce((s,p,i)=>s+p[j]*e[i],0)));
const par=e=>q(e.reduce((x,y)=>x+y,0));
let direct=0,one=0,two=0,asymmetric=0,cov=0;
for(const e of R){
 let u=P.map(()=>e);A.equal(String(syn(u)),'0,0');A.equal(par(u),q(2*e));direct++;
 for(const r of R){
  u=P.map((_,i)=>i===a?r:e);A.equal(String(syn(u)),String([q(r-e),0]));one++;
  for(const s of R){
   const v=P.map((_,i)=>i===a?r:(i===b?s:e));A.equal(String(syn(v)),String([q(r-e),q(s-e)]));
   if(syn(v).every(h=>h===0))A.equal(par(v),q(2*e));two++;
  }
 }
 u=P.map((_,i)=>i===a?q(-e):e);A.equal(String(syn(u)),String([e,0]));asymmetric++;
 const M=[1,4,7][e];A.equal(q(M),1);A.equal(q(M-1),0);
 for(const j of R){A.equal(z(M*f[j]),z(f[j]+3*e*j));cov++;}
}
const reduce=(a)=>{for(let i=a.length-1;i>=6;i--){a[i-3]=(a[i-3]||0)-a[i];a[i-6]=(a[i-6]||0)-a[i];}return Array.from({length:6},(_,i)=>a[i]||0);};
const mon=(k)=>{const a=Array(9).fill(0);a[z(k)]=1;return reduce(a);};
const mul=(a,b)=>{const c=Array(11).fill(0);for(let i=0;i<6;i++)for(let j=0;j<6;j++)c[i+j]+=a[i]*b[j];return reduce(c);};
const sig=(a,m)=>a.reduce((p,t,i)=>p.map((x,j)=>x+t*mon(m*i)[j]),Array(6).fill(0));
let ring=0;
for(const m of [1,4,7])for(let i=0;i<9;i++)for(let j=0;j<9;j++){
 A.equal(String(sig(mul(mon(i),mon(j)),m)),String(mul(sig(mon(i),m),sig(mon(j),m))));ring++;
}
A.equal(String(mon(3)),String(sig(mon(3),4)));A.equal(String(mon(3)),String(sig(mon(3),7)));
console.log(JSON.stringify({direct,one,two,asymmetric,cov,ring}));
