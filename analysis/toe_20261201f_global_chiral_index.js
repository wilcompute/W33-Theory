'use strict';
function globalIndex(){
 const add=(a,b)=>a.map((x,i)=>x+b[i]), neg=a=>a.map(x=>-x), zero=[0,0,0,0], sq=a=>a.flatMap(x=>a.map(y=>x*y)), sum=(xs,n)=>xs.reduce(add,Array(n).fill(0)), assert=(ok)=>{if(!ok)throw Error("identity failed")},eq=(a,b)=>a.every((x,i)=>x===b[i]);
 const R=Array.from({length:5},(_,i)=>i===4?[-1,-1,-1,-1]:Array.from({length:4},(_,j)=>+(i===j)));
 const C=R.slice(0,3),W=R.slice(3), pairs=a=>a.flatMap((x,i)=>a.slice(i+1).map(y=>add(x,y)));
 const reps={Q:C.flatMap(x=>W.map(y=>add(x,y))),uc:pairs(C),dc:C.map(neg),L:W.map(neg),ec:pairs(W),nc:[zero]};
 const q=Object.fromEntries(Object.entries(reps).map(([k,v])=>[k,sum(v.map(sq),16)]));
 const c=sum(C,4),twiceN2=add(sum(W.map(sq),16),neg(sq(c))),twiceN3=add(sum(C.map(sq),16),neg(sq(c)));
 assert(eq(add(add(q.Q,neg(q.uc)),neg(q.dc)),twiceN2.map(x=>3*x)));
 assert(eq(add(q.L,neg(q.ec)),twiceN2));
 const all=Object.values(reps).flat(), cubic=a=>a.flatMap(x=>a.flatMap(y=>a.map(z=>x*y*z)));
 assert(sum(all,4).every(x=>x===0));assert(sum(all.map(cubic),64).every(x=>x===0));
 const coeff={Q:[2,3,3,6],uc:[1,0,2,3],dc:[1,0,1,3],L:[0,1,1,2],ec:[0,0,1,1],nc:[0,0,0,1]};
 let count=0,frac=0; const sample=[];
 for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++)for(let k=-3;k<=3;k++)for(let g=-4;g<=4;g+=2){
 const I=Object.fromEntries(Object.entries(coeff).map(([r,[u,v,w,d]])=>[r,u*a+v*b+w*k-d*g]));
 assert(I.Q-I.uc-I.dc===3*b);assert(I.L-I.ec-I.nc===b);assert(Object.values(I).reduce((x,y)=>x+y,0)===4*(a+b+2*k)-16*g);
 count++;if(k%6!==0)frac++;
 if(a===0&&b===0&&k===1&&g===0)sample.push(I);
 }
 return {basis:"n3=-int c2(E3), n2=-int c2(E2), k=int c1(E3)^2/2, g=int p1/24",index_coefficients:coeff,symbolic_quadratic_and_cubic_checks:true,integer_parameter_checks:count,fractional_color_or_weak_flux_checks:frac,pure_determinant_flux_index:sample[0],scope:"Closed spin four-manifold; index identities, not construction of a non-Abelian overlap operator or an instanton solution."};
}
console.log(JSON.stringify(globalIndex(),null,2));
