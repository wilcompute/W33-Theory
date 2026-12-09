function gravity(){
const ck=(x,m)=>{if(!x)throw Error(m)},p=101,mod=x=>(x%p+p)%p,rank=(A,n)=>{A=A.map(r=>r.map(mod));let k=0;for(let j=0;j<n;j++){let i=k;while(i<A.length&&!A[i][j])i++;if(i===A.length)continue;[A[i],A[k]]=[A[k],A[i]];let u=1;while(u*A[k][j]%p!==1)u++;for(let l=j;l<n;l++)A[k][l]=A[k][l]*u%p;for(let i=k+1;i<A.length;i++){let u=A[i][j];for(let l=j;l<n;l++)A[i][l]=(A[i][l]-u*A[k][l]+p*p)%p;}k++;}return k;};
const row=([t,x,y,z])=>[t*t,x*x,y*y,z*z,2*t*x,2*t*y,2*t*z,2*x*y,2*x*z,2*y*z],metric=[1,-1,-1,-1,0,0,0,0,0,0],dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
let nulls=[],timelike=[];for(let t=1;t<=6;t++)for(let x=-6;x<=6;x++)for(let y=-6;y<=6;y++)for(let z=-6;z<=6;z++){let a=row([t,x,y,z]),s=dot(a,metric);if(s===0)nulls.push(a);if(s>0)timelike.push(a);}
ck(rank(nulls,10)===9&&rank(timelike,10)===10,"tomography");let basis=[];for(let a of nulls)if(rank([...basis,a],10)>basis.length)basis.push(a);
 // Exact entropy relative deficit for Bernoulli states, first law plus positivity; Hessian = Fisher.
 const entropy=q=>-q*Math.log(q)-(1-q)*Math.log(1-q),samples=[];let max=0;for(let q of [.1,.2,.4,.5,.8,.9])for(let e of [-.04,-.01,.01,.04]){let r=q+e,K=e*Math.log((1-q)/q),dS=entropy(r)-entropy(q),D=r*Math.log(r/q)+(1-r)*Math.log((1-r)/(1-q));ck(D>=0,"relative entropy");max=Math.max(max,Math.abs(K-dS-D));samples.push({q,e,deficit:K-dS,relativeEntropy:D,quadratic:e*e/(2*q*(1-q))});}
 // fixed volume area coefficient in spatial dimension n, from small ball curvature expansion
 let dimensions=[];for(let n=2;n<=8;n++){// A(R)=Omega R^(n-1)(1-Rscalar R²/(6n)); fixed volume dr/R=Rscalar R²/(6n(n+2))
 let areaPerScalar=(n-1)/(6*n*(n+2))-1/(6*n);ck(Math.abs(areaPerScalar+1/(2*n*(n+2)))<1e-15,"area");dimensions.push({spatial:n,areaCoefficientPerScalarCurvature:areaPerScalar,areaCoefficientPerG00:2*areaPerScalar,modularEnergyCoefficientWithout2PiOmega:1/(n*(n+2))});}
return {nullDirections:nulls.length,timelikeDirections:timelike.length,nullRank:9,timelikeRank:10,nullKernel:metric,nullBasis:basis,entropyResidual:max,entropySamples:samples,smallBall:dimensions,conditionalRelation:"fixed-volume area entropy eta*A plus local CFT vacuum modular entropy implies G_uu=(2pi/eta)T_uu up to vacuum reference; null-only data imply G-8piGT=lambda*g, conservation makes lambda constant",scope:"supplied metric, small-ball expansion, local CFT vacuum modular Hamiltonian and entropy equilibrium; not microscopic gravity or numeric G"};
}
console.log(JSON.stringify(gravity(),null,2));
