"use strict";
const calc=function calc(){
 const rows=[];for(let I of [.125,.25,.5,1,2,4,16,64]){
  // two resonant scalar-pair states j=+2,-2. Rotor hard shifts by opposite j transfer.
  // charge sector C=2: rotor 0,4, degenerate free matter energies omitted.
  const v=1/288,delta=8/I,theta=.5*Math.atan2(2*v,delta),gap=Math.hypot(delta,2*v);
  const transition=4*v*v/(delta*delta+4*v*v);
  rows.push({I,rotorEnergyCost:delta,coupling:v,levelGap:gap,maxTransition:transition,groundMinusWeight:Math.sin(theta)**2});
 }
 let checks=0;for(let R of [2,4,8,16])for(let j of [-2,2])for(let r=-R;r<=R;r++){let k=-j,t=r+j-k;if(t>=-R&&t<=R){if(k+t!==j+r)throw Error('charge');checks++}}
 // Exact support growth of nearest-neighbour infinitesimal orthogonal transformations.
 let closure=[];for(let N of [4,8,16,32]){let S=new Set(Array.from({length:N-1},(_,i)=>i+','+(i+1))),sizes=[S.size];while(true){let T=new Set(S);for(let a of S)for(let b of S){let A=a.split(',').map(Number),B=b.split(',').map(Number);let common=A.filter(i=>B.includes(i));if(common.length===1){let e=A.concat(B).filter(i=>i!==common[0]).sort((a,b)=>a-b);T.add(e.join(','))}}if(T.size===S.size)break;S=T;sizes.push(S.size)}if(S.size!==N*(N-1)/2)throw Error('closure');closure.push({N,sizes,final:S.size,maxRange:N-1})}
 return {rows,hardShiftChecks:checks,closure,scope:"Two-state resonant scalar comparator with supplied dynamical rotor, exactly charge-preserving hard shift; finite I breaks bare energy resonance, no gravitational local Ward algebra. Exact so(N) edge generator Lie closure on a path, not a general no-go for discrete diffeomorphisms."}
};
console.log(JSON.stringify(calc(),null,2));
