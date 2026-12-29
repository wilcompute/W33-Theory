const result=(()=>{
// H27 signed actuator: coherent syndrome recovery versus postselection.
const assert=(x,m)=>{if(!x)throw Error(m)},v=8/3,sv=Math.sqrt(v),hist=[[-3,12,0,57,3,12],[-2,30,1,48,4,3],[-4,3,-1,48,2,30]];
const add=([a,b],[c,d])=>[a+c,b+d],scale=([a,b],k)=>[a*k,b*k],mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],conj=([a,b])=>[a,-b],abs2=([a,b])=>a*a+b*b;
function state(e){return hist.map(l=>{let A=[0,0],B=[0,0],Ap=[0,0];for(let i=0;i<l.length;i+=2){let s=l[i],p=l[i+1]/81,z=[Math.cos(s*e),Math.sin(s*e)];A=add(A,scale(z,p));B=add(B,scale(z,p*s/sv));Ap=add(Ap,scale(mul([0,1],z),p*s));}return{A,B,Ap}})}
let rows=[];for(let e of [0.01,0.03,0.1,0.2,1/3,0.5,1]){let Q=state(e),p0=Q.reduce((s,q)=>s+abs2(q.A),0)/3,p1=Q.reduce((s,q)=>s+abs2(q.B),0)/3,p=p0+p1,FA=abs2(Q.map(q=>q.A).reduce(add,[0,0]))/(9*p0),Fr=(abs2(Q.map(q=>q.A).reduce(add,[0,0]))+abs2(Q.map(q=>q.B).reduce(add,[0,0])))/(9*p),der=2*Q.reduce((s,q)=>s+mul(conj(q.A),q.Ap)[0],0)/3,flagFI=der**2/(p0*(1-p0)),Y=2*Q.reduce((s,q)=>s+mul(conj(q.A),q.B)[1],0)/3;
assert(p<=1+1e-12&&p>=p0&&flagFI<=4*v+1e-8,"bounds");
rows.push({epsilon:e,postSelectAcceptance:p0,postSelectCondF:FA,syndromeRecoveryAcceptance:p,syndromeCondF:Fr,signedYUnconditional:Y,flagFI,QFI:4*v,scaledRejection:(1-p)/e**4,scaledInfidelity:Math.max(0,1-Fr)/e**6,signedSlope:Y/e})}
const mor=hist.map(l=>Array.from({length:5},(_,k)=>{let s=0;for(let i=0;i<l.length;i+=2)s+=l[i+1]*l[i]**k;return s}));assert(mor.every(a=>a[0]===81&&a[1]===0&&a[2]===216&&a[3]===0),"orthogonality");
return {moments:mor,QFI:4*v,leadingSignedSlope:2*sv,leadingRecoveredRejection:26/9,leadingRecoveredInfidelity:4/27,rows};
})();
console.log(JSON.stringify(result,null,2));
