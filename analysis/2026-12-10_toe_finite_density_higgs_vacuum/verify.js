"use strict";
function verify(){
const ck=(x,m)=>{if(!x)throw Error(m)},sum=a=>a.reduce((s,x)=>s+x,0);
const v=[[1/Math.sqrt(2),1/Math.sqrt(6)],[-1/Math.sqrt(2),1/Math.sqrt(6)],[0,-2/Math.sqrt(6)]];
const N=v.map(r=>r.map(a=>r.map(b=>a*b))),I=[[1,0],[0,1]],X=[[0,1],[1,0]],Z=[[1,0],[0,-1]];
const lin=(a,b,k)=>a.map((r,i)=>r.map((x,j)=>x+k*b[i][j]));
const weights={X:[Math.sqrt(3)/2,-Math.sqrt(3)/2,0],Z:[.5,.5,-1]};
let max=0;for(const [name,w] of Object.entries(weights)){let P=[[0,0],[0,0]];for(let i=0;i<3;i++)P=lin(P,N[i],w[i]);let target=name==="X"?X:Z;for(let i=0;i<2;i++)for(let j=0;j<2;j++){max=Math.max(max,Math.abs(2*P[i][j]-target[i][j]));ck(Math.abs(2*P[i][j]-target[i][j])<1e-12,"logical")}}
let pairChecks=0;
for(let [a,w] of Object.entries(weights))for(let [b,z] of Object.entries(weights)){
 let A=a==="X"?X:Z,B=b==="X"?X:Z;
 for(let i=0;i<2;i++)for(let j=0;j<2;j++)for(let k=0;k<2;k++)for(let l=0;l<2;l++){
 let val=0;for(let u=0;u<3;u++)for(let t=0;t<3;t++){
 // independently project physical swap on six-carrier basis with exactly one deficit per block
 for(let r=0;r<3;r++)for(let s=0;s<3;s++){let bits=1<<r|1<<(3+s),rr=bits;if(((bits>>u)^(bits>>(3+t)))&1)rr^=(1<<u)|(1<<(3+t));if((rr&7)===0||(rr>>3)===0)continue;let r2=Math.log2(rr&7),s2=Math.log2(rr>>3);val+=2*w[u]*z[t]*v[r][j]*v[s][l]*v[r2][i]*v[s2][k]}}
 ck(Math.abs(val-A[i][j]*B[k][l])<1e-12,"exchange product");pairChecks++;
 }}
const levels=[];for(let s=0;s<=3;s++)for(let m=-s;m<=s;m++)levels.push({s,m,E:s*(s+1)-5*m});ck(levels.filter(x=>x.E===-4).length===1&&Math.min(...levels.filter(x=>x.E!==-4).map(x=>x.E))===-3,"gap");
function eig(p,count){let d=Math.sqrt(2*Math.PI/p),J=(p-1)/2,c=1/(2*d*d);let out=[];for(let parity of [0,1]){let a=Array.from({length:J+1-parity},(_,i)=>(2-Math.cos(d*d*(i+parity)))/(d*d));a[a.length-1]+=(parity?1:-1)*c;let b=Array(a.length-1).fill(c);if(!parity)b[0]*=Math.sqrt(2);function below(x){let r=a[0]-x,n=+(r<0);for(let i=1;i<a.length;i++){if(Math.abs(r)<1e-14)r=-1e-14;r=a[i]-x-b[i-1]**2/r;n+=+(r<0)}return n}
 for(let k=0;k<count;k++){let l=-1,h=8/(d*d);for(let j=0;j<80;j++){let m=(l+h)/2;if(below(m)>k)h=m;else l=m}out.push((l+h)/2)}}return out.sort((a,b)=>a-b).slice(0,count)}
let osc=[];for(let p of [31,61,127,251,509,1021]){let e=eig(p,7);osc.push({p,e,errors:e.map((x,i)=>x-i-.5),gap:e[1]-e[0]})}
const cov=[];let L=12,sigma=.7,t=.8;
function correlation(N){let a=L/N,s=0,comm=0,unc=0;let jmax=N===0?18:Math.floor((N-1)/2);for(let i=-jmax;i<=jmax;i++)for(let j=-jmax;j<=jmax;j++)for(let k=-jmax;k<=jmax;k++){if(!(i||j||k))continue;let p=[i,j,k].map(x=>2*Math.PI*x/L),r=N?p.map(x=>2*Math.sin(a*x/2)/a):p,w=Math.hypot(...r),f=(r[0]**2+r[1]**2)**2/(4*w)*Math.exp(-sigma*sigma*sum(p.map(x=>x*x)))/L**3;s+=f*Math.exp(-t*w);comm+=2*f*Math.sin(t*w);unc+=f}return {euclidean:s,commutatorImag:comm,equalTime:unc}}
let exact=correlation(0);for(let N of [9,17,33,65]){let r=correlation(N);cov.push({N,...r,error:Math.abs(r.euclidean-exact.euclidean)})}
function spec(L,s){let a=L.map((l,i)=>Array.from({length:l},(_,j)=>4*Math.sin(Math.PI*(j+((s>>i)&1)/2)/l)**2));let val=0;for(let x of a[0])for(let y of a[1])for(let z of a[2])val+=Math.sqrt(x+y+z);return val}
let spin=[];for(let W of [2,4,6,8,12,16])for(let [shape,L] of [["cube",[2*W,2*W,2*W]],["thin",[W,W,8*W]]]){let vol=L.reduce((a,b)=>a*b),P=spec(L,0),rows=[];for(let s=1;s<8;s++){let area=sum(L.map((l,i)=>s>>i&1?vol/l:0)),gain=48*(spec(L,s)-P);rows.push({s,area,gain,threshold:gain/(2*area)})}spin.push({W,shape,maxThreshold:Math.max(...rows.map(x=>x.threshold)),rows})}
let uv={E6b0:44-2/3*(7*3),SU5b0:2,massMatrixRank:2,remainingE6Families:3,SU3anomaly:27-21-6,scalarIndexBudget:6};
return {exchange:{weights,levels,localGap:1,maxResidual:max,pairChecks,physicalSpinsPerLogicalQubit:3},oscillator:osc,curvature:{L,sigma,t,reference:exact,rows:cov},spin,uv}
}
console.log(JSON.stringify(verify(),null,2));
