// Node standalone
function run(){
 const R=n=>Array.from({length:n},(_,i)=>i),count=(o,k)=>o[k]=(o[k]||0)+1,assert=(x,m)=>{if(!x)throw Error(m)},t=[0,6,4],lab=R(21).map(i=>[Math.floor(i/3),i%3]),L=(m,d)=>(m+t[d])%7,ix=(m,d)=>3*((m%7+7)%7)+d;
 const P=lab.map(([m,d])=>ix(m,(d+1)%3)),Q=lab.map(([m,d])=>ix(L(m,d)-t[(d+1)%3],(d+1)%3)),inv=p=>R(p.length).map(i=>p.indexOf(i)),Pi=inv(P),Qi=inv(Q);
 function lengths(mask){let p=P.map((x,i)=>(mask>>lab[i][0]&1)?Pi[i]:x),q=Q.map((x,i)=>(mask>>(7+L(...lab[i]))&1)?Qi[i]:x),c=q.map(x=>p[x]),seen=new Uint8Array(21),fs=[];
 for(let i=0;i<21;i++)if(!seen[i]){let j=i,n=0;while(!seen[j]){seen[j]=1;n+=2;j=c[j]}fs.push(n)}return fs.sort((a,b)=>a-b)}
 let hist={};for(let m=0;m<16384;m++)count(hist,lengths(m).join(","));
 const partitions=Object.entries(hist).map(([k,n])=>({lengths:k.split(",").map(Number),count:n}));
 const flat=partitions.find(x=>x.lengths.length===7);assert(flat.count===16,"flat");
 // Directed-dart face hopping; staggered on bipartite tail vertex. Fill negative band.
 function energy(ls,h,phase=0){return -ls.reduce((s,l)=>s+R(l).reduce((z,k)=>z+Math.sqrt(1+4*h*h*Math.cos((2*Math.PI*k+phase)/l)**2),0)/2,0)}
 const trace=(ls,n)=>ls.reduce((s,l)=>s+l*R(n+1).reduce((s,j)=>s+(((n-2*j)%l===0)?choose(n,j):0),0),0);
 function choose(n,k){let s=1;for(let i=1;i<=k;i++)s=s*(n-i+1)/i;return s}
 for(let p of partitions){assert(trace(p.lengths,2)===84&&trace(p.lengths,4)===252,"short walks");assert(trace(p.lengths,6)===840+12*p.lengths.filter(x=>x===6).length,"hex coefficient")}
 let results=[];for(let h of [.01,.03,.05,.1,.2,.5,1,2,5,10]){
  let e0=energy(flat.lengths,h),other=partitions.filter(p=>p!==flat).map(p=>({ls:p.lengths,d:energy(p.lengths,h)-e0})).sort((a,b)=>a.d-b.d);
  assert(other[0].d>0,"flat minimum");
  let flux=energy([6],h,2*Math.PI/3)-energy([6],h,0);
  results.push({h,geometry_gap:other[0].d,ratio_gap_h6:other[0].d/h**6,closest:other[0].ls,hex_flux_gap:flux,flux_ratio_h6:flux/h**6});
 }
 // Exact coefficient from binomial sqrt expansion: -1/2 * binomial(1/2,3) * trace(A^6).
 return {partition_count:partitions.length,partitions,trace2:84,trace4:252,trace6:"840+12*N6",induced_hex_coefficient:-3/8,flux_penalty_coefficient:9/16,results,scope:"Free fermions on oriented darts, staggered mass and local routing; static classical orientation and background U(1)/Z3 phases; negative band filled. No dynamical gauge transport yet."}
}
console.log(JSON.stringify(run(),null,2));
