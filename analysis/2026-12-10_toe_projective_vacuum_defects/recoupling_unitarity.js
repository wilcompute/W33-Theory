const fs=require('fs'),path=require('path');
const source="analysis/2026-12-10_toe_projective_vacuum_defects/transported_recoupling_results.json";
function verify(d){
const a=JSON.parse(d),N=a.multiplicityDimension,ck=(x,m)=>{if(!x)throw Error(m)},R=n=>Array.from({length:n},(_,i)=>i),m=x=>(x%8+8)%8;
let F=a.F.map(r=>r.map(({j,c,den})=>{let s=8/Math.sqrt(den);ck(Number.isInteger(s),"den");return {j,c:c.map(x=>x*s)}})),cols=R(N).map(()=>[]);for(let [i,row] of F.entries())for(let {j,c} of row)cols[j].push({i,c});
let H=new Map();for(let col of cols)for(let {i,c} of col)for(let {i:k,c:b} of col)if(i>=k){let key=i*N+k;if(!H.has(key))H.set(key,Array(8).fill(0));let h=H.get(key);for(let x of R(8))if(c[x])for(let y of R(8))if(b[y])h[m(x-y)]+=c[x]*b[y]}
let overlapChecks=0;for(let i of R(N))for(let j of R(i+1)){let h=H.get(i*N+j)||Array(8).fill(0);ck(R(4).every(k=>h[k]-h[k+4]===(i===j&&k===0?64:0)),"exact unitarity");overlapChecks++}
let magnitude={},support={};for(let row of F){let r={};for(let {c} of row){let h=Array(8).fill(0);for(let x of R(8))for(let y of R(8))h[m(x-y)]+=c[x]*c[y];ck(h[2]===h[6]&&h[1]-h[3]-h[5]+h[7]===0&&h[1]+h[3]-h[5]-h[7]===0,"norm rational");let v=(h[0]-h[4])/64;ck(v>0,"zero");magnitude[v]=(magnitude[v]||0)+1;r[v]=(r[v]||0)+1}let key=JSON.stringify(r);support[key]=(support[key]||0)+1}
return {dimension:N,exactOrthonormalityChecks:overlapChecks,nonzeroEntries:a.nonzeroEntries,squaredMagnitudeCensus:magnitude,rowMagnitudePatterns:support,nonPowerOfTwoSupportRows:F.filter(r=>r.length===10).length};
}
console.log(JSON.stringify(verify(fs.readFileSync(path.join(__dirname,'../..',source),'utf8')),null,2));
