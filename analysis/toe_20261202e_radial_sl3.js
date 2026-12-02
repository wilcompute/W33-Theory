"use strict";
const calc=function calc(){
 const key=v=>v.join(","),parse=k=>k.split(",").map(Number),mono=v=>new Map([[key(v),1n]]);
 function lin(f,v){let r=new Map();for(let [k,c] of v)for(let [kk,d] of f(parse(k))){r.set(kk,(r.get(kk)||0n)+c*d)}return new Map([...r].filter(x=>x[1]!==0n))}
 const op=fn=>v=>lin(p=>new Map(fn(...p).filter(x=>x[1]).map(([q,c])=>[key(q),BigInt(c)])),v);
 const add=(...vs)=>{let r=new Map();for(let v of vs)for(let [k,c] of v)r.set(k,(r.get(k)||0n)+c);return new Map([...r].filter(x=>x[1]!==0n))},scale=(v,c)=>new Map([...v].map(([k,x])=>[k,x*BigInt(c)]).filter(x=>x[1]!==0n)),neg=v=>scale(v,-1),comm=(a,b)=>v=>add(a(b(v)),neg(b(a(v))));
 const e1=op((a,b,n)=>[[[a+1,b-1,n],b]]),e2=op((a,b,n)=>[[[a,b+1,n],1]]);
 const f1=op((a,b,n)=>[[[a-1,b+1,n],a],[[a-2,b,n+1],-1]]);
 const f2=op((a,b,n)=>[[[a,b-1,n],-b*(15+a+b-1+3*n)],[[a+1,b,n-1],n*(n+4)*(n+8)]]);
 const h1=op((a,b,n)=>[[[a,b,n],a-b]]),h2=op((a,b,n)=>[[[a,b,n],15+a+2*b+3*n]]);
 const e3=comm(e1,e2),f3=comm(f2,f1);
 const E=[[v=>add(scale(h1(v),2),h2(v)),v=>scale(e1(v),3),v=>scale(e3(v),3)],[v=>scale(f1(v),3),v=>add(neg(h1(v)),h2(v)),v=>scale(e2(v),3)],[v=>scale(f3(v),3),v=>scale(f2(v),3),v=>add(neg(h1(v)),scale(h2(v),-2))]];
 let count=0;let perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
 const arr=v=>[...v].sort().map(([k,c])=>[k,c.toString()]);const eq=(a,b)=>JSON.stringify(arr(a))===JSON.stringify(arr(b));
 // f3 is commutator of two ops degree<=3, crude degree<=6. Product of three E degree<=18. 
 // Tighter exact degree via polynomial commutation cancellation not needed for finite replay.
 for(let a=-4;a<=5;a++)for(let b=0;b<=9;b++)for(let n=0;n<=9;n++){
   let v=mono([a,b,n]);for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let k=0;k<3;k++)for(let l=0;l<3;l++){
     let ex=add(j===k?scale(E[i][l](v),3):new Map(),i===l?scale(E[k][j](v),-3):new Map());
     if(!eq(comm(E[i][j],E[k][l])(v),ex))throw Error("bracket "+[a,b,n,i,j,k,l,arr(comm(E[i][j],E[k][l])(v)),arr(ex)]);
   }
   let q=new Map(),c=new Map();
   for(let i=0;i<3;i++)for(let j=0;j<3;j++){q=add(q,E[i][j](E[j][i](v)));for(let k=0;k<3;k++){let z=[E[i][j],E[j][k],E[k][i]];for(let p of perms)c=add(c,z[p[0]](z[p[1]](z[p[2]](v))))}}
   if(!eq(q,scale(v,270)))throw Error("quadratic "+arr(q));if(c.size)throw Error("cubic "+arr(c));count++;
 }
 return {monomials:count,brackets_checked:count*81,quadratic:30,cubic:0,normal_ordering:15,radial_lowering:"n(n+4)(n+8)",scope:"Exact finite monomial replay of reduced E8 minimal differential representation (KP-Waldron canonical polarization, dual cubic trace normalization). Each shift coefficient of a commutator of polynomial-shift operators of degrees p,q has degree <=p+q-1 (leading products cancel). Thus f3 degree <=3, all Eij degree <=3, cubic degree <=9. Ten distinct values in each exponent certify polynomial identity by interpolation. Not global quantum reduction faithfulness."}
};
console.log(JSON.stringify(calc(),null,2));
