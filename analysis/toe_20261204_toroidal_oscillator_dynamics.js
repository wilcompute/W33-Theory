// Exact standalone Node.js replay
function run(){
 const R=n=>Array.from({length:n},(_,i)=>i), mod=x=>(x%3+3)%3, assert=(x,m="assertion")=>{if(!x)throw Error(m)}, count=(o,k,n=1)=>o[k]=(o[k]||0)+n, dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
 const offsets=[0,6,4], labels=R(21).map(i=>[Math.floor(i/3),i%3]), L=(m,d)=>(m+offsets[d])%7, ix=(m,d)=>3*((m%7+7)%7)+d;
 const P=labels.map(([m,d])=>ix(m,(d+1)%3)),Q=labels.map(([m,d])=>ix(L(m,d)-offsets[(d+1)%3],(d+1)%3));
 const inv=p=>R(p.length).map(i=>p.indexOf(i)),Pi=inv(P),Qi=inv(Q);
 const edges=labels.map(([m,d])=>[m,7+L(m,d)]), B=R(14).map(i=>edges.map(([a,b])=>i===a?-1:i===b?1:0));
 let par=R(14),root=i=>{while(par[i]!==i)i=par[i];return i},tree=[],ch=[];
 edges.forEach(([a,b],i)=>{let x=root(a),y=root(b);if(x===y)ch.push(i);else{tree.push(i);par[x]=y}});assert(tree.length===13&&ch.length===8);
 function echelon(rows,n=8){
  let a=rows.map(r=>r.map(mod)),k=0,piv=[];
  for(let j=0;j<n&&k<a.length;j++){let i=a.findIndex((r,i)=>i>=k&&r[j]);if(i<0)continue;[a[i],a[k]]=[a[k],a[i]];if(a[k][j]===2)a[k]=a[k].map(x=>mod(2*x));for(let i=0;i<a.length;i++)if(i!==k&&a[i][j]){let c=a[i][j];for(let l=j;l<n;l++)a[i][l]=mod(a[i][l]-c*a[k][l])}piv.push(j);k++}return [a.slice(0,k),piv]
 }
 function contains([a,p],v){v=v.map(mod);for(let i=0;i<p.length;i++){let j=p[i],c=v[j];if(c)for(let k=j;k<8;k++)v[k]=mod(v[k]-c*a[i][k])}return v.every(x=>x===0)}
 function face(bits){
  let p=P.map((x,i)=>(bits>>labels[i][0]&1)?Pi[i]:x),q=Q.map((x,i)=>(bits>>(7+L(...labels[i]))&1)?Qi[i]:x),c=q.map(x=>p[x]),seen=new Uint8Array(21),fs=[],lengths=[];
  for(let i=0;i<21;i++)if(!seen[i]){let z=R(21).map(()=>0),j=i,n=0;while(!seen[j]){seen[j]=1;z[j]++;z[q[j]]--;j=c[j];n+=2}fs.push(z);lengths.push(n)}
  assert(fs.every(f=>B.every(b=>dot(f,b)===0)));
  return {fs,lengths,e:echelon(fs.map(f=>ch.map(j=>f[j]))),g:(9-fs.length)/2}
 }
 const all=R(16384).map(face);assert(all.every(a=>a.e[0].length===a.fs.length-1));
 let flat=R(all.length).filter(i=>all[i].g===1),U=echelon(flat.flatMap(i=>all[i].e[0])),V=echelon(all.flatMap(a=>a.e[0]));assert(U[0].length===8&&V[0].length===8);
 const flatPair={};for(let i=0;i<flat.length;i++)for(let j=i+1;j<flat.length;j++)count(flatPair,3**(8-echelon([...all[flat[i]].e[0],...all[flat[j]].e[0]])[0].length));
 // Geometry paths at a genus ceiling, component census.
 let barrier=[];for(let g=1;g<=4;g++){let seen=new Uint8Array(all.length),c=[];for(let i=0;i<all.length;i++)if(!seen[i]&&all[i].g<=g){let q=[i];seen[i]=1;for(let j of q)for(let b=0;b<14;b++){let k=j^(1<<b);if(!seen[k]&&all[k].g<=g){seen[k]=1;q.push(k)}}let f=q.filter(k=>all[k].g===1).length;if(f)c.push({states:q.length,flat:f})}barrier.push({max_genus:g,flat_components:c})}
 // Enumerate every 6-cycle on the fixed bipartite graph.
 const adj=R(14).map(i=>edges.flatMap(([a,b],j)=>i===a?[[b,j,1]]:i===b?[[a,j,-1]]:[]));
 let six=[];for(let s=0;s<14;s++){function dfs(path,es){let u=path.at(-1);if(path.length===6){let t=adj[u].find(x=>x[0]===s);if(t&&path[1]<path.at(-1)){let z=R(21).map(()=>0);for(let [,j,a]of [...es,t])z[j]=a;six.push(ch.map(j=>z[j]))}return}for(let a of adj[u])if(a[0]>s&&!path.includes(a[0]))dfs([...path,a[0]],[...es,a])}dfs([s],[])}
 assert(six.length===28&&echelon(six)[0].length===8);
 // Dual X distance: one edge repeated in a face gives a dual loop. Parallel dual edges give a 2-cycle.
 // Neither can be a coboundary since Heawood edge-connectivity >=3 (verify cuts).
 let mincut=21;for(let mask=1;mask<1<<13;mask++)mincut=Math.min(mincut,edges.filter(([a,b])=>((mask>>a)&1)!==((mask>>b)&1)).length);assert(mincut===3);
 let distance={},curvature={},flatmask=[];
 for(let i=0;i<all.length;i++){let a=all[i],z=six.find(c=>!contains(a.e,c));assert(z);
  let col=edges.map((_,j)=>a.fs.map(f=>f[j])),dx=col.some(c=>c.every(v=>v===0))?1:2;
  if(dx===2){let seen=new Set(),parallel=false;for(let c of col){let k=c.map(x=>x*(c.find(x=>x!==0)||1)).join(",");if(seen.has(k))parallel=true;seen.add(k)}if(!parallel){assert(a.g===1);dx=3}}
  count(distance,`${a.g}:dZ6:dX${dx}`);let action=a.lengths.reduce((s,l)=>s+(6-l)**2,0);count(curvature,`${a.g}:${action}`);if(a.g===1)flatmask.push(i)
 }
 // Count admissible flux labels in each geometry, and topology-conditioned multiplicities of an individual flux.
 let ways=new Uint16Array(6561),fg=new Uint8Array(6561),genusCounts=R(5).map(()=>new Uint16Array(6561)),powers=R(8).map(i=>3**i);
 for(let a of all){let [rows,p]=a.e,free=R(8).filter(i=>!p.includes(i)),n=3**free.length;
  for(let k=0;k<n;k++){let v=R(8).map(()=>0),c=k;for(let j of free){v[j]=c%3;c=Math.floor(c/3)}for(let i=0;i<p.length;i++)v[p[i]]=mod(-dot(rows[i],v));let z=dot(v,powers);ways[z]++;genusCounts[a.g][z]++;if(a.g===1)fg[z]++}
 }
 assert(ways[0]===16384&&fg[0]===16&&Array.from(ways).filter(x=>x===16384).length===1);
 let fluxHistogram={},flatFluxHistogram={},gcount={};for(let i=0;i<6561;i++){count(fluxHistogram,ways[i]);count(flatFluxHistogram,fg[i])}
 let degeneracy=[];for(let g=1;g<=4;g++){let a=all.filter(a=>a.g===g).length;degeneracy.push({g,rotations:a,logical_dimension:3**(2*g),total:a*3**(2*g),sumcheck:Array.from(genusCounts[g]).reduce((s,x)=>s+x,0)})}assert(degeneracy.every(x=>x.total===x.sumcheck));
 // Isolated monotone chain, exact spectral blocks and reversible syndrome registers.
 const path=[0,1,3,35];assert(path.every((x,i)=>all[x].g===i+1));
 for(let i=1;i<path.length;i++)assert(all[path[i]].e[0].every(r=>contains(all[path[i-1]].e,r)));
 let blocks=R(4).map(i=>({first_genus:i+1,multiplicity:3**(2*(i+1))-(i?3**(2*i):0),chain_length:4-i,lowest_over_t:-2*Math.cos(Math.PI/(5-i))}));
 // Partition functions: vertex sector independent; face check values sum to 0.
 let thermo=[];for(let beta of [.1,.5,1,2,4,8])for(let kappa of [0,1,2,3,4,6]){
  let w=degeneracy.map(({g,rotations,logical_dimension})=>{let F=9-2*g,x=Math.exp(-beta);return rotations*logical_dimension*((1+2*x)**F+2*(1-x)**F)/3*Math.exp(-beta*kappa*(g-1))});
  let Z=w.reduce((s,x)=>s+x,0);thermo.push({beta,kappa,prob:w.map(x=>x/Z),mean_g:w.reduce((s,x,i)=>s+(i+1)*x/Z,0)})
 }
 return {edges,tree,chords:ch,flat_masks:flatmask,common_flat_face_rank:U[0].length,common_all_face_rank:V[0].length,flat_pair_ground_overlap_dimension:flatPair,genus_barrier:barrier,distance,curvature,flux_support_histogram:fluxHistogram,flat_flux_histogram:flatFluxHistogram,flux_supported_geometries:Array.from(ways),genus_degeneracy:degeneracy,chain:path,chain_spectral_blocks:blocks,thermodynamics:thermo,scope:"Exact gauge-fixed commuting CSS comparator; topology hopping identity on edge basis. Unique zero-flux kinetic ground follows PF, not native gravity; register-control and conjugate momentum terms required for nontrivial logical dynamics."}
}
console.log(JSON.stringify(run(),null,2));
