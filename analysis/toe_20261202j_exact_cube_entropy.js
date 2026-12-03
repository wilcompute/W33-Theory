"use strict";
const calc=function calc(G){
 const out=[];
 for(const p of [3,5,7]){
  const mod=x=>(x%p+p)%p,inv=x=>{for(let y=1;y<p;y++)if(mod(x*y)===1)return y;throw Error("inverse")};
  function rank(rows){let piv=new Map;for(let row of rows){let r=new Map(row);while(r.size){let j=Math.min(...r.keys()),v=r.get(j),q=piv.get(j);if(!q){if(v!==1){let u=inv(v);for(let [k,x] of r)r.set(k,mod(u*x))}piv.set(j,r);break}for(let [k,x] of q){let y=mod((r.get(k)||0)-v*x);if(y)r.set(k,y);else r.delete(k)}}}return piv.size}
  for(let L of [4,5,6,8,10]){
   let V=L**3,pts=Array.from({length:V},(_,i)=>[Math.floor(i/L**2),Math.floor(i/L)%L,i%L]),ix=x=>x.reduce((a,b)=>a*L+(b%L+L)%L,0),rows=pts.flatMap(x=>Array.from({length:6},(_,a)=>{let r=new Map;for(let [k,B] of G)for(let b=0;b<3;b++){let j=3*ix(x.map((u,i)=>u+k[i]))+b,v=mod((r.get(j)||0)+B[a][b]);if(v)r.set(j,v);else r.delete(j)}return r})),rg=3*V-(L%p?3:6);
   for(let w of [...new Set([1,2,Math.floor(L/2),L-2])]){
    if(w>L-2)continue;let A=[],B=[];for(let i=0;i<rows.length;i++)(pts[Math.floor(i/6)].every(x=>x<w)?A:B).push(rows[i]);let ra=rank(A),rb=rank(B),s=ra+rb-rg,pred=w===1?6:18*w*w-12*w-3;
    if(s!==pred||ra!==(w===1?6:3*w**3+9*w*w-3*w-6)||rb!==rg-3*(w-1)**3)throw Error(JSON.stringify({p,L,w,ra,rb,s,pred}));
    out.push({p,L,w,rankA:ra,rankB:rb,rankG:rg,entropyTritsOrPits:s,pred})
   }
  }
 }
 return {cases:out.length,rows:out,scope:"Exact odd-prime sparse rank checks of cube gauge-orbit entropy formula for 1<=w<=L-2. Entropy in log_p units. Basis-state gauge entanglement, not graviton vacuum or Bekenstein-Hawking entropy."}
};
const G=[[[0,0,0],[[-2,0,0],[-1,-1,0],[-1,0,-1],[0,-2,0],[0,-1,-1],[0,0,-2]]],[[0,0,1],[[0,0,0],[0,0,0],[1,0,0],[0,0,0],[0,1,0],[0,0,2]]],[[0,1,0],[[0,0,0],[1,0,0],[0,0,0],[0,2,0],[0,0,1],[0,0,0]]],[[1,0,0],[[2,0,0],[0,1,0],[0,0,1],[0,0,0],[0,0,0],[0,0,0]]]];
console.log(JSON.stringify(calc(G),null,2));
