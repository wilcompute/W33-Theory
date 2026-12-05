function scattering(){
 const ok=(x,s)=>{if(!x)throw Error(s)},add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],conj=a=>[a[0],-a[1]],scale=(a,x)=>a.map(v=>v*x),abs2=a=>a[0]**2+a[1]**2;
 const N=33,D=2*N,m=x=>(x%N+N)%N,theta=.2,c=Math.cos(theta),s=Math.sin(theta);
 const step=Array.from({length:D},(_,i)=>{let x=Math.floor(i/2),q=i%2;return [[2*m(x+(q?-1:1))+q,[c,0]],[2*m(x+(q?1:-1))+(1-q),[0,-s]]]});
 function transport(A){let B=Array.from({length:D*D},()=>[0,0]),C=B.map(a=>a.slice());for(let i=0;i<D;i++)for(let j=0;j<D;j++)for(let [k,p] of step[i])B[k*D+j]=add(B[k*D+j],mul(p,A[i*D+j]));for(let i=0;i<D;i++)for(let j=0;j<D;j++)for(let [k,p] of step[j])C[i*D+k]=add(C[i*D+k],mul(p,B[i*D+j]));return C}
 function obs(A){let n=0,anti=0,double=0,purity=0;for(let i=0;i<D;i++)for(let j=0;j<D;j++){let a=A[i*D+j];n+=abs2(a);anti=Math.max(anti,Math.sqrt(abs2(add(a,A[j*D+i]))));if(Math.floor(i/2)===Math.floor(j/2))double+=abs2(a);let v=[0,0];for(let k=0;k<D;k++)v=add(v,mul(A[i*D+k],conj(A[j*D+k])));purity+=abs2(v)}return {norm:n,antisymmetryResidual:anti,doubleOccupation:double,oneBodyPurity:purity}}
 let A=Array.from({length:D*D},()=>[0,0]),i=2*11,j=2*21+1;A[i*D+j]=[1/Math.sqrt(2),0];A[j*D+i]=[-1/Math.sqrt(2),0];
 let runs=[];for(let chi of [0,.5,1,Math.PI]){let B=A,observations=[],maxNorm=0,maxAnti=0;for(let t=1;t<=15;t++){B=transport(B);for(let i=0;i<D;i++)for(let j=0;j<D;j++)if(Math.floor(i/2)===Math.floor(j/2))B[i*D+j]=mul(B[i*D+j],[Math.cos(chi),Math.sin(chi)]);let o=obs(B);maxNorm=Math.max(maxNorm,Math.abs(o.norm-1));maxAnti=Math.max(maxAnti,o.antisymmetryResidual);if([4,5,6,10,15].includes(t))observations.push({t,...o})}ok(maxNorm<1e-12&&maxAnti<1e-12,"fermion");runs.push({chi,maxNorm,maxAnti,observations})}
 ok(Math.abs(runs[0].observations.at(-1).oneBodyPurity-.5)<1e-12&&runs[3].observations.at(-1).oneBodyPurity<.49,"interaction");
 return {N,spinChannels:2,theta,runs};
}
console.log(JSON.stringify(scattering(),null,2));
