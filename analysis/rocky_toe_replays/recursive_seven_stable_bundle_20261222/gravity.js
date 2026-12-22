console.log(JSON.stringify((()=>{
// Exact (integer, scaled by 2) matter bracket and smooth shift convergence.
let checked=0;
for(let n=5;n<=16;n++)for(let s=1;s<=15;s++){
 const x=(k,i)=>BigInt(((i*i*k+s*(i+1)*(k+1)+3*k)%17)-8);
 const q=Array.from({length:n},(_,i)=>x(1,i)),p=q.map((_,i)=>x(2,i)),N=q.map((_,i)=>x(3,i)),M=q.map((_,i)=>x(4,i));
 const g=W=>q.map((a,i)=>{const j=(i+1)%n,k=(i+n-1)%n;return -(W[i]+W[j])*(q[j]-a)+(W[k]+W[i])*(a-q[k]);});
 const A=g(N),B=g(M);
 let exact=0n,target=0n;
 for(let i=0;i<n;i++){let j=(i+1)%n;exact+=A[i]*M[i]*p[i]-N[i]*p[i]*B[i];target+=(N[i]*M[j]-M[i]*N[j])*(p[i]+p[j])*(q[j]-q[i]);}
 if(exact!==target)throw Error('HH');
 checked++;
}
let smooth=[];
for(let n of [32,64,128,256,512]){
 const a=2*Math.PI/n,x=Array.from({length:n},(_,i)=>a*i);
 const B=x.map(t=>Math.sin(t+a/2)),G=x.map(t=>Math.cos(t+a/2)),f=x.map(t=>Math.sin(2*t));
 function L(B,v){return v.map((b,i)=>{let j=(i+1)%n,k=(i+n-1)%n;return(B[i]*(v[j]-b)+B[k]*(b-v[k]))/(2*a);});}
 const U=L(B,L(G,f)),V=L(G,L(B,f));
 let err=Math.max(...x.map((t,i)=>Math.abs(U[i]-V[i]+2*Math.cos(2*t))));
 smooth.push({n,err,overPrevious:smooth.length?smooth.at(-1).err/err:null});
}
if(smooth.at(-1).overPrevious<3.98)throw Error('convergence');
return {checked,normalizedDistanceTwoEntry:1/4,smooth};
})(),null,2));
