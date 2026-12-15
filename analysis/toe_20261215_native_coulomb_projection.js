// Exact native W33 longitudinal Coulomb projection using cubic Laplacian inverse and rank-three deletion.
const assert=(b,m)=>{if(!b)throw Error(m)},gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a;
function frac(a,b){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return (a/g).toString()+'/'+(b/g).toString()}
function main(prior){
 const edges=prior.edgeCases.map(e=>e.endpoints),marked=prior.picked,n=80;
 const adj=Array.from({length:n},()=>[]);for(const[a,b]of edges){adj[a].push(b);adj[b].push(a)}assert(adj.every(a=>a.length===4),'degree');
 const L=x=>x.map((v,i)=>4*v-adj[i].reduce((s,j)=>s+x[j],0));
 function inverseNumerator([a,b]){const x=Array(n).fill(0);x[a]=-1;x[b]=1;let y=L(x),z=L(y),w=L(z),v=x.map((u,i)=>376*u-138*y[i]+20*z[i]-w[i]);assert(L(v).every((u,i)=>u===320*x[i]),'exact inverse');return v}
 const T=edges.map(inverseNumerator),at=(e,v)=>v[edges[e][1]]-v[edges[e][0]];
 assert(T.every((v,i)=>at(i,v)===158),'Foster resistance');
 const C=marked.map(i=>marked.map(j=>BigInt(320*+(i===j)-at(i,T[j]))));
 const det=a=>a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]);
 let d=det(C);assert(d>0n,'positive');
 const adjugate=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>{let I=[0,1,2].filter(x=>x!==j),J=[0,1,2].filter(x=>x!==i);return BigInt((-1)**(i+j))*(C[I[0]][J[0]]*C[I[1]][J[1]]-C[I[0]][J[1]]*C[I[1]][J[0]])}));
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)assert(C[i].reduce((s,x,k)=>s+x*adjugate[k][j],0n)===d*BigInt(i===j),'adjugate');
 let sum=0n,rows=[];
 for(let e=0;e<edges.length;e++){
  let v=marked.map(i=>BigInt(at(e,T[i]))),num=158n*d+v.reduce((s,x,i)=>s+x*adjugate[i].reduce((t,y,j)=>t+y*v[j],0n),0n);
  if(marked.includes(e)){rows.push({edge:e,frozen:true,coefficient:'1/2',value:.5});continue}
  sum+=num;rows.push({edge:e,cut:prior.edgeCases[e].restrictedCut,coefficient:frac(num,640n*d),value:Number(num)/Number(640n*d)})
 }
 assert(sum===79n*320n*d,'deleted Foster');
 let grouped={};for(let r of rows){let k=r.frozen?'frozen':r.cut;let a=grouped[k]||(grouped[k]=[]);a.push(r.value)}
 const hist={};for(let r of rows)hist[r.coefficient]=(hist[r.coefficient]||0)+1;
 return {marked,transferMatrixNumerator:marked.map(i=>marked.map(j=>at(i,T[j]))),transferDenominator:320,woodburyDeterminant:d.toString(),fullCoefficient:'79/320',distinctCoefficients:Object.keys(hist).length,histogram:hist,grouped:Object.fromEntries(Object.entries(grouped).map(([k,a])=>[k,{count:a.length,min:Math.min(...a),max:Math.max(...a),mean:a.reduce((x,y)=>x+y,0)/a.length}])),rows,fosterSum:frac(sum,640n*d),allCoefficientsSum:'41',scope:'large lambda leading projection for saturated restricted cycle space; no 78-dimensional susceptibility solved'}
}
const fs=require('fs');let p=JSON.parse(fs.readFileSync(__dirname+'/toe_20261215_temporal_native_five_fronts_results.json','utf8')).native;console.log(JSON.stringify(main(p),null,2));
