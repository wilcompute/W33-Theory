// Exact finite commuting-constraint Hamiltonian, all 3^9 basis states.
const mod=x=>(x%3+3)%3,assert=(x,m)=>{if(!x)throw Error(m)};
const V=d=>Array.from({length:3**d},(_,i)=>Array.from({length:d},(_,j)=>Math.floor(i/3**j)%3));
const eq=(a,b)=>a.every((x,i)=>x===b[i]);
// Coordinates a,b,t,x1,x2,c1,c2,y1,y2.
const gauss=([a,b,t,x1,x2,c1,c2])=>[mod(t-a*b),mod(c1-t*x1),mod(c2-t*x2)];
const shift=(v,j)=>{
 let w=v.slice(),[a,b,t,x1,x2]=v;
 if(j===0){w[0]++;w[2]+=b;w[5]+=b*x1;w[6]+=b*x2;}
 if(j===1){w[1]++;w[2]+=a;w[5]+=a*x1;w[6]+=a*x2;}
 if(j===2){w[3]++;w[5]+=t;}
 if(j===3){w[4]++;w[6]+=t;}
 if(j===4)w[7]++;
 if(j===5)w[8]++;
 return w.map(mod);
};
let gauge=0,commute=0,orders=0,physical=0;
for(const v of V(9)){
 if(gauss(v).every(x=>x===0))physical++;
 for(let i=0;i<6;i++){
  const x=shift(v,i);
  assert(eq(gauss(v),gauss(x)),'gauge');gauge++;
  assert(eq(v,shift(shift(x,i),i)),'order');orders++;
  for(let j=i+1;j<6;j++){assert(eq(shift(x,j),shift(shift(v,j),i)),'commute');commute++;}
 }
}
assert(physical===729,'physical dimension');
// H = sum_i (2I-U_i-U_i^*) + 3 sum_j (I-P_j)
// equivalent to six independent qutrit momentum modes and three charge penalties.
const hist={};
for(const v of V(9)){const e=3*v.filter(x=>x!==0).length;hist[e]=(hist[e]||0)+1;}
assert(hist[0]===1&&hist[3]===18,'gap');
// Resource graph: physical zero-charge basis uniform gives + state under nonlinear encoding.
// Two physical CZs supply desired quartic phase. All basis checks.
let phase=0;
for(const [a,b,x1,x2,y1,y2] of V(6)){
 const t=mod(a*b),c1=mod(t*x1),c2=mod(t*x2);
 assert(mod(c1*y1+c2*y2)===mod(a*b*(x1*y1+x2*y2)),'phase');phase++;
}
const result={hilbert_dimension:3**9,physical_dimension:physical,gauge_commutation_checks:gauge,
 shift_order_checks:orders,pairwise_shift_commutation_checks:commute,ground_degeneracy:1,gap:3,
 energy_multiplicities:hist,quartic_phase_checks:phase,maximum_shift_support:7,
 constraint_support:3,physical_phase_support:2};
if(typeof process!=='undefined')console.log(JSON.stringify(result,null,2));
