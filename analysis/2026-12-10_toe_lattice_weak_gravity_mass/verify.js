"use strict";
const T={"parent_X":[2896,1440,2692,1992,1601,3970],"parent_Z":[89,174,314,543,1067,2070]};
function verify(T){
const ck=(a,m)=>{if(!a)throw Error(m)},sum=a=>a.reduce((s,x)=>s+x,0),pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
const basis=[...T.parent_X.map(x=>[x,0]),...T.parent_Z.map(z=>[0,z])],all=[];
for(let m=1;m<4096;m++){let x=0,z=0;for(let i=0;i<12;i++)if(m>>i&1){x^=basis[i][0];z^=basis[i][1]}all.push({m,x,z,w:pop(x|z),css:!x||!z})}
function minBasis(css){let p=Array(12).fill(0),out=[];for(let a of all.filter(a=>!css||a.css).sort((a,b)=>a.w-b.w||a.m-b.m)){let x=a.m;while(x){let k=31-Math.clz32(x);if(p[k])x^=p[k];else{p[k]=x;out.push(a);break}}}ck(out.length===12,"basis");return {rows:out,totalWeight:sum(out.map(a=>a.w)),ancillas:sum(out.map(a=>Math.max(0,2*a.w-5))),carriers:3*(12+sum(out.map(a=>Math.max(0,2*a.w-5))))}}
let original= basis.map(([x,z])=>pop(x|z)),css=minBasis(true),general=minBasis(false),hist={};for(let a of all)hist[a.w]=(hist[a.w]||0)+1;
const graph=[];
for(let k=0;k<=3;k++){let L=32,d=6-2*k,ax=Array.from({length:L},(_,i)=>2*Math.cos(2*Math.PI*i/L)),v=0,n=0;function run(i,s){if(i<k){for(let x of ax)run(i+1,s+x);return}for(let b=0;b<(1<<d);b++){v+=Math.sqrt(Math.max(0,6-s-d+2*pop(b)));n++}}run(0,0);graph.push({extendedAxes:k,trace:v/n,squaresPerVertex:15-k,vertices:n})}
let intervals=graph.slice(0,3).map(g=>({competitor:g.extendedAxes,maxSquareRewardPerSquare:34*(graph[3].trace-g.trace)/((g.squaresPerVertex-12)/4)}));
let local=[];
for(let r of [1,2,3,4,5]){
 let B=2*r+3,N=B**3+1,gens=[1,B,B*B];let coord=new Map(),ball=[];
 for(let x=-r;x<=r;x++)for(let y=-r;y<=r;y++)for(let z=-r;z<=r;z++)if(Math.abs(x)+Math.abs(y)+Math.abs(z)<=r){let v=((x+B*y+B*B*z)%N+N)%N;ck(!coord.has(v),"ball inject");coord.set(v,[x,y,z]);ball.push(v)}
 let edges=0;for(let v of ball)for(let g of gens)for(let sg of [-1,1]){let w=(v+sg*g+N)%N;if(coord.has(w)){ck(sum(coord.get(v).map((a,i)=>Math.abs(a-coord.get(w)[i])))===1,"extra edge");edges++}}
 local.push({r,B,N,ballSize:ball.length,edges:edges/2,diameterUpper:3*B,groupRank:1})
}
const I=(i,j)=>+(i===j),dot=(x,y)=>sum(x.map((a,i)=>a*y[i])),tr=h=>sum(h.map((a,i)=>a[i])),mv=(h,k)=>h.map(r=>dot(r,k)),M=(f)=>Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>f(i,j))),matBasis=[];
for(let i=0;i<3;i++)for(let j=i;j<3;j++)matBasis.push(M((a,b)=>+((a===i&&b===j)||(a===j&&b===i))));
let gravChecks=0;
for(let x=-3;x<=3;x++)for(let y=-3;y<=3;y++)for(let z=-3;z<=3;z++){
 let k=[x,y,z],q=dot(k,k);if(!q)continue;
 function L(h){let v=mv(h,k),t=tr(h),s=dot(k,v);return M((i,j)=>q*h[i][j]-k[i]*v[j]-v[i]*k[j]+k[i]*k[j]*t+I(i,j)*(s-q*t))}
 function C(h){return q*tr(h)-dot(k,mv(h,k))}
 for(let h of matBasis){let t=M((i,j)=>2*h[i][j]-I(i,j)*tr(h));ck(C(t)===-2*dot(k,mv(h,k)),"constraint evolution");ck(mv(L(h),k).every(a=>a===0),"potential divergence");gravChecks+=4}
 for(let a=0;a<3;a++){let h=M((i,j)=>k[i]*I(j,a)+k[j]*I(i,a));ck(L(h).flat().every(x=>x===0)&&C(h)===0,"gauge");gravChecks+=10}
 const B=M((i,j)=>q*I(i,j)-k[i]*k[j]),t=M((i,j)=>2*B[i][j]-I(i,j)*tr(B));ck(t.every((r,i)=>r.every((a,j)=>a===-2*k[i]*k[j])),"scalar gauge");gravChecks+=9;
}
let uv=[];for(let N=6;N<=12;N++){let C=(N*N-1)/(2*N),bE=50-4*N,bF=7*N/2-18,bEE=1632-172*(2*N-3),bFF=34/3*N*N-(10/3*N+2*C)*27-(2/3*N+4*C)*N/2,bEF=6*N*C,bFE=234;let det=bEE*bFF-bEF*bFE,aE=(-bE*bFF-bEF*bF)/det,aF=(-bF*bEE-bFE*bE)/det;uv.push({N,bE,bF,bEE,bFF,bEF,bFE,gaugeOnlyFixedPoint:[aE,aF],physical:aE>0&&aF>0,withThreeVectorlikePairsAnd27Higgs:bE-13})}
let mass=[];for(let t of [.1,.25,.5,1,2,4]){let s=t/Math.sqrt(1+t*t);mass.push({mixingOverM:t,lightCubicYukawaFactor:s*s,lightSterileYukawaFactor:s,heavyMassOverM:Math.sqrt(1+t*t)})}
return {golay:{original,totalWeight:sum(original),css,general,hist},graph:{productComparators:graph,squareRewardUpper:intervals,localCirculants:local},gravity:{integerMomenta:342,checks:gravChecks},uv:{twoLoopGaugeOnly:uv,mixing:mass,extendedSU6bE:13,extendedSU6bF:3}};
}
console.log(JSON.stringify(verify(T),null,2));
