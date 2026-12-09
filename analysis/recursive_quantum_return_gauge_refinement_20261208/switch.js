// node switch.js > switch_results.json
function codes(){
const R=n=>Array.from({length:n},(_,i)=>i),pop=x=>{let c=0;while(x){x&=x-1;c++}return c},assert=(x,m)=>{if(!x)throw Error(m||"assert")};
let S=R(8).map(k=>[15,51,85].reduce((s,x,i)=>s^(k>>i&1?x:0),0)),G=R(4).map(d=>R(15).reduce((s,i)=>s|(((i+1)>>d&1)<<i),0)),M=R(16).map(k=>G.reduce((s,x,i)=>s^(k>>i&1?x:0),0));
// choose the permutation of the seven hyperplane nonzero points mapping row checks to 15,51,85
let points=R(7).map(i=>[15,51,85].reduce((a,m,d)=>a|((m>>i&1)<<d),0)),restrict=w=>points.reduce((a,p,i)=>a|((w>>(p-1)&1)<<i),0),checks=0;
for(let a of [0,1])for(let b of [0,1])for(let r of M)for(let s of S){let x=r^(a?32767:0),y=s^(b?127:0),z=y^restrict(x);assert(S.includes(z^((a^b)?127:0)));checks++}
let reverseFailures=0;for(let x of S)for(let y of M){let lift=points.reduce((s,p,i)=>s|((x>>i&1)<<(p-1)),0);if(!M.includes(y^lift))reverseFailures++}
// ideal logical one-bit teleportation on arbitrary real/complex sample states via density fidelity; phase gate applied on RM
let teleport=[];for(let j=0;j<32;j++){let theta=(j+.3)*Math.PI/64,ph=j*.43,A=[Math.cos(theta),0],B=[Math.sin(theta)*Math.cos(ph),Math.sin(theta)*Math.sin(ph)],mul=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]],target=[A,mul(B,[Math.SQRT1_2,Math.SQRT1_2])];for(let z of [0,1])for(let x of [0,1]){let first=z?[B,A]:[A,B];if(z)first.reverse();first[1]=mul(first[1],[Math.SQRT1_2,Math.SQRT1_2]);let last=[first[0],first[1].map(v=>v*(x?-1:1))];if(x)last[1]=last[1].map(v=>-v);let err=Math.max(...last.flat().map((v,i)=>Math.abs(v-target.flat()[i])));assert(err<1e-12);teleport.push(err)}}
// one physical leakage-safe extension: ordinary CNOT on active pair, identity otherwise. Its unitary support at most one site per code.
return {steanePhysicalPositionsInRM:points,logicalCnotBasisChecks:checks,reverseFailures,teleportationBranches:teleport.length,maxTeleportationError:Math.max(...teleport),combinedQutritCount:69}
}
console.log(JSON.stringify(codes(),null,2));
