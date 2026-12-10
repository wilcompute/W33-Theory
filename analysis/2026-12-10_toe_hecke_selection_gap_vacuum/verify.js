"use strict";
function verify(){
const ck=(x,m)=>{if(!x)throw Error(m)},sum=a=>a.reduce((s,x)=>s+x,0),perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,j)=>j!==i)).map(y=>[x,...y])):[[]],W=perm([1,2,3]).flatMap(p=>Array.from({length:8},(_,m)=>p.map((x,i)=>(m>>i&1)?-x:x))),I=n=>Array.from({length:n},(_,i)=>i),base=[5,3,1],fl=x=>Math.floor(x/12);
function count(t,u){let y=t.map((x,i)=>12*x+Math.sign(u[i])*base[Math.abs(u[i])-1]),c=[0,0,0];for(let i=0;i<3;i++){c[0]+=Math.abs(fl(y[i]-6)-fl(base[i]-6));c[2]+=Math.abs(fl(y[i])-fl(base[i]));for(let j=i+1;j<3;j++)for(let s of [-1,1])c[1]+=Math.abs(fl(y[i]+s*y[j])-fl(base[i]+s*base[j]))}return c}
let key=(t,u)=>t.join(",")+";"+u.join(","),right=(t,u,s)=>{t=t.slice();u=u.slice();for(let i=0;i<3;i++){let k=Math.abs(u[i]);if(s===0&&k===1){t[i]+=Math.sign(u[i]);u[i]*=-1}else if(s===3&&k===3)u[i]*=-1;else if(s===1||s===2){if(k===s)u[i]+=Math.sign(u[i]);else if(k===s+1)u[i]-=Math.sign(u[i])}}return [t,u]};
let data=[];
for(let R=0;R<=4;R++)for(let sign of [[-1,-1,1],[1,-1,-1]]){let v=new Map(),norm=0;for(let a=-R;a<=R;a++)for(let b=-R;b<=R;b++)for(let c=-R;c<=R;c++)for(let u of W){let t=[a,b,c],n=count(t,u),e=sum(n.map((x,i)=>x*sign[i])),z=3**(e/2)*(-1)**sum(n.filter((_,i)=>sign[i]<0));v.set(key(t,u),{t,u,z,n:sum(n)});norm+=z*z}
let out=Array.from({length:4},()=>new Map());function add(M,k,x){M.set(k,(M.get(k)||0)+x)}
for(let [k,x] of v)for(let s=0;s<4;s++){let [t,u]=right(x.t,x.u,s),l=sum(count(t,u));ck(Math.abs(l-x.n)===1,"adjacency length");add(out[s],k,x.z*(l<x.n?3:1)/4);add(out[s],key(t,u),Math.sqrt(3)*x.z/4)}
let e1=sum([...out[1].values()].map(x=>x*x)),e2=sum([...out[2].values()].map(x=>x*x)),Q=new Map();for(let [k,x] of out[0])add(Q,k,x);for(let [k,x] of out[3])add(Q,k,x);for(let [k,x] of v)add(Q,k,-x.z);let ep=sum([...Q.values()].map(x=>x*x));data.push({R,sign,norm,energy:(e1+e2+ep)/norm,mid:(e1+e2)/norm,endpoint:ep/norm})}
const m=168,B=3*m,logGap=Math.log10(2)-2*m*Math.log10(B);
let shapes=[];for(let x of [[2,2,2,-3,-3],[1,1,0,-1,-1],[2,1,0,-1,-2],[4,-1,-1,-1,-1]]){let n=Math.sqrt(30/sum(x.map(v=>v*v))),y=x.map(v=>v*n),roots=[];for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)roots.push(y[i]-y[j]);shapes.push({diagonal:y,norm2:sum(y.map(v=>v*v)),unbrokenSU5AdjointDim:4+2*roots.filter(v=>Math.abs(v)<1e-9).length,trace27fifth:sum(y.flatMap((v,i)=>y.slice(i+1).map(w=>(v+w)**5)))-sum(y.map(v=>v**5))})}
return {hecke:data,PFgap:{m,B,log10GapOverJLower:logGap},adjoint:shapes};
}
console.log(JSON.stringify(verify(),null,2));
