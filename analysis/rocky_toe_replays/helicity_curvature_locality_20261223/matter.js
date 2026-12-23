'use strict';
function replay(){
const assert=(x,m)=>{if(!x)throw Error(m||'assert')};
const cadd=(a,b)=>[a[0]+b[0],a[1]+b[1]],cneg=a=>[-a[0],-a[1]],cmul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],cc=a=>[a[0],-a[1]],cs=(a,x)=>[a[0]*x,a[1]*x],abs2=a=>a[0]**2+a[1]**2;
let maxProjectionResidual=0,maxNormResidual=0,maxSyzygyResidual=0;
for(let k=1;k<=1000;k++){
 let z=[0,1,2].map(i=>[Math.sin(k*.37+i),Math.cos(k*.41+2*i)]),r2=z.reduce((s,v)=>s+abs2(v),0),r=Math.sqrt(r2);
 let P=[0,1,2].map(i=>[0,1,2].map(j=>cadd([i===j?1:0,0],cs(cmul(cc(z[i]),z[j]),-1/r2))));
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){let a=[0,0];for(let l=0;l<3;l++)a=cadd(a,cmul(P[i][l],P[l][j]));maxProjectionResidual=Math.max(maxProjectionResidual,Math.sqrt(abs2(cadd(a,cneg(P[i][j])))));let syz=[0,0];for(let l=0;l<3;l++){let slj=cadd(i===j?z[l]:[0,0],i===l?cneg(z[j]):[0,0]);syz=cadd(syz,cmul(cc(z[l]),slj))}maxSyzygyResidual=Math.max(maxSyzygyResidual,Math.sqrt(abs2(cadd(cs(syz,1/r2**2),cs(P[i][j],-1/r2)))))}
 let norm=P.flat().reduce((s,a)=>s+abs2(a),0)/r**5;maxNormResidual=Math.max(maxNormResidual,Math.abs(norm*r**5-2));
}
assert(maxProjectionResidual<1e-12&&maxNormResidual<1e-12&&maxSyzygyResidual<1e-12);
let grids=[],maxEigResidual=0;
for(let N of [4,8,16,32,64,128]){
 let h=1/N;for(let k=0;k<=N;k++){let a=k*Math.PI/(N+1),lambda=4*Math.sin(a/2)**2;let f=Array.from({length:N+1},(_,j)=>Math.cos(a*(j+.5)));for(let j=0;j<=N;j++){let q=(j>0?f[j]-f[j-1]:0)+(j<N?f[j]-f[j+1]:0);maxEigResidual=Math.max(maxEigResidual,Math.abs(q-lambda*f[j]));}}
 for(let k=0;k<N;k++){let a=(2*k+1)*Math.PI/(2*N+1),lambda=4*Math.sin(a/2)**2,f=Array.from({length:N+1},(_,j)=>Math.sin(a*j));for(let j=1;j<=N;j++){let q=f[j]-f[j-1]+(j<N?f[j]-f[j+1]:0);maxEigResidual=Math.max(maxEigResidual,Math.abs(q-lambda*f[j]));}}
 grids.push({N,maxZeroModes:1,minZeroModes:0,maxFirstGap:2*Math.sin(Math.PI/(2*(N+1)))/h,minFirstGap:2*Math.sin(Math.PI/(4*N+2))/h});
}
assert(maxEigResidual<1e-12);
let dyadic=[];for(let n of [1,5,10,20,40]){let r=2**(-n);dyadic.push({n,r,localNormSquaredOverAngular:2*r,cutoffGraphCostLower:1/r});}
return {maxProjectionResidual,maxNormResidual,maxSyzygyResidual,maxEigResidual,grids,dyadic,puncturedOrdinary:3,reflexiveOrdinary:2};
}
console.log(JSON.stringify(replay(),null,2));