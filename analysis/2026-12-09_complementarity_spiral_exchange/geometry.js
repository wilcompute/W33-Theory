"use strict";
function geometry(){
 const ck=(v,m)=>{if(!v)throw Error(m)},phi=(1+Math.sqrt(5))/2,pi=Math.PI;
 const k=pi/(2*Math.log(phi));let spiral=[];
 for(let e of [-.5,-.1,0,.1,.5]){let err=0,curv=0;
 for(let j=-30;j<=30;j++){let u=j/10,t=k*u,n=t-k*u,fu=-e*k*Math.sin(n),ft=e*Math.sin(n);let speed2=1+k*k,d=fu+k*ft;let a=[2*d-speed2*fu,2*d*k-speed2*ft];err=Math.max(err,Math.hypot(...a));curv=-Math.exp(-2*e*(1-Math.cos(n)))*e*(1+k*k)*Math.cos(n);}
 ck(err<1e-12&&Math.abs(curv+e*(1+k*k))<1e-12,"geodesic");spiral.push({epsilon:e,curvatureOnCurve:curv,geodesicResidual:err});
 }
 let frames=[];for(let v of [-2,0,1,2])for(let w of [-2*k,0,k,2*k])frames.push({radialFrameRate:v,angularFrameRate:w,relativeLogRadial:1-v,relativeAngular:k-w});
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],normalize=v=>v.map(x=>x/Math.hypot(...v));
 const area=(a,b,c)=>2*Math.atan2(dot(a,cross(b,c)),1+dot(a,b)+dot(b,c)+dot(c,a));
 let chern=[];for(let m of [-3,-1,1,3])for(let s of [-1,1]){
 let N=61,V=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>{let x=2*pi*i/N,y=2*pi*j/N;return normalize([Math.sin(x),s*Math.sin(y),m+Math.cos(x)+Math.cos(y)]);}));
 let C=0;for(let i=0;i<N;i++)for(let j=0;j<N;j++){let a=V[i][j],b=V[(i+1)%N][j],c=V[(i+1)%N][(j+1)%N],d=V[i][(j+1)%N];C+=area(a,b,c)+area(a,c,d);}
 C/=4*pi;ck(Math.abs(C-Math.round(C))<1e-10,"Chern");chern.push({m,orientation:s,mapDegree:C});
 }
 let order=[];for(let n=3;n<=16;n++){let hist={};for(let x=0;x<2**n;x++){let walls=0;for(let i=0;i<n;i++)walls+=((x>>i)^(x>>((i+1)%n)))&1;hist[walls]=(hist[walls]||0)+1;}ck(hist[0]===2&&hist[2]===n*(n-1),"Ising");order.push({n,groundDegeneracy:hist[0],firstExcitedDegeneracy:hist[2],gapInJ:4});}
 const M=(a,b)=>a.map(r=>b[0].map((_,j)=>r.reduce((s,v,i)=>s+v*b[i][j],0n))),A=[[1n,1n],[1n,0n]],I=[[1n,0n],[0n,1n]],det=a=>a[0][0]*a[1][1]-a[0][1]*a[1][0],inv=a=>{let d=det(a);ck(d===1n||d===-1n,"unit");return [[a[1][1]/d,-a[0][1]/d],[-a[1][0]/d,a[0][0]/d]];};
 let B=I,blocking=[];for(let n=1;n<=50;n++){B=M(B,A);let C=M(B,A),R=M(C,inv(B));ck(R.every((r,i)=>r.every((v,j)=>v===A[i][j])),"signed recovery");blocking.push({n,det:String(det(B)),maxEntry:String(B[0][0]),markovInverseAmplification:phi**(2*n)});}
 const p=[phi**2/(phi**2+1),1/(phi**2+1)],r=-(phi**-2),P=x=>p.map((_,i)=>p.map((v,j)=>v+x*((i===j?1:0)-v))),mm=(a,b)=>a.map(row=>b[0].map((_,j)=>row.reduce((s,x,i)=>s+x*b[i][j],0))),R=P(r),S=P(-r),R2=mm(R,R),S2=mm(S,S);ck(R2.every((row,i)=>row.every((x,j)=>Math.abs(x-S2[i][j])<1e-12)),"same squares");
 return {k,spiral,frames,chern,order,blocking,stochasticRoots:{R,S,R2,S2}};
}
console.log(JSON.stringify(geometry(),null,2));
