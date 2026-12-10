"use strict";
const T={"parent_X":[2896,1440,2692,1992,1601,3970],"parent_Z":[89,174,314,543,1067,2070]};
function verify(T){
 const ck=(a,m)=>{if(!a)throw Error(m)},sum=a=>a.reduce((s,x)=>s+x,0),pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
 const pairs=[[0,0],[1,1],[2,2],[0,1],[0,2],[1,2]],M=f=>Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>f(i,j))),from=v=>M((i,j)=>v[pairs.findIndex(([a,b])=>a===Math.min(i,j)&&b===Math.max(i,j))]),flat=h=>pairs.map(([i,j])=>h[i][j]),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),mv=(h,k)=>h.map(r=>dot(r,k)),tr=h=>sum(h.map((r,i)=>r[i])),eye=(i,j)=>+(i===j),unit=(n,i)=>Array.from({length:n},(_,j)=>+(i===j));
 let fields=[];
 for(let p of [3,5,7,11,13]){
 const mod=x=>(x%p+p)%p,half=(p+1)/2;
 function reduce(A,n){A=A.map(r=>r.map(mod));let piv=[];for(let j=0;j<n;j++){let i=piv.length,r=A.findIndex((r,k)=>k>=i&&r[j]);if(r<0)continue;[A[r],A[i]]=[A[i],A[r]];let a=1;while(mod(a*A[i][j])!==1)a++;A[i]=A[i].map(x=>mod(a*x));for(let k=0;k<A.length;k++)if(k!==i&&A[k][j]){let a=A[k][j];A[k]=A[k].map((x,l)=>mod(x-a*A[i][l]))}piv.push(j)}return {A,piv}}
 const rank=(A,n=12)=>reduce(A,n).piv.length;
 function kernel(A,n){let r=reduce(A,n);return Array.from({length:n},(_,j)=>j).filter(j=>!r.piv.includes(j)).map(j=>{let v=unit(n,j);r.piv.forEach((k,i)=>v[k]=mod(-r.A[i][j]));return v})}
 let iso=0,regular=0,checks=0,rankHist={};
 for(let x=0;x<p;x++)for(let y=0;y<p;y++)for(let z=0;z<p;z++){
 let k=[x,y,z];if(!k.some(Boolean))continue;let q=mod(dot(k,k));
 function constraints(v){let h=from(v.slice(0,6)),pi=from(v.slice(6));return [q*tr(h)-dot(k,mv(h,k)),...mv(pi,k)].map(mod)}
 function flow(v){let h=from(v.slice(0,6)),pi=from(v.slice(6)),a=mv(h,k),t=tr(h),s=dot(k,a);return [...flat(M((i,j)=>pi[i][j]-half*eye(i,j)*tr(pi))),...flat(M((i,j)=>-q*h[i][j]+k[i]*a[j]+a[i]*k[j]-k[i]*k[j]*t-eye(i,j)*(s-q*t)))].map(mod)}
 let cs=Array.from({length:12},(_,i)=>constraints(unit(12,i))),C=Array.from({length:4},(_,i)=>cs.map(r=>r[i])),ker=kernel(C,12),G=Array.from({length:3},(_,a)=>[...flat(M((i,j)=>k[i]*eye(j,a)+k[j]*eye(i,a))),...Array(6).fill(0)]);G.push([...Array(6).fill(0),...flat(M((i,j)=>q*eye(i,j)-k[i]*k[j]))]);
 ck(ker.length===8&&rank(G)===4&&G.every(v=>constraints(v).every(x=>!x)),"quotient");
 let images=ker.map(flow);ck(images.every(v=>constraints(v).every(x=>!x))&&rank([...G,...G.map(flow)])===4,"weak invariance");
 for(let v of ker){let a=flow(flow(v)).map((x,i)=>mod(x+q*v[i]));ck(rank([...G,a])===4,"A squared");checks++}
 let r=rank([...G,...images])-4;rankHist[(q?"regular":"isotropic")+":"+r]=(rankHist[(q?"regular":"isotropic")+":"+r]||0)+1;if(q){regular++;ck(r===4,"regular rank")}else{iso++;ck(r===2,"isotropic rank")}
 }
 ck(iso===p*p-1,"isotropic count");fields.push({p,regular,iso,rankHist,checks,fraction:iso/(p**3-1)})
 }
 let min=12;for(let m=1;m<4096;m++){let x=0,z=0;for(let i=0;i<6;i++){if(m>>i&1)x^=T.parent_X[i];if(m>>(i+6)&1)z^=T.parent_Z[i]}min=Math.min(min,pop(x|z))}
 ck(min===4,"distance support");
 let bounds=[];for(let e of [.000001,.0001,.001,.01,.05,.1,.2])bounds.push({infidelity:e,gapOverLocalNormUpper:4*Math.sqrt(e)/(1-4*e)});
 return {fields,golay:{minStabilizerWeight:min,locallyMaximallyMixedThrough:3,examples:bounds}};
}
console.log(JSON.stringify(verify(T),null,2));
