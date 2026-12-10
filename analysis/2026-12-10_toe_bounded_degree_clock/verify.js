"use strict";
function verify(){
const m=12,g=1,h=1,ck=(x,s)=>{if(!x)throw Error(s)};
function bisect(f,lo,hi){ck(f(lo)<0&&f(hi)>0,"bracket");for(let j=0;j<100;j++){let mid=(lo+hi)/2;if(f(mid)>0)hi=mid;else lo=mid}return (lo+hi)/2}
const modes=Array.from({length:m},(_,j)=>-2*h*Math.cos(2*Math.PI*j/m)).sort((a,b)=>a-b),out=[];
for(const D of [0,.25,1,2,4,8,16]){
 function f(E,s){let t=D-E;return s?2*g*g*t/(t*t-2*g*g):2*g*g/t}
 function shift(E){let delta=f(E,true)-f(E,false),lo=modes[0],hi=modes[1];return bisect(x=>1+delta/m*modes.reduce((s,v)=>s+1/(v-x),0),lo+1e-13,hi-1e-13)}
 const pole=D-Math.sqrt(2)*g;
 function eigen(k){return bisect(E=>E-modes[k]+f(E,true),-100,pole-1e-10)}
 let E0=eigen(0),Eband=eigen(1),Edef=bisect(E=>E-shift(E)+f(E,true),E0,pole-1e-10);
 let t=D-E0,p=1/(1+2*(g*t/(t*t-2*g*g))**2+(2*g*g/(t*t-2*g*g))**2);
 ck(E0<Edef&&Edef<Eband,"gap ordering");
 // Independent real symmetric Jacobi on full 48x48 scalar graph for all+, one-, two- sectors.
 function spectrum(neg){let N=4*m,A=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>i===j&&i>=m?D:0));
 function edge(a,b,w){A[a][b]=A[b][a]=w}
 for(let i=0;i<m;i++){edge(i,(i+1)%m,-h);let a=m+3*i,b=a+1,c=a+2;edge(i,a,-g);edge(a,b,-g);edge(b,c,-g);edge(c,i,neg.includes(i)?g:-g)}
 for(let it=0;it<100000;it++){let v=0,r=0,s=1;for(let i=0;i<N;i++)for(let j=i+1;j<N;j++)if(Math.abs(A[i][j])>v){v=Math.abs(A[i][j]);r=i;s=j}if(v<1e-12)break;let theta=.5*Math.atan2(2*A[r][s],A[s][s]-A[r][r]),c=Math.cos(theta),sn=Math.sin(theta),ar=A[r][r],as=A[s][s],b=A[r][s];for(let k=0;k<N;k++)if(k!==r&&k!==s){let x=A[k][r],y=A[k][s];A[k][r]=A[r][k]=c*x-sn*y;A[k][s]=A[s][k]=sn*x+c*y}A[r][r]=c*c*ar-2*c*sn*b+sn*sn*as;A[s][s]=sn*sn*ar+2*c*sn*b+c*c*as;A[r][s]=A[s][r]=0}
 return A.map((r,i)=>r[i]).sort((a,b)=>a-b)}
 let a=spectrum([]),b=spectrum([0]),c=spectrum([0,6]);let error=Math.max(Math.abs(a[0]-E0),Math.abs(a[1]-Eband),Math.abs(b[0]-Edef));ck(error<1e-9&&c[0]>Edef,"replay");
 out.push({Delta:D,ground:E0,defect:Edef,clockBand:Eband,gap:Edef-E0,backboneProbability:p,twoDefect:c[0],maxResidual:error})
}
return {clockDimension:48,maxClockDegree:4,syndromeSectors:4096,results:out}
}
console.log(JSON.stringify(verify(),null,2));
