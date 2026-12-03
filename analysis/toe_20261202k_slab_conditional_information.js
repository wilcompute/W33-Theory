"use strict";
const calc=function calc(G){
 const out=[];
 for(const p of [3,5,7]){
  const mod=x=>(x%p+p)%p,inv=x=>{for(let y=1;y<p;y++)if(mod(x*y)===1)return y;throw Error("inverse")};
  function rank(rows){let piv=new Map;for(let row of rows){let r=new Map(row);while(r.size){let j=Math.min(...r.keys()),v=r.get(j),q=piv.get(j);if(!q){if(v!==1){let u=inv(v);for(let [k,x] of r)r.set(k,mod(u*x))}piv.set(j,r);break}for(let [k,x] of q){let y=mod((r.get(k)||0)-v*x);if(y)r.set(k,y);else r.delete(k)}}}return piv.size}
  for(let L of [4,5,6,8,10]){
   let V=L**3,pts=Array.from({length:V},(_,i)=>[Math.floor(i/L**2),Math.floor(i/L)%L,i%L]),ix=x=>x.reduce((a,b)=>a*L+(b%L+L)%L,0),rows=pts.flatMap(x=>Array.from({length:6},(_,a)=>{let r=new Map;for(let [k,B] of G)for(let b=0;b<3;b++){let j=3*ix(x.map((u,i)=>u+k[i]))+b,v=mod((r.get(j)||0)+B[a][b]);if(v)r.set(j,v);else r.delete(j)}return r})),rg=3*V-(L%p?3:6);

   if(L<5)continue;
   let cache=new Map;function ent(mask){if(cache.has(mask))return cache.get(mask);let A=[],B=[];for(let i=0;i<rows.length;i++)((mask>>pts[Math.floor(i/6)][0])&1?A:B).push(rows[i]);let s=rank(A)+rank(B)-rg;cache.set(mask,s);return s}
   let mask=(a,b)=>Array.from({length:b-a},(_,i)=>1<<(i+a)).reduce((s,x)=>s|x,0);
   for(let a of [1,2])for(let b of [1,2])for(let c of [1,2]){if(a+b+c>=L)continue;let A=mask(0,a),B=mask(a,a+b),C=mask(a+b,a+b+c),D=mask(a+b+c,L),s=[ent(A),ent(B),ent(C),ent(A|B),ent(B|C),ent(A|B|C),ent(A|C),ent(B|D)];
    let I=s[3]+s[4]-s[1]-s[5],MI=s[0]+s[2]-s[6];let m=L%p?3:6,gap=L*L-(L%p?1:3),pred=(+(b===1)+ +(L-a-b-c===1))*gap;if(I!==pred||MI!==m+pred)throw Error('slab formula');out.push({p,L,a,b,c,d:L-a-b-c,entropy:s,CMI:I,MI})
   }
  }
 }
 return {rows:out,scope:"Exact conditional and ordinary mutual information of slab partitions in supplied pure gauge-orbit stabilizer state; no dynamical vacuum or continuum gravity inference."}
};
const G=[[[0,0,0],[[-2,0,0],[-1,-1,0],[-1,0,-1],[0,-2,0],[0,-1,-1],[0,0,-2]]],[[0,0,1],[[0,0,0],[0,0,0],[1,0,0],[0,0,0],[0,1,0],[0,0,2]]],[[0,1,0],[[0,0,0],[1,0,0],[0,0,0],[0,2,0],[0,0,1],[0,0,0]]],[[1,0,0],[[2,0,0],[0,1,0],[0,0,1],[0,0,0],[0,0,0],[0,0,0]]]];
console.log(JSON.stringify(calc(G),null,2));
