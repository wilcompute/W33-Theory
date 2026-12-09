function reusableClock(){
const R=n=>Array.from({length:n},(_,i)=>i),I=[[1,0],[0,1]],X=[[0,1],[1,0]],Z=[[1,0],[0,-1]],dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),m=(a,b)=>a.map(r=>b[0].map((_,j)=>r.reduce((s,x,k)=>s+x*b[k][j],0))),out=[];
for(let angle of [Math.PI*2/3,Math.PI/2,Math.PI*2/3+.01,Math.PI*2/3-.01]){let gates=[];for(let a of [0,1])for(let b of [0,1]){let x=a+b*Math.cos(angle),z=b*Math.sin(angle),f=Math.hypot(x,z),H=X.map((r,i)=>r.map((v,j)=>x*v+z*Z[i][j])),U=I.map((r,i)=>r.map((v,j)=>[Math.cos(Math.PI*f)*v,f?-Math.sin(Math.PI*f)*H[i][j]/f:0])),phase=a||b?-1:1,err=Math.max(...U.flat().map(([r,i],k)=>Math.hypot(r-phase*I.flat()[k],i)));gates.push({a,b,f,U,err})}out.push({angle,gates,maxError:Math.max(...gates.map(x=>x.err))})}
let exact=out[0];if(exact.maxError>1e-12)throw Error("return");
return {out,scope:"two independent data qubits and reusable mediator, exact static two-body comparator; logical Pauli interactions supplied, native microscopic W33 embedding unproved"}
}
console.log(JSON.stringify(reusableClock(),null,2));
