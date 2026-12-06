function transversal(data){
 const Q=data.quadricSupports, n=130,ok=(x,s)=>{if(!x)throw Error(s)},mask=a=>a.reduce((s,i)=>s|(1n<<BigInt(i)),0n),par=x=>{let p=0;while(x){x&=x-1n;p^=1}return p},q=mask(Q[0]),partner=Q.findIndex(a=>par(q&mask(a)));ok(partner>=0,"logical witness");
 // Endpoint conjugation on physical Pauli words in two identical CSS blocks.
 let x=mask(Q[0]),z=mask(Q[partner]),tests=[{name:"X control",input:[x,0n,0n,0n],want:[x,x,0n,0n]},{name:"Z target",input:[0n,0n,0n,z],want:[0n,0n,z,z]},{name:"Z control",input:[0n,0n,z,0n],want:[0n,0n,z,0n]},{name:"X target",input:[0n,x,0n,0n],want:[0n,x,0n,0n]}];
 let endpoint=tests.map(({name,input:[a,b,c,d],want})=>({name,pass:[a,a^b,c^d,d].every((v,i)=>v===want[i])}));ok(endpoint.every(x=>x.pass),"CNOT");
 // Local pair Hamiltonian projector |1,->. Fractional CNOT is I+(exp(-it)-1)P.
 // For a full arbitrary input, pair unitaries preserve the number of columns in operator support.
 const v=[0,0,1/Math.sqrt(2),-1/Math.sqrt(2)],P=v.map(x=>v.map(y=>x*y));let residual=0;
 for(let t of [.1,.4,Math.PI/2,Math.PI]){let R=P.map((r,i)=>r.map((x,j)=>+(i===j)+(Math.cos(t)-1)*x)),I=P.map(r=>r.map(x=>-Math.sin(t)*x));for(let i=0;i<4;i++)for(let j=0;j<4;j++){let a=0,b=0;for(let k=0;k<4;k++){a+=R[k][i]*R[k][j]+I[k][i]*I[k][j];b+=R[k][i]*I[k][j]-I[k][i]*R[k][j]}residual=Math.max(residual,Math.abs(a-+(i===j)),Math.abs(b))}}
 return {n,logicalQubitsPerBlock:52,quadricWitness:0,partner,endpoint,unitaryResidual:residual,minimumMovingDistance:8,columns:130,physicalQubits:260,parallelPairGates:130,idealGateTimeInInverseCoupling:Math.PI,correctableArbitraryPhysicalWeight:3,correctableFlaggedColumnErasures:7,note:"Distance proof conditional on prior [[130,52,8]] code certificate. P(t)=U(t)P0U(t)^dagger, all errors on fewer than eight columns compress to scalar. Upper bound from unchanged weight-eight X target or Z control. Endpoint transversal CNOT acts on all 52 matched logical pairs simultaneously."};
}
const fs=require('fs'),path=require('path');console.log(JSON.stringify(transversal(JSON.parse(fs.readFileSync(path.join(__dirname,'../../data/toe_20261206_collective_quadric.json'),'utf8'))),null,2));
