const fs=require('fs'),path=require('path');
const source="analysis/2026-12-10_toe_projective_vacuum_defects/transported_recoupling_results.json";
function rec(d){
const a=JSON.parse(d),N=a.multiplicityDimension,R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},F=a.F,adj=R(2*N).map(()=>[]);for(let i of R(N))for(let {j} of F[i]){adj[i].push(N+j);adj[N+j].push(i)}
let seen=new Set(),components=[],hist={};for(let i of R(2*N))if(!seen.has(i)){let Q=[i];seen.add(i);for(let j of Q)for(let k of adj[j])if(!seen.has(k)){seen.add(k);Q.push(k)}let rows=Q.filter(j=>j<N),cols=Q.filter(j=>j>=N).map(j=>j-N);ck(rows.length===cols.length,"square");let sizes={};for(let j of rows)sizes[F[j].length]=(sizes[F[j].length]||0)+1;let key=rows.length+":"+JSON.stringify(sizes);hist[key]=(hist[key]||0)+1;components.push({rows,cols,sizes})}
let mag=(e)=>{let h=Array(8).fill(0);for(let i of R(8))for(let j of R(8))h[(i-j+8)%8]+=e.c[i]*e.c[j];return (h[0]-h[4])/e.den};
let entropy={},inverseParticipation={};for(let r of F){let ps=r.map(mag),s=ps.reduce((z,x)=>z-x*Math.log2(x),0),t=ps.reduce((z,x)=>z+x*x,0);entropy[s]=(entropy[s]||0)+1;inverseParticipation[t]=(inverseParticipation[t]||0)+1}
return {dimension:N,connectedSupportBlocks:hist,components,entropyBits:entropy,collisionProbability:inverseParticipation};
}
console.log(JSON.stringify(rec(fs.readFileSync(path.join(__dirname,'../..',source),'utf8')),null,2));
