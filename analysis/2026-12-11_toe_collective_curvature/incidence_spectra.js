const fs=require('fs'),path=require('path');
function spec(D){
const ck=(x,m)=>{if(!x)throw Error(m)},R=n=>Array.from({length:n},(_,i)=>i),factors={18:[[1,-10],[1,-4],[1,1],[1,0,-12,8],[1,4,-14,-76,-79]],6:[[1,-20],[1,4],[1,-3,-9,19],[1,-4,-44,256,-304]]};
const mul=(a,b)=>{let c=Array(a.length+b.length-1).fill(0n);for(let i of R(a.length))for(let j of R(b.length))c[i+j]+=a[i]*b[j];return c};
function sums(f,n){let s=[BigInt(f.length-1)];for(let k=1;k<=n;k++){let a=0n;for(let j=1;j<Math.min(k,f.length);j++)a+=f[j]*s[k-j];if(k<f.length)a+=BigInt(k)*f[k];s.push(-a)}return s}
let out={};for(let c of [18,6]){let f=factors[c].map(a=>a.map(BigInt)),p=f.reduce(mul,[1n]);if(c===6)p=mul(p,f[1]);ck(p.join()===D.spectra[c].polynomial.join(),"factor");
let moments=D.spectra[c].traceMoments.map(BigInt),ss=f.map(a=>sums(a,moments.length-1)),solutions=[];
function go(v,left,i){if(i===f.length-1){if(left%(f[i].length-1))return;let a=v.concat(left/(f[i].length-1));if(moments.every((m,k)=>ss.reduce((s,r,j)=>s+BigInt(a[j])*r[k],0n)===m))solutions.push(a);return}
for(let n=1;n<=Math.floor(left/(f[i].length-1));n++)go(v.concat(n),left-n*(f[i].length-1),i+1)}
// trivial top eigenvalue has multiplicity1; test from moment identities
go([1],170,1);ck(solutions.length===1,"multiplicity");out[c]={factors:factors[c],multiplicities:solutions[0],incidenceGramShift:c===18?5:10,incidenceRank:171};
}return out}
console.log(JSON.stringify(spec(JSON.parse(fs.readFileSync(path.join(__dirname,'../..',"analysis/2026-12-11_toe_collective_curvature/involution_geometry_results.json"),'utf8'))),null,2));
