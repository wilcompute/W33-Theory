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

 const buckets={};for(let r of charged)(buckets[key(proj(r))]??=[]).push(r);
 if(Object.keys(buckets).length!==54||Object.values(buckets).some(x=>x.length!==3))throw Error("charged projection");
 let opposite=0,rootSum=0,minusRoot=0,positive=0;const types={};
 for(let [k,R] of Object.entries(buckets)){
   let w=proj(R[0]),s=buckets[key(w.map(x=>-x))];if(!s)throw Error("opposite");
   for(let r of R)for(let t of s){opposite++;let p=add(r,t);
     if(p.every(x=>x===0)){minusRoot++;if(dot(r,t)!==-2)throw Error("opposite norm")}
     else{if(!A2.some(x=>key(x)===key(p))||dot(r,t)!==-1)throw Error("A2 sum");rootSum++}}
   for(let [k2,T] of Object.entries(buckets)){let v=proj(T[0]);
      const d=dot(w,v)/9;if(d!==1/3&&d!==-2/3)continue;
      let lambda=w.map((x,i)=>x-v[i]);let x=dot(lambda,w),y=-dot(lambda,v);
      if(!(x>0&&y>0))throw Error("contract");positive++;types[d]=(types[d]||0)+1
   }
 }
 if(opposite!==486||minusRoot!==162||rootSum!==324||positive!==1404)throw Error("census");
 let n=0,fail=0,hilbert=[];
 function visit(a,d,left,cb){if(d===5){cb([...a,left]);return}for(let j=0;j<=left;j++)visit([...a,j],d+1,left-j,cb)}
 for(let deg=0;deg<=8;deg++){let count=0;visit([],0,deg,a=>{let p=a.slice(0,3).reduce((s,x)=>s+x,0),m=a.slice(3).reduce((s,x)=>s+x,0);if((p-m)%3)return;count++;n++;let z=Math.min(p,m);if((p-z)%3||(m-z)%3)fail++});hilbert.push(count)}
 if(fail)throw Error("invariants");
 return {charged_weight_buckets:Object.keys(buckets).length,roots_per_weight:3,opposite_E6_root_pairs:opposite,opposite_E8_roots:minusRoot,remaining_sums_A2_roots:rootSum,nonopposite_weight_contractions:positive,weight_pair_types:types,center_monomials_checked:n,hilbert,center_generators:{mixed_degree2:9,pure_positive_degree3:10,pure_negative_degree3:10},scope:"Exact root and center-monomial checks supporting global reduced E8/E6 proof; not a computational scheme-theoretic proof."}
}
console.log(JSON.stringify(calc(),null,2));
