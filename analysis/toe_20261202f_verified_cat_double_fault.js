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
     for(let f of (fault??[]))if(f.loc===at){let v=f.val;xs[j]=m(xs[j]+v%3);zs[j]=m(zs[j]+Math.floor(v/3)%3);if(xt){xt[k]=m(xt[k]+Math.floor(v/9)%3);zt[k]=m(zt[k]+Math.floor(v/27)%3)}}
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

 // Full syndrome minimum-weight decoder (ties deterministic).
 const full=new Map(dec);for(let w=2;w<=4&&full.size<729;w++){
 function choose(start,left,x,z){if(!left){let k=key(syn(x,z));if(!full.has(k))full.set(k,[x.slice(),z.slice()]);return}
 for(let j=start;j<=7-left;j++)for(let a=0;a<3;a++)for(let b=0;b<3;b++)if(a||b){x[j]=a;z[j]=b;choose(j+1,left-1,x,z);x[j]=z[j]=0}}
 choose(0,w,zero(7),zero(7));
 }
 if(full.size!==729)throw Error("decoder coverage");
 let locs=[];for(let r=0;r<3;r++)for(let j=0;j<6;j++)for(let l=0;l<locations[j].length;l++)locs.push({r,j,l,...locations[j][l]});
 let seed=20261202;const rand=n=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return Math.floor(seed/4294967296*n)};
 function sample(nfault,N){
 let failures=0,rejections=0,defers=0,byPair={};
 for(let trial=0;trial<N;trial++){
   let chosen=[];while(chosen.length<nfault){let i=rand(locs.length);if(!chosen.includes(i))chosen.push(i)}
   let faults=chosen.map(i=>({...locs[i],loc:locs[i].l,val:1+rand(3**locs[i].dims-1)}));
   let x=zero(7),z=zero(7),ss=[],re=false;
   for(let r=0;r<3;r++){let ss0=[];for(let j=0;j<6;j++){let o=check(x,z,rows[j],faults.filter(f=>f.r===r&&f.j===j));ss0.push(o.s);re||=o.reject}ss.push(key(ss0))}
   let majority=ss.find(a=>ss.filter(b=>a===b).length>=2);
   if(majority===undefined||!dec.has(majority))defers++;
   else{let [a,b]=dec.get(majority);x=x.map((v,i)=>m(v-a[i]));z=z.map((v,i)=>m(v-b[i]))}
   let [a,b]=full.get(key(syn(x,z))),fail=log(x.map((v,i)=>m(v-a[i])),z.map((v,i)=>m(v-b[i]))).some(Boolean);
   failures+=+fail;rejections+=+re;
   let k=faults.map(f=>f.kind).sort().join("+");byPair[k]??={n:0,bad:0};byPair[k].n++;byPair[k].bad+=+fail;
 }
 return {nfault,N,failures,rejections,defers,byPair};
 }
 const single=sample(1,3000),pair=sample(2,30000);if(single.failures)throw Error("single");
 const schedule=[C.Z,C.X].map(R=>{let w=R.map(r=>r.filter(Boolean).length),d=Array.from({length:7},(_,j)=>R.filter(r=>r[j]).length);return {weights:w,maxDataDegree:Math.max(...d),serialEntanglers:w.reduce((s,w)=>s+4*w-3,0),parallelDepth:Math.ceil(Math.log2(Math.max(...w)))+2+Math.max(...d)}});
 return {single,pair,location_count:locs.length,decoder_size:full.size,schedule,scope:"Seeded uniform distinct first-attempt circuit location samples, uniform nonidentity Pauli per location; ideal restart, clean input, perfect final full syndrome minimum-weight decoder. Two-fault Monte Carlo not exhaustive or physical error rate. Parallel depth assumes independent ancilla legs, balanced fanout, all-to-all hardware, sequential X and Z phases."}
}
console.log(JSON.stringify(calc(require("../data/toe_20261201b_outer_css_block_fault.json")),null,2));
