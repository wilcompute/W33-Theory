"use strict";
function selection(){
 const ck=(x,m)=>{if(!x)throw Error(m)},phi=(1+Math.sqrt(5))/2,a=1/(phi*phi);
 const p=(s,i,a)=>{let l=s>>(i-1)&1,b=s>>i&1,r=s>>(i+1)&1;if(l!==r)return [];if(l)return [[s,1]];return [[s,b?a:1-a],[s^(1<<i),Math.sqrt(a*(1-a))]];};
 const apply=(v,i,a)=>{let r=new Map();for(let [s,w] of v)for(let [t,z] of p(s,i,a))r.set(t,(r.get(t)||0)+w*z);return r};
 const rows=[];for(let x of [.1,.25,a,.5,.75,.9]){
  let res=0;for(let s=0;s<16;s++)if(!(s&(s>>1))){let v=new Map([[s,1]]),P=apply(v,1,x),PQP=apply(apply(P,2,x),1,x);for(let t of new Set([...P.keys(),...PQP.keys()]))res=Math.max(res,Math.abs((PQP.get(t)||0)-x*(P.get(t)||0)));}
  rows.push({a:x,requiredKappaOuter1010:x,requiredKappaOuter0000:(1-x)**2,residual:res});
 }
 ck(rows[2].residual<1e-12&&rows.filter((x,i)=>i!==2).every(x=>x.residual>1e-3),"selection");
 const cm=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]],ca=(x,y)=>[x[0]+y[0],x[1]+y[1]];
 let braid=[];for(let s of [-1,1]){let r=[Math.cos(s*3*Math.PI/5),Math.sin(s*3*Math.PI/5)],t=[r[0]-1,r[1]],q=ca(ca([1,0],t),cm(t,t).map(z=>z*a));ck(Math.hypot(...q)<1e-12,"braid condition");braid.push({sign:s,r,residual:Math.hypot(...q)});}
 return {selectedA:a,loopWeight:1/Math.sqrt(a),rows,braid};
}
console.log(JSON.stringify(selection(),null,2));
