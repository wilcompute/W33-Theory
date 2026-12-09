function localGraphs(){
 const mod=x=>(x%3+3)%3,points=(n)=>Array.from({length:3**n},(_,i)=>Array.from({length:n},(_,j)=>Math.floor(i/3**j)%3)).filter(a=>a.find(x=>x)===1),w=points(4),q=points(5).filter(a=>mod(a[0]*a[1]+a[2]*a[3]+a[4]**2)===0);
 const sym=(a,b)=>mod(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1]),orth=(a,b)=>mod(a[0]*b[1]+a[1]*b[0]+a[2]*b[3]+a[3]*b[2]+2*a[4]*b[4]);
 function spec(P,pair){
  const pts=P.filter(a=>pair(P[0],a)!==0),N=pts.length,A=pts.map((a,i)=>pts.map((b,j)=>BigInt(i!==j&&pair(a,b)===0))),degree=Number(A[0].reduce((s,x)=>s+x,0n));let B=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>BigInt(i===j))),tr=[0n],c=[1n];
  for(let n=1;n<=N;n++){B=B.map(r=>Array.from({length:N},(_,j)=>r.reduce((s,x,i)=>s+x*A[i][j],0n)));tr.push(B.reduce((s,r,i)=>s+r[i],0n));let z=0n;for(let j=1;j<=n;j++)z-=c[n-j]*tr[j];if(z%BigInt(n))throw Error("Newton");c.push(z/BigInt(n));}
  const original=c.map(String),roots={};for(let r=-degree;r<=degree;r++){let x=BigInt(r);while(c.length>1){let b=[c[0]];for(let j=1;j<c.length;j++)b.push(c[j]+x*b.at(-1));if(b.at(-1)!==0n)break;roots[r]=(roots[r]||0)+1;c=b.slice(0,-1);}}
  return {vertices:N,degree,integerEigenvalues:roots,remainingFactor:c.map(String),charpoly:original,traces:tr.slice(1,7).map(String)};
 }
 return {W33:spec(w,sym),Q43:spec(q,orth)};
}
console.log(JSON.stringify(localGraphs(),null,2));
