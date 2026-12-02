"use strict";
const calc=function calc(){
 const roots=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(const a of [-2,2])for(const b of [-2,2]){let x=Array(8).fill(0);x[i]=a;x[j]=b;roots.push(x)}
 for(let m=0;m<256;m++){let x=Array.from({length:8},(_,j)=>(m>>j&1)?-1:1);if(x.filter(a=>a<0).length%2===0)roots.push(x)}
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0)/4,key=a=>a.join(","),add=(a,b)=>a.map((x,i)=>x+b[i]),a=[2,-2,0,0,0,0,0,0],b=[0,2,-2,0,0,0,0,0];
 // 3 times orthogonal projection to E6 Cartan, integer coordinates.
 const proj=r=>r.map((x,i)=>3*x-(2*dot(r,a)+dot(r,b))*a[i]-(dot(r,a)+2*dot(r,b))*b[i]);
 const weights=new Set(roots.map(r=>key(proj(r))));weights.add("0,0,0,0,0,0,0,0");
 const E6=roots.filter(r=>dot(r,a)===0&&dot(r,b)===0),A2=roots.filter(r=>proj(r).every(x=>x===0)),charged=roots.filter(r=>!E6.includes(r)&&!A2.includes(r));
 const rk=new Set(roots.map(key)),counts={},dims={};
 for(const r of charged){let w=proj(r),n=dot(w,w)/9;if(n!==4/3)throw Error("weight");
 if(weights.has(key(w.map(x=>2*x))))throw Error("2weight");let e=E6.filter(s=>rk.has(key(add(r,s)))).length,f=A2.filter(s=>rk.has(key(add(r,s)))).length;
 counts[n]=(counts[n]||0)+1;dims[`${e},${f}`]=(dims[`${e},${f}`]||0)+1}
 if(E6.length!==72||A2.length!==6||charged.length!==162||dims["16,2"]!==162)throw Error("branch");

 const groups=new Map();for(let r of charged){let k=[dot(r,a),dot(r,b)].join(",");if(!groups.has(k))groups.set(k,[]);groups.get(k).push(r)}
 let rows=[];
 for(let [k,R] of groups){
   let triples=[],centralizers={};for(let i=0;i<R.length;i++)for(let j=i+1;j<R.length;j++)if(dot(R[i],R[j])===0)for(let l=j+1;l<R.length;l++)if(dot(R[i],R[l])===0&&dot(R[j],R[l])===0){
    let r=[R[i],R[j],R[l]],p=r.map(proj).reduce((a,b)=>add(a,b));if(p.some(x=>x!==0))continue;
    let n=E6.filter(s=>r.every(t=>dot(s,t)===0)).length;centralizers[n]=(centralizers[n]||0)+1;triples.push(r)
   }
   if(triples.length!==45||centralizers[24]!==45)throw Error("Jordan triples");
   rows.push({A2_weight:k,root_count:R.length,orthogonal_zero_sum_triples:triples.length,centralizer_roots:centralizers,example:triples[0]});
 }
 return {groups:rows,scope:"Exact root triples at fixed A2 weight with zero total E6 projection. Three commuting sl2 triples, sum of their raising elements has rank(ad_X²)>=3, hence not on E8 minimal orbit. Root supports of Jordan-diagonal-type charged directions, not constructed F4 embedding or full D-flat quotient."}
}
console.log(JSON.stringify(calc(),null,2));
