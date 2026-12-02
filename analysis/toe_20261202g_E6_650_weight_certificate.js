"use strict";
const calc=function calc(){
 let roots=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(let a of [-2,2])for(let b of [-2,2]){let r=Array(8).fill(0);r[i]=a;r[j]=b;roots.push(r)}
 for(let i=0;i<256;i++){let r=Array.from({length:8},(_,j)=>i>>j&1?-1:1);if(r.filter(x=>x<0).length%2===0)roots.push(r)}
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),key=x=>x.join(","),add=(a,b)=>a.map((x,i)=>x+b[i]),scale=(a,c)=>a.map(x=>c*x),P=r=>r.map((x,i)=>i<5?3*x:r[5]+r[6]+r[7]),Y=[-2,-2,-2,3,3,0,0,0],E=roots.filter(r=>r[5]===r[6]&&r[6]===r[7]),A=roots.filter(r=>r.slice(0,5).every(x=>!x)&&r[5]+r[6]+r[7]===0),B=new Map();
 for(let r of roots){if(E.includes(r)||A.includes(r))continue;let k=[r[5]-r[6],r[6]-r[7]].join(",");if(!B.has(k))B.set(k,[]);B.get(k).push(P(r))}
 if(B.size!==6||[...B.values()].some(a=>a.length!==27))throw Error("bucket");
 const W=[...B.values()][0],ys=W.map(w=>dot(w,Y)/6);if(ys.some(y=>!Number.isInteger(y)))throw Error("charge");
 const S=W.map((w,i)=>w.slice(0,5).every(x=>x===w[0])&&ys[i]===0?i:-1).filter(i=>i>=0);if(S.length!==2)throw Error("singlets");
 if(W.some(w=>dot(w,w)!==48))throw Error("weight norm");
 const gram=Array.from({length:8},(_,i)=>Array.from({length:8},(_,j)=>W.reduce((s,w)=>s+w[i]*w[j],0)));
 for(let i=0;i<8;i++)for(let j=0;j<8;j++){let v=i<5||j<5?216*+(i===j):72;if(gram[i][j]!==v)throw Error("gram")}
 const y2=ys.map(x=>x*x),m=y2.reduce((a,b)=>a+b,0),v=W.reduce((s,w,i)=>add(s,scale(w,y2[i])),Array(8).fill(0));
 let Q=W.map((w,i)=>216*y2[i]-8*m-dot(w,v));if(Q.reduce((a,b)=>a+b,0)||W[0].some((_,j)=>W.reduce((s,w,i)=>s+w[j]*Q[i],0)))throw Error("projection");
 const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);let g=Q.reduce((a,b)=>gcd(a,b),0);Q=Q.map(x=>x/g);
 let map=new Map(W.map((w,i)=>[key(w),i]));
 const rs=E.map(r=>{let trans=[];for(let i=0;i<27;i++){let j=map.get(key(add(W[i],scale(r,3))));if(j!==undefined)trans.push([i,j])}if(!trans.length)throw Error("root action");return {r,trans,Qfixed:trans.every(([i,j])=>Q[i]===Q[j]),singletFixed:trans.every(([i,j])=>!S.includes(i))}});
 let SM=rs.filter(a=>a.Qfixed&&a.singletFixed),SMtarget=E.filter(r=>r.slice(5).every(x=>!x)&&dot(r,Y)===0);
 if(SM.length!==8||SMtarget.length!==8||SM.some(a=>!SMtarget.some(r=>key(r)===key(a.r))))throw Error("SM");
 if(dot(W[S[0]],W[S[0]])*dot(W[S[1]],W[S[1]])===dot(W[S[0]],W[S[1]])**2)throw Error("Cartan rank");
 return {weights:W,charges:ys,Q,projection_gcd:g,singlet_indices:S,commuting_root_count:rs.filter(a=>a.Qfixed).length,SM_roots:SM.map(a=>a.r),stabilizer_dimension:4+SM.length,scope:"Independent exact weight proof of a pure real 650 direction and two SM-singlet 27 vectors. No local file dependency, no potential or vacuum dynamics."}
};
console.log(JSON.stringify(calc(),null,2));
