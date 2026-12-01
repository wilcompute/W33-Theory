const D=require('../data/toe_20261201_susy_two_loop_interacting_point.json');
function run(D){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,v)=>s+v,0),dot=(a,b)=>sum(a.map((v,i)=>v*b[i])),ok=(v,m)=>{if(!v)throw Error(m)};
let names=["M_A","M_B","H_A","Hbar_A","H_B","Hbar_B","A","S_A","S_B","T"],dim=[54,27,27,27,27,27,78,1,1,1],C=[0,0,2,0,2,3,0,0,-3,2],B=[[1,0,0,0],[0,1,0,0],[-2,0,0,0],[0,0,1,0],[0,-2,0,0],[0,1,-1,-4],[0,0,0,1],[2,0,-1,0],[0,1,1,4],[0,0,0,-2]];
function R(z){return C.map((v,i)=>v+dot(B[i],z))}
function ac(r){let tr=78+sum(r.map((v,i)=>dim[i]*(v-1))),tr3=78+sum(r.map((v,i)=>dim[i]*(v-1)**3));return {a:3/32*(3*tr3-tr),c:(9*tr3-5*tr)/32,tr,tr3}}
function gradient(z){let r=R(z);return I(4).map(j=>sum(r.map((v,i)=>dim[i]*(9*(v-1)**2-1)*B[i][j])))}
function hessian(z){let r=R(z);return I(4).map(j=>I(4).map(k=>sum(r.map((v,i)=>18*dim[i]*(v-1)*B[i][j]*B[i][k]))))}
function solve(A,b){let M=A.map((r,i)=>[...r,b[i]]);for(let i=0;i<M.length;i++){let p=M[i][i];M[i]=M[i].map(x=>x/p);for(let j=0;j<M.length;j++)if(j!==i){let v=M[j][i];M[j]=M[j].map((x,k)=>x-v*M[i][k])}}return M.map(r=>r.at(-1))}
let z=[.666,.675,.62,.606];for(let k=0;k<20;k++){let g=gradient(z);if(Math.max(...g.map(Math.abs))<1e-10)break;let d=solve(hessian(z),g);z=z.map((v,i)=>v-d[i])}
let r=R(z),g=gradient(z),H=hessian(z);ok(Math.max(...g.map(Math.abs))<1e-8,"stationary");let L=H.map(r=>r.map(v=>-v)),piv=[];for(let i=0;i<4;i++){let p=L[i][i];piv.push(p);ok(p>0,"negative Hessian");for(let j=i+1;j<4;j++)for(let k=i+1;k<4;k++)L[j][k]-=L[j][i]*L[i][k]/p}
let rp=[0,2,3,4,5,6,7,8,9,10].map(i=>2/3*(1+D.gamma[i])),uv=ac(dim.map(()=>2/3)),ir=ac(r),minComposite=2*Math.min(...r.slice(0,7));let gauge=12+sum(r.slice(0,7).map((v,i)=>(i===0?6:i===6?12:3)*(v-1)));
ok(Math.abs(gauge)<1e-10,"anomaly");
return {names,R:r,perturbativeR:rp,maximumDifference:Math.max(...r.map((v,i)=>Math.abs(v-rp[i]))),stationaryResidual:g,HessianNegativePivots:piv,gaugeAnomaly:gauge,centralUV:uv,centralIR:ir,deltaA:uv.a-ir.a,minChargedCompositeR:minComposite,minSingletR:Math.min(...r.slice(7)),scope:"Conditional a-maximization of candidate N=1 superconformal fixed point with all five types of superpotential couplings nonzero, imposed flavor symmetry and no accidental symmetries. Independent exact anomaly constraints and local strict maximum; elementary charged fields need not obey gauge-invariant unitarity bound, all gauge-invariant composites degree>=2 meet sufficient R bound; not proof of fixed point existence."}}
console.log(JSON.stringify(run(D),null,2));
