function stableWall(){
 const ck=(x,m)=>{if(!x)throw Error(m)},rows=[];
 for(let t of [.25,.4,.7,.9])for(let L of [4,8,12,16,32,64]){
 let A=Array.from({length:L},(_,i)=>t**i),n2=A.reduce((s,x)=>s+x*x,0);
 // ||Q^-1||F exact, scaled by t^L; upper from normalized left/right test on inverse.
 let f=Array.from({length:L},(_,j)=>(j+1)*t**(2*j)).reduce((a,b)=>a+b,0);
 let b=0;for(let i=0;i<L;i++)for(let j=i;j<L;j++)b+=A[i]*A[L-1-j]*t**(L-1-j+i)/n2;
 let lo=t**L/Math.sqrt(f),hi=t**L/b,trial=t**L/Math.sqrt(n2);
 ck(lo<=hi*(1+1e-12)&&hi<=trial*(1+1e-12),"bound");
 rows.push({t,L,lower:lo,upper:hi,trial,relativeWidth:(hi-lo)/lo});
 }
 return {rows,proof:"Q=tI-S, t^L Q^-1 has upper triangular entries t^(L-1-j+i). Frobenius norm upper bounds operator norm; contraction against unit left/right geometric vectors lower bounds operator norm. Inverting gives certified analytic enclosure; evaluated floating point, no interval arithmetic."};
}
console.log(JSON.stringify(stableWall(),null,2));
