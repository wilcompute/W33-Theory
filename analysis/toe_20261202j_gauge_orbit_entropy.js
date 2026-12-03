"use strict";
const calc=function calc(G){
 const mod=x=>(x%3+3)%3;
 function rank(rows){let piv=new Map;for(let row of rows){let r=new Map(row);while(r.size){let j=Math.min(...r.keys()),v=r.get(j),q=piv.get(j);if(!q){if(v===2)for(let [k,x] of r)r.set(k,mod(2*x));piv.set(j,r);break}for(let [k,x] of q){let y=mod((r.get(k)||0)-v*x);if(y)r.set(k,y);else r.delete(k)}}}return piv.size}
 let out=[];for(let L of [4,6,8]){let V=L**3,pts=Array.from({length:V},(_,i)=>[Math.floor(i/L**2),Math.floor(i/L)%L,i%L]),ix=x=>x.reduce((a,b)=>a*L+(b%L+L)%L,0),rows=pts.flatMap(x=>Array.from({length:6},(_,a)=>{let r=new Map;for(let [k,B] of G)for(let b=0;b<3;b++){let j=3*ix(x.map((u,i)=>u+k[i]))+b,v=mod((r.get(j)||0)+B[a][b]);if(v)r.set(j,v);else r.delete(j)}return r})),rg=rank(rows);if(rg!==3*V-(L%3?3:6))throw Error("rank");
  for(let w of [1,2,3,4].filter(w=>w<L)){let A=[],B=[];for(let i=0;i<rows.length;i++)(pts[Math.floor(i/6)].every(x=>x<w)?A:B).push(rows[i]);let ra=rank(A),rb=rank(B),s=ra+rb-rg;out.push({L,w,rankG:rg,rankA:ra,rankB:rb,entropyTrits:s,boundaryArea:6*w*w,entropyPerArea:s/(6*w*w)})}
 }
 return {rows:out,scope:"Exact entanglement entropy of uniform gauge-orbit stabilizer basis state for metric-site cubes. Matter source register is fixed computational basis, any dressed translation is tensor product X and does not change bipartite entropy. Not vacuum graviton area law, boundary code reconstruction or gravity entropy."}
};
const G=[[[0,0,0],[[-2,0,0],[-1,-1,0],[-1,0,-1],[0,-2,0],[0,-1,-1],[0,0,-2]]],[[0,0,1],[[0,0,0],[0,0,0],[1,0,0],[0,0,0],[0,1,0],[0,0,2]]],[[0,1,0],[[0,0,0],[1,0,0],[0,0,0],[0,2,0],[0,0,1],[0,0,0]]],[[1,0,0],[[2,0,0],[0,1,0],[0,0,1],[0,0,0],[0,0,0],[0,0,0]]]];
console.log(JSON.stringify(calc(G),null,2));
