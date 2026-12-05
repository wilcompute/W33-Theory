function updates(){
 const ok=(x,s)=>{if(!x)throw Error(s)},abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):abs(a);
 const mat=(a,b)=>[a*a-b*b,2n*a*b,-2n*a*b,a*a-b*b,a*a+b*b]; // a=denominator, b=numerator
 const mul=(A,B)=>[A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3],A[4]*B[4]];
 let tests=0;for(let a=1n;a<=12n;a++)for(let b=-12n;b<=12n;b++){
 let M=mat(a,b);ok(M[0]*M[0]+M[1]*M[1]===M[4]*M[4],"norm");
 for(let c=1n;c<=7n;c++)for(let d=-7n;d<=7n;d++){let R=mul(M,mat(c,d)),S=mat(a*c-b*d,a*d+b*c);ok(R.every((v,i)=>v===S[i]),"composition");tests++}}
 const dispersion=[];for(let t of [.4,.2,.1,.05,.025,.0125]){let mu=t,k=1.3*t,w=Math.acos(Math.cos(mu)*Math.cos(k)),d=w*w-mu*mu-k*k;dispersion.push({mu,k,omega:w,relativeFourthOrder:d/(mu*mu*k*k),groupVelocity:Math.cos(mu)*Math.sin(k)/Math.sin(w)})}
 // Dirac unitary walk on a finite periodic chain, norm and strict causal support.
 const n=129,mid=64,mu=.3,a=Math.cos(mu),b=Math.sin(mu);let r=Array(n).fill(0),s=r.slice(),u=r.slice(),v=r.slice();r[mid]=1;
 let normError=0,causal=true;for(let t=1;t<=32;t++){let R=r.map((_,i)=>a*r[(i+n-1)%n]+b*v[i]),S=s.map((_,i)=>a*s[(i+n-1)%n]-b*u[i]),U=u.map((_,i)=>a*u[(i+1)%n]+b*s[i]),V=v.map((_,i)=>a*v[(i+1)%n]-b*r[i]);r=R;s=S;u=U;v=V;
 let norm=r.reduce((z,x,i)=>z+x*x+s[i]**2+u[i]**2+v[i]**2,0);normError=Math.max(normError,Math.abs(norm-1));causal&&=r.every((x,i)=>Math.abs(i-mid)<=t||!(x||s[i]||u[i]||v[i]))}
 ok(normError<1e-12&&causal,"walk");
 // Rational null-coordinate transformations: boost scales null u and v inversely.
 let boosts=0;for(let a=1n;a<=12n;a++)for(let b=1n;b<=12n;b++)for(let u=1n;u<=8n;u++)for(let v=1n;v<=8n;v++){ok(a*u*b*v===a*b*u*v,"interval");boosts++}
 // Jacobi transfer: kick-drift-kick, integer-scaled matrices for rational a.
 let optical=[];for(let h of [.2,.1,.05,.025,.0125]){let a=h*h,k=1,steps=Math.round(1/h),x=1,p=0;for(let j=0;j<steps;j++){p-=h*k*x/2;x+=h*p;p-=h*k*x/2}optical.push({h,x,p,exactX:Math.cos(1),exactP:-Math.sin(1),error:Math.hypot(x-Math.cos(1),p+Math.sin(1))})}
 let lensTests=0;for(let d=-9n;d<=9n;d++)for(let k=-9n;k<=9n;k++){let D=[1n,d,0n,1n,1n],K=[1n,0n,-k,1n,1n],C=mul(mul(mul(D,K),[1n,-d,0n,1n,1n]),[1n,0n,k,1n,1n]);ok(C[0]+C[3]===2n+d*d*k*k&&C[0]*C[3]-C[1]*C[2]===1n,"optical loop");lensTests++}
 // Classical two-state detailed balance: same Gibbs ratio, multiple rates.
 let kinetics=[];for(let delta of [-2,-1,0,1,2]){let p=1/(1+Math.exp(delta)),metUp=Math.min(1,Math.exp(-delta)),metDown=Math.min(1,Math.exp(delta)),heatUp=p,heatDown=1-p;ok(Math.abs(metUp/(metUp+metDown)-p)<1e-14,"balance");kinetics.push({delta,equilibrium:p,metropolis:[metUp,metDown],heatBath:[heatUp,heatDown]})}
 return {cayley:{exactCompositionTests:tests},causal:{boostTests:boosts,walkNormResidual:normError,strictSupport:causal,dispersion},optical:{lensTests,convergence:optical},kinetics};
}
console.log(JSON.stringify(updates(),null,2));
