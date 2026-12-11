const fs=require('fs'),path=require('path');
const source="analysis/2026-12-11_toe_exchange_phase_dynamics/hodge_spectrum_results.json";
function verify(d){
const D=JSON.parse(d),R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},abs=x=>x<0n?-x:x;
const upper=[[1,0],[1,-18],[1,-24],[1,-38,328],[1,-38,355],[1,-54,963,-5661],[1,-86,2751,-38766,202901],[1,-69,1733,-18678,72524],[1,-61,1365,-13258,47084],[1,-186,15288,-728687,22192467,-447774135,5984385535,-51075320184,252555219297,-551165373207]],vertex=[[1,0],[1,-9],[1,-15],[1,-24],[1,-48,844,-6432,17936]];
function mul(a,b){let c=Array(a.length+b.length-1).fill(0n);for(let i of R(a.length))for(let j of R(b.length))c[i+j]+=a[i]*b[j];return c}
function gcd(a,b){a=abs(a);b=abs(b);while(b){let t=a%b;a=b;b=t}return a}
function sums(f,n){let s=[BigInt(f.length-1)];for(let j=1;j<=n;j++){let a=0n;for(let i=1;i<Math.min(j,f.length);i++)a+=f[i]*s[j-i];if(j<f.length)a+=BigInt(j)*f[j];s.push(-a)}return s}
function solve(x,f0){let f=f0.map(r=>r.map(BigInt)),p=f.reduce(mul,[1n]);ck(p.join()===x.minimalPolynomialAscending.slice().reverse().join(),"factor product");
let traces=x.traceMoments.map(BigInt),ss=f.map(p=>sums(p,traces.length-1)),A=R(traces.length).map(i=>ss.map(s=>s[i]).concat(traces[i])),n=f.length,rank=0;
for(let i of R(n)){let j=A.findIndex((r,j)=>j>=rank&&r[i]);ck(j>=0,"rank");[A[rank],A[j]]=[A[j],A[rank]];for(let k of R(A.length))if(k!==rank&&A[k][i]){let a=A[k][i],b=A[rank][i];A[k]=A[k].map((x,l)=>b*x-a*A[rank][l]);let g=A[k].reduce(gcd,0n);if(g>1n)A[k]=A[k].map(x=>x/g)}rank++}
let m=R(n).map(i=>{ck(A[i][n]%A[i][i]===0n,"integer mult");return A[i][n]/A[i][i]});ck(m.every(x=>x>0n),"positive");
for(let i of R(traces.length))ck(ss.reduce((s,r,j)=>s+r[i]*m[j],0n)===traces[i],"moment");
let det=1n,log=0;for(let i of R(n))if(f[i].at(-1)){det*=abs(f[i].at(-1))**m[i];log+=Number(m[i])*Math.log(Number(abs(f[i].at(-1))))}
return {factors:f.map((r,i)=>({polynomial:r.map(String),multiplicity:Number(m[i])})),nonzeroRank:Number(traces[0]-m[0]),distinctEigenvalues:p.length-1,pseudoDeterminant:det.toString(),logPseudoDeterminant:log}}
let up=solve(D.upperEdge,upper),v=solve(D.vertex,vertex);ck(up.nonzeroRank===571&&v.nonzeroRank===113,"ranks");
return {upperEdge:up,vertex:v,parityDirac:{native:{positive:284,negative:284,zero:401,index:-399},full:{positive:684,negative:684,zero:2166,index:2166},minimal:{positive:684,negative:684,zero:1,index:1}},gaugeGaussian:{nativeLogDet:171*Math.log(4),fullLogDet:up.logPseudoDeterminant,normalizedCoexactLogDetPerMode:[Math.log(4),up.logPseudoDeterminant/571]},gaussianPartition:"(2 pi / beta)^(rank/2) / sqrt(pseudodet B2B2^T), on orthonormal coexact edge coordinates only"};
}
console.log(JSON.stringify(verify(fs.readFileSync(path.join(__dirname,'../..',source),'utf8')),null,2));
