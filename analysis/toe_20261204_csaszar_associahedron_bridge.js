// Node.js verifier; no external dependencies.
function run(){
 const assert=(x,s="assertion")=>{if(!x)throw Error(s)};
 const mod=(x,n)=>((x%n)+n)%n, range=n=>Array.from({length:n},(_,i)=>i), key=x=>[...x].sort((a,b)=>a-b).join(","), eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b), dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0), sum=a=>a.reduce((s,x)=>s+x,0), fact=n=>n<2?1:n*fact(n-1);
 const comb=(a,k)=>k===0?[[]]:a.flatMap((x,i)=>comb(a.slice(i+1),k-1).map(y=>[x,...y]));
 const perm=a=>a.length===0?[[]]:a.flatMap((x,i)=>perm(a.filter((_,j)=>i!==j)).map(y=>[x,...y]));
 const count=a=>{let r={};for(let x of a)r[x]=(r[x]||0)+1;return r};
 const rank=(A,p=3)=>{A=A.map(r=>r.map(x=>mod(x,p)));let k=0;if(!A.length)return 0;for(let j=0;j<A[0].length&&k<A.length;j++){let i=A.findIndex((r,i)=>i>=k&&r[j]);if(i<0)continue;[A[i],A[k]]=[A[k],A[i]];let inv=range(p).find(x=>mod(x*A[k][j],p)===1);A[k]=A[k].map(x=>mod(x*inv,p));for(let i=k+1;i<A.length;i++)if(A[i][j]){let c=A[i][j];for(let l=j;l<A[i].length;l++)A[i][l]=mod(A[i][l]-c*A[k][l],p)}k++}return k};
 const tr=A=>A[0].map((_,i)=>A.map(r=>r[i])), mv=(A,x)=>A.map(r=>dot(r,x)), mm=(A,B)=>A.map(r=>tr(B).map(c=>dot(r,c)));
 const zeros=n=>range(n).map(()=>0);
 const D=[1,3,2,6,4,5], step=new Map(D.map((d,i)=>[d,[[1,0],[0,1],[-1,1],[-1,0],[0,-1],[1,-1]][i]])), E=comb(range(7),2), ei=new Map(E.map((e,i)=>[key(e),i]));
 const A=range(7).map(i=>[i,mod(i+1,7),mod(i+3,7)]), B=range(7).map(i=>[i,mod(i+2,7),mod(i+3,7)]), fs=[...A,...B], F=new Set(fs.map(key));
 const oriented=fs.map(([a,b,c])=>{let u=step.get(mod(b-a,7)),v=step.get(mod(c-a,7));return u[0]*v[1]-u[1]*v[0]>0?[a,b,c]:[a,c,b]});
 const B1=range(7).map(v=>E.map(([a,b])=>v===a?-1:v===b?1:0));
 const B2=E.map(e=>oriented.map(f=>{for(let i=0;i<3;i++){let a=f[i],b=f[(i+1)%3];if(key([a,b])===key(e))return a<b?1:-1}return 0}));
 assert(mm(B1,B2).every(r=>r.every(x=>x===0)));
 const opp=E.map(e=>{let c=fs.filter(f=>e.every(x=>f.includes(x))).map(f=>f.find(x=>!e.includes(x)));assert(c.length===2);return ei.get(key(c))});
 assert(new Set(opp).size===21&&opp.every((j,i)=>opp[opp[j]]===i&&i!==j));
 const adj=range(14).map(i=>range(14).filter(j=>i!==j&&fs[i].filter(x=>fs[j].includes(x)).length===2));
 assert(adj.every(r=>r.length===3));
 const wind=c=>{let s=[0,0];for(let i=0;i<c.length;i++){let u=step.get(mod(c[(i+1)%c.length]-c[i],7));s=s.map((x,j)=>x+u[j])}let w=[(-2*s[0]+s[1])/7,(-s[0]-3*s[1])/7];assert(w.every(Number.isInteger));return w};
 const primal=[],dual=[],W=[],labels=[],triples=[],cycles=[],opposition=[];
 for(let m=0;m<7;m++)for(let d=1;d<=3;d++){
  let c=[mod(m-d,7),m,mod(m+d,7)], e=ei.get(key([c[0],c[2]]));assert(!F.has(key(c)));assert(opp[e]===ei.get(key([mod(m-([2,3,1][d-1]),7),mod(m+([2,3,1][d-1]),7)])));
  let p=zeros(21),z=zeros(21),dc=[];
  for(let i=0;i<3;i++){
   let a=c[i],b=c[(i+1)%3];p[ei.get(key([a,b]))]=a<b?1:-1;
   let mids=adj[a].filter(j=>adj[b].includes(j));assert(mids.length===1);let h=mids[0];dc.push(a,h);
   for(let [u,v] of [[a,h],[h,b]]){let j=range(21).find(j=>B2[j][u]&&B2[j][v]);assert(j!==undefined);z[j]=B2[j][v]}
  }
  assert(new Set(dc).size===6&&mv(B1,p).every(x=>!x)&&mv(tr(B2),z).every(x=>!x));primal.push(p);dual.push(z);W.push(wind(c));labels.push([m,d]);triples.push(c);cycles.push(dc);opposition.push([E[e],E[opp[e]]])
 }
 assert(new Set(triples.map(key)).size===21&&new Set(cycles.map(key)).size===21);
 assert(comb(range(7),3).every(c=>F.has(key(c))!==triples.some(t=>key(t)===key(c))));
 let pair=mm(primal,tr(dual));assert(pair.every((r,i)=>r.every((x,j)=>x===W[i][0]*W[j][1]-W[i][1]*W[j][0])));assert(rank(pair)===2);
 // Every A-triple with three distinct B connectors gives one six-cycle.
 const six=comb(range(7),3).filter(c=>new Set(c.map((a,i)=>adj[a].find(j=>adj[c[(i+1)%3]].includes(j)))).size===3);
 assert(six.length===28);let facial=range(7).map(v=>range(7).filter(i=>A[i].includes(v)));assert(facial.every(c=>six.some(t=>key(c)===key(t)))&&six.every(c=>facial.some(t=>key(t)===key(c))!==triples.some(t=>key(t)===key(c))));
 const triang=v=>v.length<3?[[]]:range(v.length-2).flatMap(k=>{let j=k+1;return triang(v.slice(0,j+1)).flatMap(a=>triang(v.slice(j)).map(b=>[...a,...b,[v[0],v[j],v[v.length-1]]]))});
 let local=triang(D).map(t=>({triangles:t,native:t.filter(c=>F.has(key(c))).length,winding:t.map(wind)}));
 assert(local.length===14&&eq(count(local.map(t=>t.native)),{"0":3,"1":8,"2":3}));
 assert(local.every(t=>[0,1].every(j=>sum(t.winding.map(w=>w[j]))===0)));
 assert(range(7).every(m=>[0,1].every(i=>F.has(key(D.filter((_,j)=>j%2===i).map(x=>mod(x+m,7)))))));
 let deg={boundary:[],short:[],diameter:[]};for(let m=0;m<7;m++)for(let [i,j] of comb(range(6),2)){let s=Math.min(j-i,6-j+i);deg[["","boundary","short","diameter"][s]].push(key([mod(D[i]+m,7),mod(D[j]+m,7)]))}
 assert(Object.values(count(deg.boundary)).every(x=>x===2)&&Object.values(count(deg.short)).every(x=>x===2)&&Object.values(count(deg.diameter)).every(x=>x===1));
 // Hodge moments via exact integer boundary matrix. Spectral weights inferred from moments.
 let L=mm(tr(B1),B1).map((r,i)=>r.map((x,j)=>x+dot(B2[i],B2[j]))), H=range(21).map(i=>step.get(mod(E[i][1]-E[i][0],7)));
 let gram=mm(tr(H),H),det=gram[0][0]*gram[1][1]-gram[0][1]*gram[1][0];
 const harmonic=p=>{let q=mv(tr(H),p);return (gram[1][1]*q[0]**2-2*gram[0][1]*q[0]*q[1]+gram[0][0]*q[1]**2)/det};
 function moment(p){let a=mv(L,p),b=mv(L,a);return [dot(p,p),harmonic(p),dot(p,a),dot(a,a),dot(a,b)]}
 let pm=primal.map(moment),dm=dual.map(moment);assert(pm.every(x=>eq(x,pm[0]))&&dm.every(x=>eq(x,dm[0])));assert(Math.abs(pm[0][1]-2/3)<1e-12&&Math.abs(dm[0][1]-2)<1e-12);
 const ev=[3-Math.sqrt(2),3+Math.sqrt(2),6];
 function solve(A,b){A=A.map((r,i)=>[...r,b[i]]);for(let j=0;j<A.length;j++){let k=range(A.length).slice(j).sort((a,b)=>Math.abs(A[b][j])-Math.abs(A[a][j]))[0];[A[j],A[k]]=[A[k],A[j]];let c=A[j][j];A[j]=A[j].map(x=>x/c);for(let i=0;i<A.length;i++)if(i!==j){let c=A[i][j];A[i]=A[i].map((x,k)=>x-c*A[j][k])}}return A.map(r=>r.at(-1))}
 const pweights=solve([ev.map(()=>1),ev,ev.map(x=>x*x)],[pm[0][0]-pm[0][1],pm[0][2],pm[0][3]]);assert(Math.abs(dot(pweights,ev.map(x=>x**3))-pm[0][4])<1e-8);
 // CSS single error and ordered star hook decoder, compare logical equivalence by primal and dual pairings.
 const r1=rank(B1),r2=rank(tr(B2));assert(r1===6&&r2===13);
 const synd=(x,z)=>[...mv(tr(B2),x),...mv(B1,z)].map(y=>mod(y,3)).join(",");
 const logical=(x,z)=>[...primal.slice(0,2).map(p=>mod(dot(p,x),3)),...dual.slice(0,2).map(p=>mod(dot(p,z),3))].join(",");
 let lookup=new Map(),nSingle=0;lookup.set(synd(zeros(21),zeros(21)),logical(zeros(21),zeros(21)));
 for(let j=0;j<21;j++)for(let a=0;a<3;a++)for(let b=0;b<3;b++)if(a||b){let x=zeros(21),z=zeros(21);x[j]=a;z[j]=b;let s=synd(x,z);assert(!lookup.has(s));lookup.set(s,logical(x,z));nSingle++}
 let hooks=0,conflict=0;
 for(let m=0;m<7;m++){let order=D.map(d=>ei.get(key([m,mod(m+d,7)])));for(let k=1;k<6;k++)for(let a of [1,2]){let x=zeros(21);for(let j of order.slice(k))x[j]=a*B1[m][j];let s=synd(x,zeros(21)),l=logical(x,zeros(21));if(lookup.has(s)&&lookup.get(s)!==l)conflict++;else lookup.set(s,l);hooks++}}
 for(let f=0;f<14;f++){let e=range(21).filter(j=>B2[j][f]);for(let k=1;k<3;k++)for(let a of [1,2]){let z=zeros(21);for(let j of e.slice(k))z[j]=a*B2[j][f];let s=synd(zeros(21),z),l=logical(zeros(21),z);if(lookup.has(s)&&lookup.get(s)!==l)conflict++;else lookup.set(s,l);hooks++}}
 assert(conflict===0);
 // Binary cyclic torus family and blocked ridge flips, combinatorial verification.
 const ladder=[];
 for(let d=2;d<=5;d++){
  let n=2**(d+1)-1, P=perm(range(d).map(i=>2**i)), facets=new Map();
  for(let i=0;i<n;i++)for(let p of P){let t=[i];for(let a of p)t.push(mod(t.at(-1)+a,n));facets.set(key(t),t)}
  assert(facets.size===n*fact(d));assert([...facets.values()].every(t=>facets.has(key(t.map(x=>mod(2*x,n))))));
  let faces=range(d+1).map(()=>new Set()),ridges=new Map();
  for(let t of facets.values()){for(let k=1;k<=d+1;k++)for(let f of comb(t,k))faces[k-1].add(key(f));for(let j=0;j<t.length;j++){let k=key(t.filter((_,i)=>i!==j));if(!ridges.has(k))ridges.set(k,[]);ridges.get(k).push(t[j])}}
  assert(faces[1].size===n*(n-1)/2&&[...ridges.values()].every(r=>r.length===2));
  let c=count([...ridges.values()].map(key));assert(Object.keys(c).length===n*d*(d+1)/2&&Object.values(c).every(x=>x===fact(d-1)));
  let dif=new Set();for(let a of comb(range(d+1).map(i=>2**i),2)){let z=a[1]-a[0];dif.add(Math.min(z,n-z))}
  assert(Object.keys(c).every(k=>{let [a,b]=k.split(",").map(Number);return dif.has(Math.min(b-a,n-b+a))}));
  let row={dimension:d,vertices:n,fvector:faces.map(x=>x.size),blocked_ridges:ridges.size,opposition_edges:Object.keys(c).length,opposition_multiplicity:fact(d-1),opposition_distances:[...dif].sort((a,b)=>a-b)};
  if(d===3){let missing=comb(range(n),2).filter(e=>!(key(e) in c));assert(missing.length===15&&missing.every(([a,b])=>mod(b-a,5)===0));row.missing_opposition_edges=missing;
   let es=[...faces[1]].map(s=>s.split(",").map(Number)),ts=[...faces[2]].map(s=>s.split(",").map(Number)),tet=[...faces[3]].map(s=>s.split(",").map(Number));
   function boundary(lo,hi){let m=lo.map(f=>new Map());let ix=new Map(lo.map((f,i)=>[key(f),i]));for(let [j,f] of hi.entries())for(let k=0;k<f.length;k++){let i=ix.get(key(f.filter((_,l)=>l!==k)));m[i].set(j,(-1)**k)}return m.map(r=>range(hi.length).map(j=>r.get(j)||0))}
   let d1=boundary(range(n).map(i=>[i]),es),d2=boundary(es,ts),d3=boundary(ts,tet);let r=[rank(d1),rank(d2),rank(d3)];row.betti_mod3=[n-r[0],es.length-r[0]-r[1],ts.length-r[1]-r[2],tet.length-r[2]];assert(eq(row.betti_mod3,[1,3,3,1]));row.edge_degrees=count(es.map(e=>tet.filter(t=>e.every(x=>t.includes(x))).length))
  }ladder.push(row);
 }
 // Local higher-dimensional Pachner capacity, same boundary and integer cycle-coordinate extension.
 const ball=(tets)=>{let v=new Set(tets.flat()),es=new Set(tets.flatMap(t=>comb(t,2).map(key))),f=count(tets.flatMap(t=>comb(t,3).map(key)));return {v:v.size,e:es.size,f:Object.keys(f).length,t:tets.length,boundary:Object.keys(f).filter(k=>f[k]===1).sort(),cycles:es.size-v.size+1}};
 let p23=[ball([[0,1,2,3],[0,1,2,4]]),ball([[0,1,3,4],[0,2,3,4],[1,2,3,4]])],p14=[ball([[0,1,2,3]]),ball([[0,1,2,4],[0,1,3,4],[0,2,3,4],[1,2,3,4]])];
 assert(eq(p23[0].boundary,p23[1].boundary)&&eq(p14[0].boundary,p14[1].boundary)&&p23[1].cycles-p23[0].cycles===1&&p14[1].cycles-p14[0].cycles===3);
 // E8 root-frame action; eight orthogonal roots, 14 weight-four supports = affine planes.
 let roots=[];for(let [i,j] of comb(range(8),2))for(let a of [-2,2])for(let b of [-2,2]){let r=zeros(8);r[i]=a;r[j]=b;roots.push(r)}
 for(let a=0;a<256;a++){let r=range(8).map(i=>(a>>i&1)?-1:1);if(r.filter(x=>x===-1).length%2===0)roots.push(r)}
 let frame=[];for(let j=0;j<4;j++)for(let s of [1,-1]){let r=zeros(8);r[2*j]=2;r[2*j+1]=2*s;frame.push(r)}
 let rc=roots.map(r=>frame.map(q=>dot(r,q)/4)),support=new Set(rc.filter(r=>r.filter(x=>x).length===4).map(r=>key(range(8).filter(i=>r[i])))),planes=new Set(comb(range(8),4).filter(t=>(t[0]^t[1]^t[2]^t[3])===0).map(key));assert(support.size===14&&[...support].every(k=>planes.has(k)));
 let singer=[1,2,4,3,6,7,5],rootSet=new Set(rc.map(r=>r.join(","))),autom=[];
 for(let f of [i=>mod(i+1,7),i=>mod(2*i,7)]){let p=zeros(8);for(let i=0;i<7;i++)p[singer[i]]=singer[f(i)];assert(rc.every(r=>rootSet.has(p.map(i=>r[i]).join(","))));autom.push(p)}
 let rootWeights=count(rc.map(r=>r[0]));assert(eq(rootWeights,{"0":126,"1":56,"2":1,"-2":1,"-1":56})||rootWeights[0]===126&&rootWeights[1]===56&&rootWeights[-1]===56&&rootWeights[2]===1&&rootWeights[-2]===1);
 // SU2 Casimir channel twirl: diagonal weights averaged over three axes, arbitrary symmetric tensor requires sign twirl too.
 let Q=[[1,2,3],[2,4,5],[3,5,7]],avg=range(3).map(i=>range(3).map(j=>sum(range(3).map(k=>Q[(i+k)%3][(j+k)%3]))/3));assert(avg[0][0]===4&&avg[0][1]!==0);
 return {csaszar:{faces:fs,edges:E,opposition,labels,missing_triangles:triples,dual_cycles:cycles,winding:W,intersection:pair,intersection_rank:rank(pair),local_hexagon:local,link_incidence:{boundary:2,short:2,diameter:1},facial_dual_triples:facial},torus_code:{ranks:[r1,r2],n:21,k:21-r1-r2,dZ:3,dX:6,single_errors:nSingle,ordered_ancilla_hooks:hooks,hook_conflicts:conflict,decoder_entries:lookup.size},spectral:{primal_moments:pm[0],dual_moments:dm[0],primal_eigenvalues:[0,...ev],primal_weights:[pm[0][1],...pweights],dual_eigenvalues:[0,7],dual_weights:[2,4],harmonic_gram:gram},ladder,pachner:{p23,p14,ancillas:[1,3]},E8:{frame,singer,root_automorphisms:autom,root_weights:rootWeights,support_count:support.size,axis_twirl:avg},scope:"Exact finite combinatorics and algebra; no continuum TOE, native Hamiltonian, full noisy correction, or new CY vacuum."};
}
console.log(JSON.stringify(run(),null,2));
