"use strict";
const calc=function calc(G,h){
 const p=3,mod=x=>(x%3+3)%3;
 const rank=rows=>{let piv=new Map;for(let row of rows){let r=new Map(row);while(r.size){let j=Math.min(...r.keys()),v=r.get(j),q=piv.get(j);if(!q){if(v===2)for(let [k,x] of r)r.set(k,mod(2*x));piv.set(j,r);break}for(let [k,x] of q){let y=mod((r.get(k)||0)-v*x);if(y)r.set(k,y);else r.delete(k)}}}return piv.size};
 let out=[];
 for(let L of [5,6,8]){
 let V=L**3,P=Array.from({length:V},(_,i)=>[Math.floor(i/L**2),Math.floor(i/L)%L,i%L]),ix=x=>x.reduce((a,b)=>a*L+(b%L+L)%L,0),shift=[2,2,2],hv=new Map(h.h.map(([k,c])=>{let a=k.split(",").map(Number),j=a.pop();return [6*ix(a.map((u,i)=>u+shift[i]))+j,c]}));
 let rows=P.flatMap(x=>Array.from({length:6},(_,a)=>{let r=new Map;for(let [k,B] of G)for(let b=0;b<3;b++){let j=3*ix(x.map((u,i)=>u+k[i]))+b,v=mod((r.get(j)||0)+B[a][b]);if(v)r.set(j,v);else r.delete(j)}return r}));
 let rg=rank(rows),raug=rank(rows.map((r,i)=>new Map([...r,...(hv.has(i)?[[3*V,hv.get(i)]]:[])])));if(raug!==rg+1)throw Error("logical not independent");
 function stats(pred,label){let A=[],B=[],Ap=[],Bp=[];for(let i=0;i<rows.length;i++){let yes=pred(P[Math.floor(i/6)],i%6,i),r=rows[i],q=new Map([...r,...(hv.has(i)?[[3*V,hv.get(i)]]:[])]);(yes?A:B).push(r);(yes?Ap:Bp).push(q)}let a=rank(A),b=rank(B),s=a+b-rg,da=rank(Ap)-a,db=rank(Bp)-b;return {L,label,s,distinguishesZ:!!da,supportsX:!db,complementDistinguishesZ:!!db,complementSupportsX:!da,type:da?(db?"Z_only":"full"):(db?"none":"X_only")}}
 for(let w=1;w<L;w++)for(let start=0;start<L;start++)out.push(stats(x=>((x[0]-start+L)%L)<w,`slab:${start}:${w}`));
 for(let w=1;w<L;w++)out.push(stats(x=>x.every(u=>u<w),`cube:${w}`));
 if(L===5){let seed=20261202,rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32};for(let t=0;t<40;t++){let f=Array.from({length:6*V},()=>rand()<.2+.6*(t%5)/4);out.push(stats((x,a,i)=>f[i],`random-coordinate:${t}`))}for(let a=0;a<6;a++)out.push(stats((x,j)=>j===a,`component:${a}`));}
 }
 return {cases:out.length,types:Object.fromEntries(["full","Z_only","X_only","none"].map(t=>[t,out.filter(x=>x.type===t).length])),examples:Object.fromEntries(["full","Z_only","X_only","none"].map(t=>[t,out.find(x=>x.type===t)||null])),rows:out,scope:"Rank-based exact logical channel classification for supplied gauge orbit plus one compact Weyl pair. No gravitational vacuum or black-hole entropy."}
};
const G=[[[0,0,0],[[-2,0,0],[-1,-1,0],[-1,0,-1],[0,-2,0],[0,-1,-1],[0,0,-2]]],[[0,0,1],[[0,0,0],[0,0,0],[1,0,0],[0,0,0],[0,1,0],[0,0,2]]],[[0,1,0],[[0,0,0],[1,0,0],[0,0,0],[0,2,0],[0,0,1],[0,0,0]]],[[1,0,0],[[2,0,0],[0,1,0],[0,0,1],[0,0,0],[0,0,0],[0,0,0]]]];
const h={"h":[["0,1,0,0",1],["0,1,-1,0",2],["0,1,1,0",2],["-1,1,0,0",2],["1,0,0,3",2],["1,0,-1,3",1],["1,0,1,3",1],["1,-1,0,3",1],["1,1,0,0",2],["1,1,0,3",1]],"v":[["1,1,0,1",2],["1,1,0,2",2],["1,1,0,4",2],["1,1,1,1",1],["1,2,0,2",1],["2,1,0,4",2],["0,1,0,0",2],["0,1,0,1",1],["0,1,0,2",1],["0,1,0,4",2],["0,1,1,0",1],["0,1,1,1",2],["0,2,0,0",1],["0,2,0,2",2],["0,2,1,0",2]],"bounds":[[-1,2],[-1,2],[-1,1]],"stride":4,"pairs":8,"checks":64,"commutation":"Z_i X_j = omega^delta_ij X_j Z_i","scope":"Exact compact physical logical Weyl pairs, source-free tensor CSS, on infinite lattice or sufficiently large period without wrap overlap. Arbitrary logical non-Clifford Hamiltonian encoded via Weyl expansion commutes with checks. Not native TT oscillator operator or graviton."};
console.log(JSON.stringify(calc(G,h),null,2));
