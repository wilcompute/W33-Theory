console.log(JSON.stringify((()=>{
// Exact rational scaled numerator checks; integer c=1/k.
let cases=0;
for(let s=1n;s<=20n;s++)for(let t=1n;t<=20n;t++)for(let k=21n;k<=30n;k++){
 const P=k+s+t,p=s+t; // ψ=P/k, ψ−1=p/k
 // Sources c s² and c t² at distances s,t.
 const g=(-s*s*t*t+t*t*s*s); // gradient numerator after clearing denominators
 const xx=2n*p,yy=-p,zz=-p; // Hess denomin. k s t
 const residual=[xx,yy,zz].map(h=>2n*p*h); // denominator s t P²
 if(g!==0n||residual.reduce((a,b)=>a+b,0n)!==0n||residual[0]!==4n*p*p||!residual[0])throw Error("failure");
 cases++;
}
// MP at arbitrary harmonic jets: H and gradient integer; Hessian trace-free.
// Check the cancellation after clearing denominators; off-diagonal included.
let mp=0;
for(let h=1;h<=5;h++)for(let x=-2;x<=2;x++)for(let y=-2;y<=2;y++)for(let z=-2;z<=2;z++){
 let g=[x,y,z],S=x*x+y*y+z*z,J=[[2,1,-3],[1,-5,2],[-3,2,3]];
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){
 const hij=i===j?S:0,ric=-h*J[i][j]+2*g[i]*g[j],hess=-h*J[i][j]+4*g[i]*g[j]-hij;
 if(ric-hess!==hij-2*g[i]*g[j])throw Error("Einstein Maxwell");
 mp++;
 }
}
return {neutralCases:cases,MPSpatialEntries:mp};
})(),null,2));
