// Exact nested clock refinement: coarse qutrit tensor fine address, not both order-three powers.
const assert=(x,m)=>{if(!x)throw Error(m)};
const rows=[];
for(const r of [1,2,3,4,5,6,7]){
 const N=3**r,M=N/3,mod=(x,p)=>(x%p+p)%p;
 const coarseX=j=>mod(j+M,N),coarseZ=j=>Math.floor(j/M);
 const fineX=j=>mod(j+1,N);
 let checks=0,carry=0;
 for(let j=0;j<N;j++){
  assert(mod(coarseZ(coarseX(j))-coarseZ(j),3)===1,'coarse commutator');
  assert(coarseX(coarseX(coarseX(j)))===j,'coarse order');
  const a=j%M,b=Math.floor(j/M),k=fineX(j);
  assert(k%M===mod(a+1,M)&&Math.floor(k/M)===mod(b+(a===M-1?1:0),3),'carry');
  assert(j===a+M*b,'mixed radix');checks+=4;
  if(a===M-1)carry++;
 }
 const naivePhase=M*M%N;
 assert(naivePhase===(r===1?1:0),'naive pair');
 rows.push({r,N,fine_address_dimension:M,naive_commutator_exponent_mod_N:naivePhase,coarse_phase_exponent_mod_3:1,checks,carry_states:carry});
}
const result={rows,total_checks:rows.reduce((s,r)=>s+r.checks,0),
  note:'Exact algebraic embedding via a tensor factor; does not determine physical refinement geometry or action scale.'};
if(typeof process!=='undefined')console.log(JSON.stringify(result,null,2));
