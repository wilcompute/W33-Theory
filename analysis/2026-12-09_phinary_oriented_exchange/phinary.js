"use strict";
function audit(){
 const ck=(x,m)=>{if(!x)throw Error(m)},phi=(1+Math.sqrt(5))/2,pop=x=>{let k=0;for(;x;x>>=1)k+=x&1;return k},fib=[0,1];for(let j=2;j<=25;j++)fib.push(fib[j-1]+fib[j-2]);
 const pw=[[1,0]];for(let j=1;j<20;j++){let [a,b]=pw.at(-1);pw.push([b,a+b]);}
 const carry=[];
 for(let L=3;L<=18;L++){
  const N=1<<L,normal=new Int32Array(N),a=new Int32Array(N),b=new Int32Array(N),map=new Map(),rev=new Map();let edges=0,max=0;
  for(let s=0;s<N;s++){
   if(s){let low=s&-s,i=31-Math.clz32(low);a[s]=a[s^low]+pw[i][0];b[s]=b[s^low]+pw[i][1];}
   let t=s;for(;;){let j=0;while(j<L-2&&((t>>j)&7)!==3)j++;if(j===L-2)break;t^=7<<j;}
   normal[s]=t;let q=a[s]+","+b[s];if(map.has(q))ck(map.get(q).normal===t,"unique normal");else map.set(q,{normal:t,count:0});let f=map.get(q);f.count++;max=Math.max(max,f.count);
   if(rev.has(t))ck(rev.get(t)===q,"conserved");else rev.set(t,q);
   for(let j=0;j<L-2;j++)if(((s>>j)&7)===3)edges++;
  }
  ck(map.size===fib[L+3]-1&&map.size===rev.size,"count");
  const vals=[...map.values()].map(f=>a[f.normal]+phi*b[f.normal]).sort((a,b)=>a-b);let gap=Infinity;for(let j=1;j<vals.length;j++)gap=Math.min(gap,vals[j]-vals[j-1]);ck(Math.abs(gap-1/phi)<1e-9,"spacing");
  carry.push({L,words:N,components:map.size,maxFiber:max,edges,singletons:[...map.values()].filter(f=>f.count===1).length,minGap:gap});
 }
 const mod=(x,p)=>(x%p+p)%p,det=(a,b)=>a[0]*b[1]-a[1]*b[0],F=([a,b])=>[a+b,a],orient=[];
 for(let p of [2,3,5,7,11,13]){let v=Array.from({length:p*p},(_,i)=>[Math.floor(i/p),i%p]),viol=0;for(let a of v)for(let b of v){ck(mod(det(F(a),F(b))+det(a,b),p)===0,"anti");ck(mod(det(F(F(a)),F(F(b)))-det(a,b),p)===0,"symp");viol+=Number(mod(det(F(a),F(b))-det(a,b),p)!==0);}orient.push({p,pairs:v.length**2,viol});}
 // Gauge-neutral bits on edge cycles and arbitrary graph: local constraints built out of exact singlet projectors. TL versus blockade flip.
 const tl=[];for(let L=4;L<=10;L++){
  const states=Array.from({length:1<<L},(_,s)=>s).filter(s=>!(s&(s>>1))),ix=new Map(states.map((s,i)=>[s,i]));
  const op=(s,i,kind)=>{let a=s>>(i-1)&1,b=s>>i&1,c=s>>(i+1)&1;if(kind==="X")return !a&&!c?[[s^1<<i,1]]:[];if(a!==c)return [];if(a)return [[s,1]];return [[s,b?1/phi**2:1/phi],[s^1<<i,1/phi**1.5]]};
  const apply=(v,i,k)=>{let r=new Map();for(let [s,w] of v)for(let [t,z] of op(s,i,k)){ck(ix.has(t),"blockade");r.set(t,(r.get(t)||0)+w*z);}return r};
  const err=(a,b,c=1)=>Math.max(0,...Array.from(new Set([...a.keys(),...b.keys()])).map(k=>Math.abs((a.get(k)||0)-c*(b.get(k)||0))));
  let e1=0,e2=0,e3=0,ex=0;
  for(let s of states)for(let i=1;i<L-1;i++){let v=new Map([[s,1]]),p=apply(v,i,"P");e1=Math.max(e1,err(apply(p,i,"P"),p));if(i<L-2){e2=Math.max(e2,err(apply(apply(p,i+1,"P"),i,"P"),p,1/phi**2));let x=apply(v,i,"X");ex=Math.max(ex,err(apply(apply(x,i+1,"X"),i,"X"),x,1/phi**2));}if(i+2<L-1)e3=Math.max(e3,err(apply(p,i+2,"P"),apply(apply(v,i+2,"P"),i,"P")));}
  ck(states.length===fib[L+2]&&Math.max(e1,e2,e3)<1e-12&&ex>.3,"TL");
  const cycle=states.filter(s=>!((s&1)&&(s>>(L-1)&1))).length;ck(cycle===fib[L-1]+fib[L+1],"cycle");
  tl.push({L,dimension:states.length,cycleDimension:cycle,idempotence:e1,TL:e2,commute:e3,flipFailure:ex});
 }
 // Spectral triple edge blocks: operator norm of commutator is max slope. Exact shortest paths in phinary weighted chain; vertex adjacency triple gives different metric.
 const metric=[];for(let L=2;L<=16;L++){let a=0,b=0;for(let j=0;j<L;j++){a+=pw[j][0];b+=pw[j][1];}ck(a===pw[L+1][0]&&b===pw[L+1][1]-1,"geometric sum?");metric.push({L,d:a+b*phi,pair:[a,b]});}

 return {carry,orient,tl,metric};
}
console.log(JSON.stringify(audit(),null,2));
