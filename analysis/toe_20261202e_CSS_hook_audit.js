"use strict";
const calc=function calc(C){
 const mod=x=>(x%3+3)%3,dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0)),key=a=>a.join(""),n=7,zero=()=>Array(n).fill(0);
 const syndrome=(x,z)=>[...C.Z.map(r=>dot(r,x)),...C.X.map(r=>dot(r,z))],logical=(x,z)=>[dot(x,C.LZ),dot(z,C.LX)];
 const singles=new Map([[key(Array(6).fill(0)),[zero(),zero()]]]);
 for(let j=0;j<n;j++)for(let a=0;a<3;a++)for(let b=0;b<3;b++)if(a||b){let x=zero(),z=zero();x[j]=a;z[j]=b;singles.set(key(syndrome(x,z)),[x,z])}
 if(singles.size!==57)throw Error("code");
 const rows=[...C.Z.map(r=>({type:"Z",r})),...C.X.map(r=>({type:"X",r}))];
 function round(x,z,cat,fault){
   let out=[],gate=0;
   for(let ci=0;ci<6;ci++){
     let {type,r}=rows[ci],a=0,b=0,read=0;
     for(let j=0;j<n;j++)if(r[j]){
       if(cat){a=0;b=0}
       let k=r[j];
       if(type==="Z"){a=mod(a+k*x[j]);z[j]=mod(z[j]-k*b)}
       else{x[j]=mod(x[j]+k*a);b=mod(b-k*z[j])}
       if(fault&&gate===fault.gate){x[j]=mod(x[j]+fault.dx);z[j]=mod(z[j]+fault.dz);a=mod(a+fault.ax);b=mod(b+fault.az)}
       gate++;
       if(cat)read=mod(read+(type==="Z"?a:-b))
     }
     out.push(cat?read:type==="Z"?a:mod(-b));
   }
   return out
 }
 const N=rows.reduce((s,{r})=>s+r.filter(x=>x).length,0);
 function assess(cat){
  let total=0,bad=0,hook=0,ambig=0,examples=[];
  for(let ri=0;ri<3;ri++)for(let gate=0;gate<N;gate++)for(let dx=0;dx<3;dx++)for(let dz=0;dz<3;dz++)for(let ax=0;ax<3;ax++)for(let az=0;az<3;az++){
   if(!(dx||dz||ax||az))continue;let x=zero(),z=zero(),s=[];
   for(let j=0;j<3;j++)s.push(key(round(x,z,cat,j===ri?{gate,dx,dz,ax,az}:null)));
   let w=x.filter((a,i)=>a||z[i]).length;if(w>1)hook++;
   let majority=s.find(a=>s.filter(b=>a===b).length>=2);
   if(majority===undefined){ambig++;}else if(singles.has(majority)){let [a,b]=singles.get(majority);x=x.map((v,i)=>mod(v-a[i]));z=z.map((v,i)=>mod(v-b[i]));}
   // ideal subsequent syndrome correction to test correctable residual.
   let corr=singles.get(key(syndrome(x,z)));let fail=!corr;
   if(corr){let [a,b]=corr;fail=logical(x.map((v,i)=>mod(v-a[i])),z.map((v,i)=>mod(v-b[i]))).some(Boolean)}
   if(fail){bad++;if(examples.length<3)examples.push({ri,gate,dx,dz,ax,az,weight:w,syndromes:s,majority})}
   total++;
  }
  return {cat,total,hook,bad,ambig,examples}
 }
 // measurement-only faults: one syndrome digit corrupt, other two exact.
 let measurement=0;for(let ri=0;ri<3;ri++)for(let ci=0;ci<6;ci++)for(let a=1;a<3;a++){let s=Array.from({length:3},()=>Array(6).fill(0));s[ri][ci]=a;if(s.map(key).filter(x=>x==="000000").length!==2)throw Error("majority");measurement++}
 let bare=assess(false),cat=assess(true);if(cat.bad||cat.hook)throw Error("cat");
 return {gates_per_round:N,rounds:3,bare,cat,measurement_faults_corrected:measurement,scope:"Exact Pauli propagation of single post-SUM faults in three extraction rounds, clean input, ideal cat preparation/measurement and final ideal decoder. Cat propagation uses each ancilla leg once; not physical cat verification, leakage or full fault-tolerance threshold."}
};
console.log(JSON.stringify(calc(require("../data/toe_20261201b_outer_css_block_fault.json")),null,2));
