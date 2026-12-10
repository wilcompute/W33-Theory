'use strict';
const input=[{"p":11,"h":[[0,10,1,0],[1,5,4,10],[3,1,1,8],[7,7,7,4]]},{"p":19,"h":[[0,18,1,0],[1,9,4,18],[8,12,12,11],[1,13,13,18]]}];
function duality(cases){
let R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)};
return cases.map(({p,h})=>{let mod=x=>(x%p+p)%p,inv=x=>R(p).find(y=>mod(x*y)===1),mul=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]].map(mod),det=a=>mod(a[0]*a[3]-a[1]*a[2]),adj=a=>[a[3],mod(-a[1]),mod(-a[2]),a[0]],canon=a=>a.map(x=>mod(x*inv(a.find(x=>x)))),seen=new Set(),out=[];
for(let a of R(p))for(let b of R(p))for(let c of R(p))for(let d of R(p)){let g=[a,b,c,d];if(!det(g))continue;g=canon(g);if(seen.has(g.join()))continue;seen.add(g.join());if(h.every((x,i)=>canon(mul(mul(g,x),adj(g))).join()===canon(h[3-i]).join()))out.push(g)}
ck(out.length===1,"unique duality");let g=out[0],square=canon(mul(g,g));ck(square.join()==="1,0,0,1"&&!R(p).some(t=>mod(t*t)===det(g)),"outer involution");return {p,g,det:det(g),order:2,rankReversal:4,outer:true}
})}
console.log(JSON.stringify(duality(input),null,2));
