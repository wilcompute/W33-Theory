"use strict";
const calc=function calc(){
 // Use normalized trace coordinates: three diagonal variables and three 8-vectors.
 // Cubic N diagonal term + 24 diagonal-square terms + 64 octonion trilinear terms.
 // Norm of cubic coefficient in derivative pairing: product factorial times coefficient squared.
 const terms=[{type:"diagonal",count:1,coefficient_square_times4:4,factorial:1},{type:"diag_off_square",count:24,coefficient_square_times4:1,factorial:2},{type:"octonion_triple",count:64,coefficient_square_times4:2,factorial:1}];
 const A=terms.reduce((s,r)=>s+r.count*r.coefficient_square_times4*r.factorial,0)/4;
 const B=3+24/2,C=6;
 const rows=[];for(let n=0;n<=20;n++){let d=A*n+B*n*(n-1)+C*n*(n-1)*(n-2)/6;if(d!==n*(n+4)*(n+8))throw Error("Bernstein");rows.push([n,d])}
 // Rational inversion of principal symbols, at sample coordinates.
 let checks=0;
 for(let y of [1,2,3])for(let x of [-2,0,2])for(let t of [1,3,5])for(let py of [-2,1])for(let px of [-1,2])for(let pt of [1,2]){
  const e1=y*px,e2=x,e3=y,h1=y*py-x*px,h2=y*py+2*x*px+3*t*pt,f1=x*py-t/y**2;
  let yy=e3,xx=e2,ppx=e1/yy,ppy=(h1+xx*ppx)/yy,tt=yy**2*(xx*ppy-f1),ppt=(h2-yy*ppy-2*xx*ppx)/(3*tt);
  if(Math.max(...[yy-y,xx-x,tt-t,ppy-py,ppx-px,ppt-pt].map(Math.abs))>1e-10)throw Error("inverse");checks++;
 }
 return {determinant_pairing:A,linear_quadratic_pairing:B,linear_cube_pairing:C,lowering_polynomial:"n(n+4)(n+8)",rows,symbol_inverse_checks:checks,scope:"Exact coefficient-count Bernstein calculation, rational symbol inversion formula (numerical controls only, algebraic identity given in report)."}
};
console.log(JSON.stringify(calc(),null,2));
