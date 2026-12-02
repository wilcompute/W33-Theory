"use strict";
const calc=function calc(C){
 const m=x=>(x%3+3)%3,dot=(a,b)=>m(a.reduce((s,x,i)=>s+x*b[i],0)),key=a=>a.join(""),zero=n=>Array(n).fill(0);
 const rows=[...C.Z.map(r=>({type:"Z",r})),...C.X.map(r=>({type:"X",r}))];
 const syn=(x,z)=>[...C.Z.map(r=>dot(r,x)),...C.X.map(r=>dot(r,z))],log=(x,z)=>[dot(x,C.LZ),dot(z,C.LX)];
 let dec=new Map([["000000",[zero(7),zero(7)]]]);for(let i=0;i<7;i++)for(let a=0;a<3;a++)for(let b=0;b<3;b++)if(a||b){let x=zero(7),z=zero(7);x[i]=a;z[i]=b;dec.set(key(syn(x,z)),[x,z])}
 function check(x,z,row,fault){
   let sites=row.r.map((r,i)=>r?i:-1).filter(i=>i>=0),n=sites.length,a=zero(n+1),b=zero(n+1),loc=0,locs=[],reject=false;
   function inject(kind,xs,zs,j,xt,zt,k){
     let dims=xt?4:2,at=loc++;locs.push({kind,dims});
     if(fault?.loc===at){let v=fault.val;xs[j]=m(xs[j]+v%3);zs[j]=m(zs[j]+Math.floor(v/3)%3);if(xt){xt[k]=m(xt[k]+Math.floor(v/9)%3);zt[k]=m(zt[k]+Math.floor(v/27)%3)}}
   }
   function sum(ac,bc,c,at,bt,t,k,kind){at[t]=m(at[t]+k*ac[c]);bc[c]=m(bc[c]-k*bt[t]);inject(kind,ac,bc,c,at,bt,t)}
   for(let j=0;j<n;j++)inject("cat_init",a,b,j);
   for(let j=1;j<n;j++)sum(a,b,0,a,b,j,1,"cat_prep");
   for(let j=0;j<n-1;j++){
     a[n]=b[n]=0;inject("verify_init",a,b,n);
     sum(a,b,j,a,b,n,1,"verify_SUM");sum(a,b,j+1,a,b,n,-1,"verify_SUM");
     inject("verify_read",a,b,n);if(a[n])reject=true;
   }
   // If verification rejected, discard and reprepare ideally (no more faults in single fault experiment).
   if(reject){a.fill(0);b.fill(0)}
   for(let i=0;i<n;i++){let j=sites[i],k=row.r[j];
     if(row.type==="X")sum(a,b,i,x,z,j,k,"extract");
     else{b[i]=m(b[i]-k*x[j]);z[j]=m(z[j]-k*a[i]);inject("extract",a,b,i,x,z,j)}
   }
   for(let i=0;i<n;i++)inject("cat_read",a,b,i);
   return {s:m(-b.slice(0,n).reduce((s,v)=>s+v,0)),reject,locs};
 }
 // Verify measurement convention on all single input errors.
 for(let [sy,[x,z]] of dec){let xx=x.slice(),zz=z.slice();let s=rows.map(r=>check(xx,zz,r,null).s);if(key(s)!==sy||key(xx)!==key(x)||key(zz)!==key(z))throw Error("ideal syndrome")}
 const locations=rows.map(r=>check(zero(7),zero(7),r,null).locs);
 let counts={},bad=0,total=0,reject=0,defer=0,maxweight=0;
 for(let round=0;round<3;round++)for(let ci=0;ci<6;ci++)for(let loc=0;loc<locations[ci].length;loc++){
   let {kind,dims}=locations[ci][loc];counts[kind]??={total:0,reject:0,bad:0};
   for(let val=1;val<3**dims;val++){
     let x=zero(7),z=zero(7),ss=[],re=false;
     for(let r=0;r<3;r++){let ss0=[];for(let j=0;j<6;j++){let o=check(x,z,rows[j],r===round&&j===ci?{loc,val}:null);ss0.push(o.s);re||=o.reject}ss.push(key(ss0))}
     maxweight=Math.max(maxweight,x.filter((a,i)=>a||z[i]).length);
     let majority=ss.find(a=>ss.filter(b=>a===b).length>=2);if(majority===undefined||!dec.has(majority))defer++;
     else{let [a,b]=dec.get(majority);x=x.map((v,i)=>m(v-a[i]));z=z.map((v,i)=>m(v-b[i]))}
     let corr=dec.get(key(syn(x,z))),fail=!corr;
     if(corr){let [a,b]=corr;fail=log(x.map((v,i)=>m(v-a[i])),z.map((v,i)=>m(v-b[i]))).some(Boolean)}
     total++;counts[kind].total++;if(re){reject++;counts[kind].reject++}if(fail){bad++;counts[kind].bad++}
   }
 }
 if(bad)throw Error("fault count "+bad);
 return {total,bad,reject,defer,max_raw_weight:maxweight,locations_per_round:locations.reduce((s,x)=>s+x.length,0),by_kind:counts,scope:"Exact single Pauli fault on clean data across three CSS syndrome rounds, ternary GHZ cat prep, adjacent difference verification and one restart after rejection. Controlled-Z via local Fourier assumed ideal. Final perfect decoder checks correctability modulo stabilizer. No two simultaneous faults, leakage, idle errors, hardware cat preparation or logical gate synthesis."}
};
console.log(JSON.stringify(calc(require("../data/toe_20261201b_outer_css_block_fault.json")),null,2));
