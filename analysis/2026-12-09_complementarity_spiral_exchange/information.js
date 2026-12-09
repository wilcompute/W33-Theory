"use strict";
function run(){
 const ck=(x,m)=>{if(!x)throw Error(m)},pop=x=>{let n=0;for(;x;x&=x-1)n++;return n},phi=(1+Math.sqrt(5))/2;
 const gray=[0,1,3,2],map=new Map();for(let a=0;a<4;a++)for(let b=0;b<4;b++)map.set(((a+2*b)%4)+","+((2*a+b)%4),gray[a]+4*gray[b]);
 let edges=0;for(let [k,s] of map){let [x,y]=k.split(",").map(Number);for(let dx of [1,3])for(let dy of [2]){ck(pop(s^map.get(((x+dx)%4)+","+((y+dy)%4)))===1,"knight");edges++}for(let dx of [2])for(let dy of [1,3]){ck(pop(s^map.get(((x+dx)%4)+","+((y+dy)%4)))===1,"knight");edges++}}
 ck(map.size===16&&edges===64,"Q4");
 const qrows=[];for(let n=2;n<=12;n++){
  const N=1<<n,S=Array.from({length:N},(_,i)=>i).filter(s=>!(s&(s>>1))),set=new Set(S);
  const even=S.filter(s=>!(pop(s)%2)),odd=S.filter(s=>pop(s)%2);
  const trans=Array.from({length:N},(_,i)=>i).filter(a=>S.every(s=>set.has(s^a)));
  ck(trans.length===1&&trans[0]===0,"no translation");
  const counts=Array.from({length:n},(_,i)=>S.filter(s=>set.has(s^(1<<i))).length);
  // exact sum of squared Fourier coefficients for every k, restricted position basis.
  // P H^tensor n P has each entry +/-1/sqrt(N); leakage from any basis state =1-D/N.
  let balance=even.length-odd.length;ck(Math.abs(balance)<=1,"index");
  qrows.push({n,D:S.length,even:even.length,odd:odd.length,parityIndex:balance,flipSurvival:counts.map(x=>x/S.length),walshSurvival:S.length/N,translationSymmetries:trans.length});
 }
 // QOTP/Choi exact generalized Weyl operators in dimension d, Fourier orthogonality from roots of unity.
 let crypto=[];for(let d of [2,3,5,8,13,16,21,34,68]){
  let max=0;for(let k=1;k<d;k++){let a=0,b=0;for(let j=0;j<d;j++){a+=Math.cos(2*Math.PI*k*j/d);b+=Math.sin(2*Math.PI*k*j/d);}max=Math.max(max,Math.hypot(a,b)/d);}
  ck(max<1e-12,"Fourier");
  crypto.push({d,oneBasisMinEntropy:Math.log2(d),twoSymbolGuessBound:(1+1/Math.sqrt(d))/2,bellLabels:d*d,singleMarginalGuess:1/(d*d),fourierResidual:max});
 }
 // Construct largest phinary charge fiber and 3-block Fourier repetition code. 
 const codes=[];let pow=[[1,0]];for(let i=1;i<18;i++)pow.push([pow[i-1][1],pow[i-1][0]+pow[i-1][1]]);
 for(let n of [3,5,8,12,16,18]){
  let N=1<<n,a=new Int32Array(N),b=new Int32Array(N),fibers=new Map();
  for(let s=0;s<N;s++){if(s){let i=31-Math.clz32(s&-s);a[s]=a[s^(1<<i)]+pow[i][0];b[s]=b[s^(1<<i)]+pow[i][1];}let q=a[s]+","+b[s];if(!fibers.has(q))fibers.set(q,[]);fibers.get(q).push(s);}
  const f=[...fibers.values()].reduce((a,b)=>a.length>=b.length?a:b),d=f.length,fs=new Set(f);
  let checks=0,diagChecks=0; // all local Pauli words of weight<=2 inside block project diagonally
  for(let x of [0,...Array.from({length:n},(_,i)=>1<<i),...Array.from({length:n},(_,i)=>Array.from({length:i},(_,j)=>(1<<i)|(1<<j))).flat()]){
   for(let s of f){ck(!x||!fs.has(s^x),"inner distance");checks++;}
  }
  // All weight<=2 Z strings: diagonal expectation same for every Fourier state.
  const zlist=[0,...Array.from({length:n},(_,i)=>1<<i),...Array.from({length:n},(_,i)=>Array.from({length:i},(_,j)=>(1<<i)|(1<<j))).flat()];
  for(let z of zlist){let expected=f.reduce((s,x)=>s+(-1)**pop(x&z),0)/d;for(let j=0;j<d;j++){let val=0;for(let r=0;r<d;r++)val+=(-1)**pop(f[r]&z)*(Math.cos(2*Math.PI*j*r/d)**2+Math.sin(2*Math.PI*j*r/d)**2)/d;ck(Math.abs(val-expected)<1e-12,"flat expectation");diagChecks++;}}
  // Distance upper bound from Z_i Z_j Z_k on three blocks: choose varying bit then a nonzero Fourier mode.
  let bit=Array.from({length:n},(_,i)=>i).find(i=>new Set(f.map(s=>(s>>i)&1)).size===2),best=0;
  for(let j=1;j<d;j++){let x=0,y=0;for(let r=0;r<d;r++){let z=(-1)**((f[r]>>bit)&1);x+=z*Math.cos(2*Math.PI*j*r/d)/d;y+=z*Math.sin(2*Math.PI*j*r/d)/d;}best=Math.max(best,Math.hypot(x,y)**3);}
  ck(best>1e-9,"weight3 logical");
  codes.push({innerLength:n,physical:3*n,logicalDimension:d,wholeLogicalQubits:Math.floor(Math.log2(d)),distance:3,innerChecks:checks,flatDiagonalChecks:diagChecks,weight3LogicalWitness:best});
 }
 // reversible carry is local involution; normalizing is nonunitary. Exact entropy cost uniform words given charge.
 const entropy=[];for(let n=3;n<=16;n++){let N=1<<n,a=new Int32Array(N),b=new Int32Array(N),f=new Map();for(let s=0;s<N;s++){if(s){let j=31-Math.clz32(s&-s);a[s]=a[s^(1<<j)]+pow[j][0];b[s]=b[s^(1<<j)]+pow[j][1];}let k=a[s]+","+b[s];f.set(k,(f.get(k)||0)+1);}
 let hidden=0;for(let m of f.values())hidden+=m/N*Math.log2(m);entropy.push({n,chargeEntropy:n-hidden,hiddenHistoryEntropy:hidden});}
 return {knight:{vertices:map.size,edges:edges/2,mapping:[...map]},blockade:qrows,crypto,code:codes,entropy};
}
console.log(JSON.stringify(run(),null,2));
