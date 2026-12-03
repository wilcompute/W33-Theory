"use strict";
const calc=function calc(){
 const pairs=[[0,0],[0,1],[0,2],[1,1],[1,2],[2,2]],Z=[0,0,0],p=(e=Z,c=1)=>new Map(c?[[e.join(","),c]]:[]),add=(...ps)=>{let m=new Map;for(let a of ps)for(let [k,v] of a){let s=(m.get(k)||0)+v;if(s)m.set(k,s);else m.delete(k)}return m},sc=(a,c)=>new Map([...a].map(([k,v])=>[k,v*c]).filter(([k,v])=>v)),mul=(a,b)=>{let m=new Map;for(let [k,v] of a)for(let [l,u] of b){let x=k.split(",").map(Number),y=l.split(",").map(Number);let t=x.map((v,i)=>v+y[i]).join(","),s=(m.get(t)||0)+v*u;if(s)m.set(t,s);else m.delete(t)}return m},unit=(i,c)=>p(Z.map((_,j)=>i===j?c:0)),d=[0,1,2].map(i=>add(unit(i,1),sc(unit(i,-1),-1))),dc=[add(unit(0,2),sc(unit(0,-2),-1)),sc(d[1],2),sc(d[2],2)],s2=add(unit(0,2),p(Z,2),unit(0,-2)),s=add(unit(0,1),unit(0,-1)),diag=[p(Z,8),sc(s,4),sc(s,4),sc(s2,2),sc(s2,2),sc(s2,2)];
 function G(q){return pairs.map(([i,j])=>[0,1,2].map(a=>add(sc(q[i],a===j?1:0),sc(q[j],a===i?1:0))))}
 function C(q){return [pairs.map(([i,j])=>i===j?sc(add(...q.filter((_,k)=>k!==i).map(v=>mul(v,v))),-1):sc(mul(q[i],q[j]),2))]}
 let E=C(d)[0].map((_,a)=>a===3?sc(mul(d[2],d[2]),-1):a===5?sc(mul(d[1],d[1]),-1):a===4?sc(mul(d[1],d[2]),2):p(Z,0)),vec=[-1,0,0,1,0,1];
 let H=pairs.map((_,i)=>pairs.map((_,j)=>add(i===j?diag[i]:p(Z,0),sc(E[j],vec[i])))),X=[0,1,2].map(i=>[0,1,2].map(j=>i!==j?p(Z,0):i===0?sc(s,4):sc(s2,2)));
 const mm=(a,b)=>a.map(r=>b[0].map((_,j)=>add(...r.map((v,i)=>mul(v,b[i][j]))))),same=(a,b)=>a.every((r,i)=>r.every((v,j)=>!add(v,sc(b[i][j],-1)).size));
 if(!same(mm(G(d),X).map(r=>r.map(v=>sc(v,2))),mm(H,G(dc))))throw Error("G");
 if(!same(mm(C(d),H),C(dc).map(r=>r.map(v=>sc(v,2)))))throw Error("C");
 const phase=(indices,coarse,sign)=>p(Z.map((_,i)=>sign*indices.filter(j=>i===j).length*(coarse&&i===0?2:1)));
 H=H.map((r,i)=>r.map((v,j)=>mul(mul(phase(pairs[i],false,1),v),phase(pairs[j],true,-1))));
 X=X.map((r,i)=>r.map((v,j)=>mul(mul(phase([i],false,1),v),phase([j],true,-1))));
 function raw(a){return a.map(r=>r.map(v=>[...v].map(([k,c])=>{let u=k.split(",").map(Number);if(u.some(x=>x%2))throw Error("half phase");return [u.map(x=>x/2),c]})))}
 return {gaugeIdentity:true,curvatureIdentity:true,denominator:8,H:raw(H),X:raw(X),scope:"Exact integer half-phase Laurent proof, converted to integer-power raw filters. Coarse spacing doubled only along x, gradient and scalar curvature use physical anisotropic derivatives. Not full local canonical map."}
};
console.log(JSON.stringify(calc(),null,2));
