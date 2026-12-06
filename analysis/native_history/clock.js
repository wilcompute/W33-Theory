function clock(){
 const rows=[];for(let T of [4,8,16,32,64,128]){let angles=[0,.1,Math.PI/4,Math.PI/2,Math.PI];let vals=angles.map(theta=>{let eig=Array.from({length:T},(_,k)=>2-2*Math.cos((2*Math.PI*k+theta)/T)).sort((a,b)=>a-b);return {theta,energy:eig[0],scaled:T*T*eig[0],gap:eig[1]-eig[0]}});rows.push({T,openGap:2-2*Math.cos(Math.PI/T),ring:vals})}
 // Explicit matrix check on a noncommuting 2-level history, using real rotations.
 let T=7,angles=[.3,-.8,.6,.4,-.2,.9,.7],R=t=>[[Math.cos(t),-Math.sin(t)],[Math.sin(t),Math.cos(t)]],mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,i)=>s+x*B[i][j],0))),tr=A=>A[0].map((_,i)=>A.map(r=>r[i])),I=[[1,0],[0,1]],G=[I];for(let i=0;i<T-1;i++)G.push(mul(R(angles[i]),G[i]));let residual=0;for(let i=0;i<T-1;i++){let D=mul(tr(G[i+1]),mul(R(angles[i]),G[i]));for(let j=0;j<2;j++)for(let k=0;k<2;k++)residual=Math.max(residual,Math.abs(D[j][k]-I[j][k]))}
 let theta=angles.reduce((a,b)=>a+b,0),hol=mul(tr(G[0]),mul(R(angles[T-1]),G[T-1])),want=R(theta);for(let j=0;j<2;j++)for(let k=0;k<2;k++)residual=Math.max(residual,Math.abs(hol[j][k]-want[j][k]));
 return {rows,explicit:{T,theta,residual},note:"Rotation check uses commuting rotations; telescoping proof applies to arbitrary unitary updates. Clock stiffness and energy origin are not determined by history."}
}
console.log(JSON.stringify(clock(),null,2));
