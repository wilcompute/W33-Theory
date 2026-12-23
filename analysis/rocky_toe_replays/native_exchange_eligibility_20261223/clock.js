
"use strict";
const assert=require('node:assert/strict');
const pi=Math.PI,mod=(x,n)=>(x%n+n)%n;
const z=(t)=>[Math.cos(t),Math.sin(t)],mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],add=([a,b],[c,d])=>[a+c,b+d],conj=([a,b])=>[a,-b],scale=([a,b],s)=>[a*s,b*s],abs=([a,b])=>Math.hypot(a,b),sub=(a,b)=>add(a,scale(b,-1)),sum=arr=>arr.reduce(add,[0,0]);
const n=21,F=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>scale(z(2*pi*i*j/3),1/Math.sqrt(3))));
const mm=(A,B)=>A.map((r,i)=>B[0].map((_,j)=>sum(r.map((a,l)=>mul(a,B[l][j]))))),mv=(A,v)=>A.map(r=>sum(r.map((a,j)=>mul(a,v[j])))),dag=A=>A[0].map((_,i)=>A.map(r=>conj(r[i]))),diag=d=>d.map((a,i)=>d.map((b,j)=>i===j?a:[0,0])),I=diag([[1,0],[1,0],[1,0]]);
const actions=[[1,3,-3],[2,3,-3],[-3,1,-1]];
for(let c=0;c<3;c++)assert.equal(mod(actions.reduce((a,r)=>a+r[c],0),n),7*c);
const steps=(p,a,b)=>{
 let C=actions.map(row=>diag(row.map(x=>z(2*pi*p*x/n))));
 let D=diag([z(0),z(-2*pi*a/7),z(-2*pi*b/7)]);
 return [mm(C[0],F),C[1],C[2],mm(dag(C[2]),mm(F,mm(D,dag(F)))),dag(C[1]),mm(dag(F),dag(C[0]))];
};
let gateChecks=0,unitaryChecks=0,gateResidual=0,unitaryResidual=0,baseReturnError=0,routeSpectra=[];
for(let a=0;a<7;a++)for(let b=0;b<7;b++){
 let eigen=[];
 for(let p=0;p<n;p++){
  let v=[[1,0],[0,0],[0,0]], U=steps(p,a,b);
  for(let B of U){let S=mm(dag(B),B);for(let i=0;i<3;i++)for(let j=0;j<3;j++){unitaryResidual=Math.max(unitaryResidual,abs(sub(S[i][j],I[i][j])));unitaryChecks++;}v=mv(B,v);}
  let target=z(-2*pi*[0,a,b][p%3]/7);eigen.push(v[0]);gateResidual=Math.max(gateResidual,abs(sub(v[0],target)),abs(v[1]),abs(v[2]));gateChecks++;
 }
 for(let x=0;x<n;x++)if(x%7)baseReturnError=Math.max(baseReturnError,abs(scale(sum(eigen.map((e,p)=>mul(e,z(2*pi*x*p/n)))),1/n)));
}
assert(gateResidual<1e-12&&unitaryResidual<1e-12&&baseReturnError<1e-12);
const choose=(n,k)=>{let r=1;for(let i=1;i<=k;i++)r=r*(n-i+1)/i;return r;};
function amplitude(n,j,t){return mul(z(-j*pi/2),[Math.sqrt(choose(n,j))*Math.pow(Math.sin(t),j)*Math.pow(Math.cos(t),n-j),0]);}
let odeChecks=0,odeResidual=0,energyResidual=0,timeRows=[];
for(let L of [1,2,3,6,9,16,32])for(let t of [.1,.3,.7,pi/4,1.2,pi/2]){
 let psi=Array.from({length:L+1},(_,j)=>amplitude(L,j,t)),norm=psi.reduce((a,x)=>a+abs(x)**2,0);
 assert(Math.abs(norm-1)<1e-12);
 // analytic derivative, Schrödinger i dψ/dt=Hx
 for(let j=0;j<=L;j++){
  let d=0;if(j>0)d+=j*Math.pow(Math.sin(t),j-1)*Math.pow(Math.cos(t),L-j+1);
  if(j<L)d-=(L-j)*Math.pow(Math.sin(t),j+1)*Math.pow(Math.cos(t),L-j-1);
  let lhs=mul([0,1],scale(z(-j*pi/2),Math.sqrt(choose(L,j))*d));
  let rhs=[0,0];if(j>0)rhs=add(rhs,scale(psi[j-1],Math.sqrt(j*(L-j+1))));if(j<L)rhs=add(rhs,scale(psi[j+1],Math.sqrt((j+1)*(L-j))));
  odeResidual=Math.max(odeResidual,abs(sub(lhs,rhs)));odeChecks++;
 }
 let Hpsi=psi.map((_,j)=>add(j>0?scale(psi[j-1],Math.sqrt(j*(L-j+1))):[0,0],j<L?scale(psi[j+1],Math.sqrt((j+1)*(L-j))):[0,0]));
 let E=sum(psi.map((a,j)=>mul(conj(a),Hpsi[j]))), E2=Hpsi.reduce((a,x)=>a+abs(x)**2,0);
 energyResidual=Math.max(energyResidual,abs(E),Math.abs(E2-L));assert(energyResidual<1e-11);
 if(L===6)timeRows.push({L,t,meanCount:psi.reduce((a,x,j)=>a+j*abs(x)**2,0),complete:abs(psi[L])**2});
}
assert(odeResidual<1e-11);
// Uniform dual-rail flips commute on the combined clock, program, carrier.
// Gauge-equivalence holds for every computational hypercube edge by Hamming weights.
let hypercubeEdges=0,commutationSquares=0;
const weight=x=>x.toString(2).split('1').length-1;
for(let L=1;L<=9;L++)for(let x=0;x<1<<L;x++)for(let i=0;i<L;i++){
 let y=x^(1<<i);assert.equal(weight(y)-weight(x),x&(1<<i)?-1:1);hypercubeEdges++;
 for(let j=i+1;j<L;j++){let yj=x^(1<<j),end=y^(1<<j);assert.equal(end,yj^(1<<i));assert.equal(weight(y)-weight(x)+weight(end)-weight(y),weight(yj)-weight(x)+weight(end)-weight(yj));commutationSquares++;}
}
// Uniform-step quantum coin-walk: each update an actual cover-edge move.
const S=Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>[(i===j?-2/3:1/3),0]));
const ds=[1,2,3,-1,-2,-3];let walkChecks=0,walkNormErr=0;
let state=Array.from({length:n},()=>Array.from({length:6},()=>[0,0]));state[0]=Array.from({length:6},()=>[1/Math.sqrt(6),0]);
for(let k=0;k<30;k++){
 let next=Array.from({length:n},()=>Array.from({length:6},()=>[0,0]));
 for(let x=0;x<n;x++){let r=mv(S,state[x]);for(let c=0;c<6;c++)next[mod(x+ds[c],n)][c]=r[c];}
 state=next;walkNormErr=Math.max(walkNormErr,Math.abs(state.flat().reduce((s,x)=>s+abs(x)**2,0)-1));walkChecks++;
}
assert(walkNormErr<1e-12);
// Fisher equality in binomial history readout.
let fisherErr=0,fisherChecks=0;
for(let L of [1,2,6,10,30])for(let t of [.13,.3,.51,.77,1.3]){let p=Math.sin(t)**2,dp=Math.sin(2*t),fi=0;for(let j=0;j<=L;j++){let w=choose(L,j)*p**j*(1-p)**(L-j);fi+=w*(dp*(j/p-(L-j)/(1-p)))**2;}fisherErr=Math.max(fisherErr,Math.abs(fi-4*L));fisherChecks++;}
assert(fisherErr<1e-10);
const padding=[12,24,48,64].map(L=>({L,failureBound:Array.from({length:6},(_,j)=>choose(L,j)*2**-L).reduce((a,b)=>a+b,0)}));assert(padding[2].failureBound<7e-9);
let catalystResidual=0,catalystChecks=0;const resource=Array.from({length:7},(_,j)=>scale(z(2*pi*j/7),1/Math.sqrt(7)));for(let r=0;r<7;r++)for(let j=0;j<7;j++){catalystResidual=Math.max(catalystResidual,abs(sub(resource[mod(j-r,7)],mul(z(-2*pi*r/7),resource[j]))));catalystChecks++;}assert(catalystResidual<1e-12);
console.log(JSON.stringify({padding,catalystResidual,catalystChecks,gateChecks,unitaryChecks,gateResidual,unitaryResidual,baseReturnError,odeChecks,odeResidual,energyResidual,timeRows,hypercubeEdges,commutationSquares,walkChecks,walkNormErr,fisherChecks,fisherErr},null,2));