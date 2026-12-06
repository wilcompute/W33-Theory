function injection(){
 let rows=[];const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],phase=t=>[Math.cos(t),Math.sin(t)],dist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
 // Data CNOT control, encoded target ancilla exp(-i theta Z)|+>. Measure ancilla logical Z.
 for(let theta of [.1,Math.PI/8,Math.PI/4]){let branches=[];for(let m=0;m<2;m++){let K=Array.from({length:2},(_,x)=>phase(-theta*(1-2*(m^x))).map(v=>v/Math.sqrt(2))),correct=Array.from({length:2},(_,x)=>phase(m?-2*theta*(1-2*x):0)),target=Array.from({length:2},(_,x)=>phase(-theta*(1-2*x))),err=Math.max(...K.map((v,x)=>dist(mul(v.map(y=>y*Math.sqrt(2)),correct[x]),target[x])));branches.push({m,probability:.5,correctionAngle:m?2*theta:0,residual:err})}rows.push({theta,branches})}
 return {rows,logicalAncilla:"Target logical qubit in exp(-i theta Z)|+>, all other 51 in |+>. Transversal CNOT followed by destructive CSS logical Z readout. For theta=pi/4, correction is a Pauli Z up to phase; arbitrary theta requires extra resource/recursive correction.",distance:"Two-block unitary stage exactly d=8; measurement and ancilla preparation have separate requirements."};
}
console.log(JSON.stringify(injection(),null,2));
