function localEnergy(){
 const rows=[];for(let N of [3,5,9,17,33,65]){let hopping=.2,base=Array.from({length:N},(_,k)=>1+2*hopping*(1-Math.cos(2*Math.PI*k/N))),alt=base.map(x=>x+2*Math.PI);let max=0,half=0;for(let k=0;k<N;k++){max=Math.max(max,Math.hypot(Math.cos(base[k])-Math.cos(alt[k]),Math.sin(base[k])-Math.sin(alt[k])));half=Math.max(half,Math.hypot(Math.cos(base[k]/2)-Math.cos(alt[k]/2),Math.sin(base[k]/2)-Math.sin(alt[k]/2)))}
 // Both generators are nearest-neighbor on a bosonic single-particle band, with vacuum fixed in Fock space.
 let coeff=[];for(let d=0;d<Math.floor(N/2)+1;d++){let re=0,im=0;for(let k=0;k<N;k++){let theta=2*Math.PI*(k<=Math.floor(N/2)?k:k-N)/N;re+=theta*Math.cos(2*Math.PI*k*d/N)/N;im+=theta*Math.sin(2*Math.PI*k*d/N)/N}coeff.push({d,abs:Math.hypot(re,im),im})}
 rows.push({N,integerTickResidual:max,halfTickOneParticleRelativeToVacuum:half,baseGap:base[0],alternateGap:alt[0],shiftPrincipalLog:coeff})}
 return {rows,note:"H' = H + 2pi N_particle in tick units; positive, translation invariant, nearest neighbor and vacuum fixed, same exact stroboscopic U on full number-conserving Fock space. If number superselected, distinction needs charge-neutral pair or neutral excitation; neutral spins with integer excitation number offer a same-Hilbert-space observable. Shift U(k)=exp(-ik) cannot have continuous periodic scalar log due to winding. Finite odd ring principal log has algebraic 1/d tails; not proof no finite-size nontranslation-invariant log."}
}
console.log(JSON.stringify(localEnergy(),null,2));
