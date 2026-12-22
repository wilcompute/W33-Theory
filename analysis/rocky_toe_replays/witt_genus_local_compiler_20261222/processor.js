const A=require('node:assert/strict');
const v=x=>(x+7)%7,R=[0,1,2,3,4,5,6], F=R.flatMap(i=>[[i,v(i+1),v(i+3)],[i,v(i+3),v(i+2)]]);
const key=(i,j)=>[Math.min(i,j),Math.max(i,j)].join(',');
const per=a=>a.length?a.flatMap((x,i)=>per(a.filter((_,j)=>i!==j)).map(y=>[x,...y])):[[]];
const G=per([0,1,2,3]).filter(p=>p.reduce((s,x,i)=>s+p.slice(i+1).filter(y=>y<x).length,0)%2===0), Q=[...G.keys()], M=G.map(p=>G.map(q=>G.findIndex(r=>r.every((x,i)=>x===p[q[i]])))), m=(a,b)=>M[a][b],iv=Q.map(i=>M[i].indexOf(0));
const patches=R.flatMap(i=>[1,2,3].flatMap(d=>{const V=[v(i-d),i,v(i+d)],E=V.map((x,j)=>key(x,V[(j+1)%3]));return V.map((x,j)=>{const a=V[(j+1)%3],b=V[(j+2)%3],k=key(x,a);return {x,a,b,k,E,F:F.map((f,t)=>f.includes(x)&&f.includes(a)?t:-1).filter(t=>t>=0)};});}));
let count=0,nontriv=0,gauge=0;
for(const a of Q)for(const b of Q)if(m(a,b)===m(b,a)){
 const d={1:a,2:b,4:iv[m(a,b)]};for(const k of [1,2,4])d[7-k]=iv[d[k]];
 const U=(x,y)=>d[v(y-x)],W=(f,u)=>f.reduce((s,x,j)=>m(s,u(x,f[(j+1)%3])),0);
 for(const f of F)A.equal(W(f,U),0);
 for(const p of patches){
  const x=p.x,y=p.a,z=p.b, u=U(x,y), P=m(U(x,z),U(z,y)), H=m(u,iv[P]);
  const out=(i,j)=>i===x&&j===y?P:i===y&&j===x?iv[P]:U(i,j);
  A.equal(W([x,y,z],out),0);
  const values=F.map(f=>W(f,out)), changed=values.filter(h=>h!==0);
  A.equal(changed.length,H===0?0:2);count++;
  if(H!==0){nontriv++;A.ok(Q.some(g=>m(m(g,changed[0]),iv[g])===iv[changed[1]]));}
  for(const g of Q)for(const h of Q){
    const gu=m(m(g,u),iv[h]),gp=m(m(g,P),iv[h]);A.equal(m(gu,iv[gp]),m(m(g,H),iv[g]));gauge++;
  }
  A.equal(m(H,P),u);
 }
}
const dis=(x,y)=>x.every(z=>!y.includes(z));
const compat=(p,q)=>dis(p.E,q.E)&&dis(p.F,q.F);
let best=[];
const run=(start,sel)=>{if(sel.length>best.length)best=sel;if(sel.length+patches.length-start<=best.length)return;for(let i=start;i<patches.length;i++)if(sel.every(j=>compat(patches[i],patches[j])))run(i+1,sel.concat(i));};
run(0,[]);A.equal(best.length,5);
console.log(JSON.stringify({count,nontriv,gauge,maxIndependent:best.length,witness:best.map(i=>patches[i])}));
