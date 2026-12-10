'use strict';
function golden(){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},a=(x,y)=>[x[0]+y[0],x[1]+y[1]],neg=x=>x.map(t=>-t),sub=(x,y)=>a(x,neg(y)),m=(x,y)=>[x[0]*y[0]+x[1]*y[1],x[0]*y[1]+x[1]*y[0]+x[1]*y[1]],zero=[0,0],one=[1,0],phi=[0,1],qkey=q=>q.flat().join(),e=[ [2,0],zero,zero,zero],x=[zero,[2,0],zero,zero],y=[one,neg(phi),zero,sub(phi,one)];
function qm(q,r){let [w,x,y,z]=q,[W,X,Y,Z]=r;let v=[sub(sub(sub(m(w,W),m(x,X)),m(y,Y)),m(z,Z)),a(a(m(w,X),m(x,W)),sub(m(y,Z),m(z,Y))),a(a(m(w,Y),m(y,W)),sub(m(z,X),m(x,Z))),a(a(m(w,Z),m(z,W)),sub(m(x,Y),m(y,X)))];ck(v.flat().every(t=>t%2===0),"integrality");return v.map(t=>t.map(a=>a/2))}
let H=[e],ix=new Map([[qkey(e),0]]);for(let q of H)for(let r of [x,y]){let z=qm(q,r),k=qkey(z);if(!ix.has(k)){ix.set(k,H.length);H.push(z)}ck(H.length<=120,"overflow")}ck(H.length===120,"group");
let nrm=q=>q.reduce((s,x)=>a(s,m(x,x)),zero);ck(H.every(q=>nrm(q).join()==="4,0"),"norm");let types={};H.forEach(q=>{let z=q.filter(x=>x.some(t=>t!==0)).length;types[z]=(types[z]||0)+1});ck(types[1]===8&&types[3]===96&&types[4]===16,"roots");
let maps=[];for(let p of [11,19]){let mod=x=>(x%p+p)%p,inv=x=>R(p).find(y=>mod(x*y)===1),f=R(p).find(x=>mod(x*x-x-1)===0),I=[1,0,0,1],X=[0,p-1,1,0],Y=p===11?[0,7,3,1]:[3,10,5,17],mm=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]].map(mod),K=I.map((v,i)=>mod((2*Y[i]-v+f*X[i])*inv(f-1))),J=mm(K,X),B=[I,X,J,K],red=q=>R(4).map(i=>mod(inv(2)*q.reduce((s,v,j)=>s+(v[0]+f*v[1])*B[j][i],0))),A=H.map(red);ck(new Set(A.map(a=>a.join())).size===120,"injective");let checks=0;for(let i of R(120))for(let j of R(120)){ck(mm(A[i],A[j]).join()===red(qm(H[i],H[j])).join(),"product");checks++}maps.push({p,phi:f,basis:B,checks,images:A})}
let A=H.filter(q=>{let t=q.flat().find(x=>x!==0);return t>0}),id=new Map(A.map((q,i)=>[qkey(q),i])),canon=q=>q.flat().find(x=>x!==0)>0?q:q.map(neg),S=H.filter(q=>q[0].join()===phi.join());ck(S.length===12&&A.length===60,"axes");
let adj=A.map(q=>S.map(s=>id.get(qkey(canon(qm(q,s))))));ck(adj.every((a,i)=>new Set(a).size===12&&a.every(j=>adj[j].includes(i))),"graph");
let mat=adj.map(a=>R(60).map(i=>+a.includes(i))),mul=(A,B)=>A.map(r=>R(60).map(j=>r.reduce((s,x,k)=>s+x*B[k][j],0))),powers=[R(60).map(i=>R(60).map(j=>+(i===j))),mat];for(let k=2;k<=5;k++)powers.push(mul(powers[k-1],mat));
// t(t-12)(t+3)(t^2-4t-16)
let co=[0,576,0,0,0,1]; // recompute polynomial exactly
let poly=[1];for(let f of [[0,1],[-12,1],[3,1],[-16,-4,1]]){let z=Array(poly.length+f.length-1).fill(0);poly.forEach((v,i)=>f.forEach((w,j)=>z[i+j]+=v*w));poly=z}
ck(R(60).every(i=>R(60).every(j=>poly.reduce((s,c,k)=>s+c*powers[k][i][j],0)===0)),"spectral polynomial");
let traces=powers.map(a=>a.reduce((s,r,i)=>s+r[i],0));return {rootTypes:types,quaternions:H,finiteMaps:maps,antipodalGraph:{vertices:60,degree:12,poly,traces,adj}}
}
console.log(JSON.stringify(golden(),null,2));
