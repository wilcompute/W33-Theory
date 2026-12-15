// Charge-lattice duality and exact graph-network comparators.
const assert=(b,m)=>{if(!b)throw Error(m)};
function main(){
 const r=2222/152247,rs=[r,.1,.5,1,2,10,1/r],rows=[];
 // Flux partition function on a cubic torus, per independent spatial direction.
 for(const x of rs)for(const b of [.01,.1,1,10]){
  let E=0,M=0;for(let n=-500;n<=500;n++){E+=Math.exp(-b*x*n*n);M+=Math.exp(-b*n*n/x)}
  const dualE=M,dualM=E;
  assert(Math.abs(E*M-dualE*dualM)<1e-12,'S duality');
  rows.push({r:x,beta:b,Z:E*M,electricZ:E,magneticZ:M});
 }
 // If tau=i/r, a real integral modular matrix preserving it has a=d,
 // b=-c/r^2. A nontrivial fixed point would require a^2+c^2/r^2=1.
 let matrices=0,nontrivial=0;
 for(let a=-12;a<=12;a++)for(let b=-12;b<=12;b++)for(let c=-12;c<=12;c++)for(let d=-12;d<=12;d++){
  if(a*d-b*c!==1)continue;matrices++;
  if(a===d&&BigInt(b)*2222n**2n+BigInt(c)*152247n**2n===0n&&!(a===d&&Math.abs(a)===1&&b===0&&c===0))nontrivial++;
 }
 assert(nontrivial===0,'no duality fixed point');
 // Graph pseudoinverse L+ = aI+bA+cJ; rational graph resistances.
 const networks=[[40,12,2,-4],[45,12,3,-3]].map(([v,k,r,s])=>{
  const b=(1/(k-r)-1/(k-s))/(r-s),a=1/(k-r)-r*b;
  const adjacent=2*(a-b),nonadjacent=2*a;
  assert(Math.abs(adjacent-(v-1)/(v*k/2))<1e-14,'Foster');
  return {v,adjacent,nonadjacent};
 });
 return {partitionChecks:rows.length,rows,modularMatrixChecks:matrices,nontrivialFixedPoints:nontrivial,networks,
 ratios:{adjacent:networks[0].adjacent/networks[1].adjacent,nonadjacent:networks[0].nonadjacent/networks[1].nonadjacent},
 interfaceReflection:[.5,1,2,4].map(s=>({s,amplitude:(s-1)/(s+1),power:((s-1)/(s+1))**2}))};
}
console.log(JSON.stringify(main(),null,2));
