"use strict";
function run(){
const a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),A=(x,s)=>{if(!x)throw Error(s)},add=(x,y)=>[x[0]+y[0],x[1]+y[1]],mul=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]-x[1]*y[1]],con=x=>[x[0]-x[1],-x[1]],sc=(x,s)=>x.map(v=>v*s),nz=x=>x[0]||x[1],mat=(n,k,f)=>a(n,i=>a(k,j=>f(i,j))),pairs=n=>a(n,i=>a(n-i,j=>[i,i+j])).flat(),om=[[1,0],[0,1],[-1,-1]],W=mat(4,4,(i,j)=>[+(i===j),0]);
for(let s of [[0,1,-1,1],[1,0,-1,-1],[1,-1,0,1],[1,1,1,0]])for(let i=0;i<3;i++)for(let j=0;j<3;j++){let n=0;W.push(s.map(v=>v?sc(om[[0,i,j][n++]],v):[0,0]))}
function sym(M){let p=pairs(M.length);return p.map(([i,j])=>p.map(([k,l])=>{let v=mul(M[i][k],M[j][l]);return k===l?v:add(v,mul(M[i][l],M[j][k]))}))}
let C=mat(55,55,()=>[0,0]),ops=[];for(let w of W)for(let e of [1,2]){let d=w.reduce((s,x)=>s+mul(x,con(x))[0],0),R=mat(4,4,(i,j)=>add([3*(i===j),0],sc(mul(add(om[e],[-1,0]),mul(w[i],con(w[j]))),3/d))),S=sym(sym(R));C=C.map((r,i)=>r.map((x,j)=>add(x,S[i][j])));if(e===1)ops.push(S)}
const p2=pairs(4),p4=pairs(10).map(([i,j])=>p2[i].concat(p2[j]).sort().join(",")),groups=new Map();p4.forEach((v,i)=>{if(!groups.has(v))groups.set(v,[]);groups.get(v).push(i)});let q=[];for(let ids of groups.values())for(let i of ids.slice(1))q.push([ids[0],i]);A(q.length===20,"20");
for(let [i,j] of q)for(let k=0;k<55;k++){let z=add(add(C[i][k],sc(C[j][k],-1)),[324*((k===i)-(k===j)),0]);A(!nz(z),"Veronese eigen")}
let rel=[];for(let j=0;j<4;j++){let ids=a(4,i=>i).filter(i=>i!==j),signs=[[1,-1,1],[1,-1,-1],[1,-1,1],[1,1,1]][j];let row=a(55,()=>0);for(let k=0;k<3;k++)row[groups.get([j,ids[k],ids[k],ids[k]].sort().join(","))[0]]=signs[k];rel.push(row)}let row=a(55,()=>0);row[groups.get("0,1,2,3")[0]]=1;rel.push(row);
const rmul=(r,M)=>a(M[0].length,j=>r.reduce((s,v,i)=>add(s,mul(v,M[i][j])),[0,0])),rrel=rel.map(r=>r.map(v=>[v,0]));
for(let r of rrel){let out=rmul(r,C);for(let ids of groups.values()){let z=ids.reduce((s,i)=>add(s,add(out[i],sc(r[i],-81*32))),[0,0]);A(!nz(z),"quartic eigen")}}
let Q=mat(55,55,(i,j)=>[+(i===j),0]);for(let e of [-4,32,20]){let F=C.map((r,i)=>r.map((v,j)=>add(v,[-81*e*(i===j),0])));Q=Q.map(r=>rmul(r,F))}A(Q.every(r=>r.every(v=>!nz(v))),"full polynomial");
let t=C.reduce((s,r,i)=>s+r[i][0],0)/81,t2=0;for(let i=0;i<55;i++)for(let j=0;j<55;j++)t2+=mul(C[i][j],C[j][i])[0]/81**2;A(t===680&&Math.abs(t2-(20*16+5*1024+30*400))<1e-7,"traces");
const m=x=>(x%7+7)%7,toF=x=>m(x[0]+2*x[1]);
function comm(dim,Ms){let piv=new Map(),inv=x=>a(7,i=>i).find(i=>m(i*x)===1);for(let M of Ms)for(let i=0;i<dim;i++)for(let j=0;j<dim;j++){let r=a(dim*dim,()=>0);for(let k=0;k<dim;k++){r[i*dim+k]+=M[k][j];r[k*dim+j]-=M[i][k]}r=r.map(v=>m(v));for(let k=0;k<r.length;k++)if(r[k]){if(piv.has(k)){let d=r[k],p=piv.get(k);for(let z=k;z<r.length;z++)r[z]=m(r[z]-d*p[z])}else{let u=inv(r[k]);r=r.map(v=>m(v*u));piv.set(k,r);break}}if(piv.size===dim*dim-1)return 1}return dim*dim-piv.size}
let V=ops.map(S=>q.map(([i,j])=>q.map(([k,l])=>{return toF(add(S[j][l],sc(S[i][l],-1)))})));
let U=ops.map(S=>rrel.map(r=>{let out=rmul(r,S);return rel.map(v=>{let i=v.findIndex(Boolean),ids=groups.get(p4[i]),z=ids.reduce((s,k)=>add(s,out[k]),[0,0]);return toF(sc(z,v[i]))})}));
let cv=comm(20,V),cu=comm(5,U);A(cv===1&&cu===1,"irreducibility");
return {status:"PASS",scaled_by:81,annihilator:[-4,20,32],multiplicities:[20,30,5],trace:t,trace2:t2,veronese_commutant_mod7:cv,quartic_commutant_mod7:cu}
}
console.log(JSON.stringify(run(),null,2));
