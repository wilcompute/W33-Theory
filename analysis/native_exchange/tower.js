function tower(){
 const rows=[],mod=x=>(x%3+3)%3,ph=[[1,0],[0,1],[-1,-1]];
 for(let m=2;m<=5;m++){let R=3**m,N=R*R,n=N-1,orth=N/3-3,nonorth=2*N/3,w=1-3/R,secs=[{mult:1,a:0,b:N},{mult:(N-3+2*R)/4,a:N/3-1-2*R/3,b:nonorth-R/3},{mult:(N-3-2*R)/4,a:N/3-1+2*R/3,b:nonorth+R/3},{mult:(N-1)/4,a:orth,b:nonorth-R},{mult:(N-1)/4,a:orth,b:nonorth+R}];if(secs.reduce((s,x)=>s+x.mult,0)!==n)throw Error("dimension");if(secs.reduce((s,x)=>s+x.mult*(nonorth-x.b),0)!==0||secs.reduce((s,x)=>s+x.mult*(nonorth-x.b)**2,0)!==n*nonorth)throw Error("trace");
 let at=secs.map(s=>s.a+w*s.b),E=N*w;if(Math.abs(Math.min(...at)-E)>1e-8||secs.filter((s,i)=>Math.abs(at[i]-E)<1e-8).reduce((s,x)=>s+x.mult,0)!==(N+R)/2)throw Error("cross");
 // Exact character sum via independent coordinate factors, for deterministic representative pairs.
 let checks=0;for(let k=0;k<25;k++){let i=1+(k*7919)%n,j=k%5===0?i:1+(k*104729+17)%n,coords=x=>Array.from({length:2*m},(_,l)=>Math.floor(x/3**l)%3),a=coords(i),b=coords(j),c=a.map((x,l)=>mod(x-b[l]));let prod=1;for(let l=0;l<2*m;l++){let q=c[(l+m)%(2*m)],s=ph[0][0]+ph[q][0]+ph[mod(2*q)][0],t=ph[0][1]+ph[q][1]+ph[mod(2*q)][1];if(t!==0)throw Error("character");prod*=s}if(prod-1!==N*+(i===j)-1)throw Error("orthogonality");checks++}
 rows.push({m,vertices:n,orthogonalDegree:orth,nonorthogonalDegree:nonorth,criticalWeight:w,criticalEnergy:E,criticalMultiplicity:(N+R)/2,magneticGround:nonorth-R,normalizedMagneticGround:1-3/(2*R),checks,sectors:secs})}
 return {rows,formula:"For V=F3^(2m), r=3^m and N=r², critical w=1-3/r, E=N-3r, multiplicity (N+r)/2. Unnormalized ground gap above crossing grows with r at fixed w>1; no cosmological energy or continuum dynamics implied."};
}
console.log(JSON.stringify(tower(),null,2));
