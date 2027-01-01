// Exact finite Fano hidden-routing census; dependency-free Node.js.
"use strict";
const assert=(x,m)=>{if(!x)throw Error(m||"assertion")};
const E=[];for(let p=0;p<7;p++)for(let d of [0,1,3])E.push([p,(p-d+7)%7]);
const match=[];function rec(p,a,mask){if(p===7){match.push(a);return}for(let d of [0,1,3]){let l=(p-d+7)%7;if(!(mask>>l&1))rec(p+1,[...a,l],mask|(1<<l))}}rec(0,[],0);
const C=[];for(let a of match)for(let b of match)if(a.every((l,i)=>l!==b[i]))C.push([a,b,a.map((l,p)=>[p,(p+6)%7,(p+4)%7].find(z=>z!==l&&z!==b[p]))]);
const index=new Map(C.map((c,i)=>[JSON.stringify(c),i]));
const colors=C.map(c=>E.map(([p,l])=>c.findIndex(a=>a[p]===l)));
assert(match.length===24&&C.length===48);
const distances=colors.map((a,i)=>colors.map((b,j)=>a.reduce((s,x,k)=>s+(x!==b[k]),0)));
const hist={};for(let i=0;i<48;i++)for(let j=0;j<48;j++)if(i!==j)hist[distances[i][j]]=(hist[distances[i][j]]||0)+1;
assert(Math.min(...Object.keys(hist).map(Number))===9);
const adj=distances.map((r,i)=>r.flatMap((d,j)=>d===9?[j]:[]));
assert(adj.every(r=>r.length===7));
const kempe=C.map(c=>{let out=new Set();for(let a=0;a<3;a++)for(let b=a+1;b<3;b++){let seen=new Set();for(let p=0;p<7;p++)if(!seen.has(p)){let cyc=[],q=p;while(!seen.has(q)){seen.add(q);cyc.push(q);q=c[b].indexOf(c[a][q])}let t=c.map(x=>x.slice());for(let q of cyc)[t[a][q],t[b][q]]=[t[b][q],t[a][q]];out.add(index.get(JSON.stringify(t)))}}return [...out]});
function components(A){let seen=new Set(),sizes=[];for(let i=0;i<A.length;i++)if(!seen.has(i)){let q=[i];seen.add(i);for(let k=0;k<q.length;k++)for(let j of A[q[k]])if(!seen.has(j)){seen.add(j);q.push(j)}sizes.push(q.length)}return sizes}
assert(components(kempe).length===8&&components(kempe).every(x=>x===6)&&components(adj)[0]===48);
const inc=Array.from({length:7},(_,l)=>E.filter(x=>x[1]===l).map(x=>x[0]).sort().join(","));
let perms=[];function perm(a,rem){if(!rem.length){perms.push(a);return}for(let v of rem)perm([...a,v],rem.filter(w=>w!==v))}perm([],[0,1,2,3,4,5,6]);
let G=[];for(let p of perms){let l=inc.map(x=>inc.indexOf(x.split(",").map(Number).map(j=>p[j]).sort().join(",")));if(!l.includes(-1))G.push([p,l])}
function act(c,[p,l]){return c.map(a=>{let t=[];for(let i=0;i<7;i++)t[p[i]]=l[a[i]];return t})}
const orbit=new Set(G.map(g=>index.get(JSON.stringify(act(C[0],g)))));assert(G.length===168&&orbit.size===24);
assert(adj.every((r,i)=>r.every(j=>orbit.has(i)!==orbit.has(j))));
const witness=G.find(([p,l])=>p[0]===0&&[0,6,4].every(i=>l[i]!==i)&&l[l[l[0]]]===0);assert(witness);
for(let c of C){let A=Array.from({length:28},()=>[]);for(let p=0;p<7;p++){A[p].push(14+p);A[21+p].push(7+p)}
for(let [p,l] of E){let k=c.findIndex(a=>a[p]===l);A[k===0?p:14+p].push(k===1?7+l:21+l)}
assert(A.flat().length===35&&A.every(r=>r.length<=2));let din=Array(28).fill(0);A.flat().forEach(j=>din[j]++);assert(din.every(d=>d<=2));
let slow=0;for(let p=0;p<7;p++){let d=Array(28).fill(Infinity);d[p]=0;let q=[p];for(let i=0;i<q.length;i++)for(let j of A[q[i]])if(d[j]===Infinity){d[j]=d[q[i]]+1;q.push(j)}for(let l=0;l<7;l++){assert(Number.isFinite(d[7+l])===E.some(([x,y])=>x===p&&y===l));if(d[7+l]===3)slow++;}}assert(slow===7)}
// Exact characteristic polynomial using Faddeev-LeVerrier on sparse integer graph.
const n=48;let B=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i===j))),coeff=[1n];
for(let k=1;k<=n;k++){let M=Array.from({length:n},()=>Array(n).fill(0n));for(let i=0;i<n;i++)for(let j of adj[i])for(let l=0;l<n;l++)M[i][l]+=B[j][l];const tr=M.reduce((s,r,i)=>s+r[i],0n);assert(tr%BigInt(k)===0n);let c=-tr/BigInt(k);coeff.push(c);for(let i=0;i<n;i++)M[i][i]+=c;B=M}
function mul(p,q){let a=Array(p.length+q.length-1).fill(0n);p.forEach((x,i)=>q.forEach((y,j)=>a[i+j]+=x*y));return a}
let expected=[1n];for(let [k,m] of [[49n,1],[7n,16],[1n,7]])for(let i=0;i<m;i++)expected=mul(expected,[1n,0n,-k]);assert(coeff.every((x,i)=>x===expected[i]));
function native(q,dim,symp){const pts=[];for(let t=1;t<q**dim;t++){let a=Array.from({length:dim},(_,i)=>Math.floor(t/q**i)%q);if(a.find(x=>x!==0)===1)pts.push(a)}const pidx=new Map(pts.map((a,i)=>[a.join(","),i]));const L=new Map();for(let i=0;i<pts.length;i++)for(let j=i+1;j<pts.length;j++){let a=pts[i],b=pts[j];if(symp&&((a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1])%q+q)%q!==0)continue;let l=new Set();for(let s=0;s<q;s++)for(let t=0;t<q;t++)if(s||t){let x=a.map((z,k)=>(s*z+t*b[k])%q),f=x.find(z=>z!==0),iv=f===1?1:2; x=x.map(z=>z*iv%q);l.add(pidx.get(x.join(",")))}assert(l.size===q+1);let k=[...l].sort((x,y)=>x-y);L.set(k.join(","),k)}let lines=[...L.values()],degs=pts.map((_,i)=>lines.filter(l=>l.includes(i)).length);for(let i=0;i<lines.length;i++)for(let j=i+1;j<lines.length;j++)assert(lines[i].filter(x=>lines[j].includes(x)).length<=1);return {points:pts.length,lines:lines.length,point_degrees:[...new Set(degs)],line_degree:q+1,helpers:degs.reduce((s,d)=>s+Math.max(0,d-2),0)+lines.length*Math.max(0,q-1)}}
const nativeCases=[native(2,3,false),native(2,4,false),native(3,4,true)];assert(nativeCases.map(x=>x.helpers).join(",")==="14,110,160");
// Ninth-order tunneling of a local three-color mismatch Hamiltonian.
let conflict=[];for(let a=0;a<E.length;a++)for(let b=a+1;b<E.length;b++)if(E[a][0]===E[b][0]||E[a][1]===E[b][1])conflict.push([a,b]);
function gcd(a,b){while(b){let r=a%b;a=b;b=r}return a}
function rat(a,b=1n){let g=gcd(a,b);return [a/g,b/g]}
function add(a,b){return rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1])}
let totals={},energies={};
for(let i=0;i<48;i++)for(let j of adj[i]){
 let changed=colors[i].flatMap((v,k)=>v!==colors[j][k]?[k]:[]),DP=Array(512);DP[0]=[1n,1n];let hist={};
 for(let S=1;S<512;S++){let st=colors[i].slice();for(let k=0;k<9;k++)if(S>>k&1)st[changed[k]]=colors[j][changed[k]];
 let e=conflict.reduce((s,[a,b])=>s+(st[a]===st[b]),0);if(S<511){assert(e>0);hist[e]=(hist[e]||0)+1}
 let a=[0n,1n];for(let k=0;k<9;k++)if(S>>k&1)a=add(a,DP[S^(1<<k)]);DP[S]=S===511?a:rat(a[0],a[1]*BigInt(e))}
 let s=DP[511].map(String).join("/");totals[s]=(totals[s]||0)+1;energies[JSON.stringify(hist)]=(energies[JSON.stringify(hist)]||0)+1
}
assert(totals["16349/486"]===336&&Object.keys(totals).length===1);
// Prove full transitivity of the underlying symmetry G x S3, rather than assuming it.
let perm3=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];let joint=new Set();
for(let g of G)for(let s of perm3){let a=act(C[0],g);joint.add(index.get(JSON.stringify(s.map(i=>a[i]))))}
assert(joint.size===48);
let tunnel={exact_coefficients:totals,proper_subset_energy_census:energies,combined_graph_color_symmetry_orbit:joint.size,leading_ground_gap_coefficient:16349/486*(7-Math.sqrt(7))};
// Actual toroidal Heawood rotation systems and chart cover.
const stars=Array.from({length:14},()=>[]);E.forEach(([p,l],i)=>{stars[p].push([l+7,i]);stars[l+7].push([p,i])});for(let a of stars)a.sort((u,v)=>u[0]-v[0]);
function orient(c){let m=0;for(let v=0;v<14;v++)if((c[stars[v][1][1]]-c[stars[v][0][1]]+3)%3===2)m|=1<<v;return m}
const masks=colors.map(orient),un=masks.map(x=>Math.min(x,x^16383)),charts=[...new Set(un)];
function faceLengths(mask){let S=new Set();for(let [p,l] of E){S.add(p*14+l+7);S.add((l+7)*14+p)}let lens=[];while(S.size){let d=S.values().next().value,a=Math.floor(d/14),b=d%14,k=0;while(S.has(a*14+b)){S.delete(a*14+b);k++;let i=stars[b].findIndex(([v])=>v===a);let nb=stars[b][(i+((mask>>b&1)?2:1))%3][0];a=b;b=nb}lens.push(k)}return lens.sort((a,b)=>a-b)}
const flat=[];for(let m=0;m<16384;m++)if(faceLengths(m).join(",")==="6,6,6,6,6,6,6")flat.push(m);
assert(flat.length===16&&new Set(masks).size===16&&flat.every(x=>masks.includes(x))&&charts.length===8);
assert(charts.every(x=>un.filter(y=>x===y).length===6));assert(adj.every((r,i)=>new Set(r.map(j=>un[j])).size===7&&r.every(j=>un[j]!==un[i])));
const hol={};for(let a=0;a<8;a++)for(let b=a+1;b<8;b++)for(let c=b+1;c<8;c++){let i=un.indexOf(charts[a]),j=i;for(let k of [b,c,a])j=adj[j].find(v=>un[v]===charts[k]);let p=C[j].map(x=>C[i].findIndex(y=>JSON.stringify(x)===JSON.stringify(y)));assert(["102","210","021"].includes(p.join("")));hol[p.join("")]=(hol[p.join("")]||0)+1}
const toroidalCover={orientedFlatEmbeddings:flat,unorientedCharts:charts,chartsCount:charts.length,routeFiberSize:6,uniqueNeighborPerOtherChart:true,triangleHolonomies:hol,quotient:"K8",deck:"S3",monodromy:"S3"};
// Three-dimensional permutation representation of chart gain connection.
const refs=charts.map(m=>un.indexOf(m)),B3=Array.from({length:24},()=>Array(24).fill(0)),gains={};
for(let i=0;i<8;i++)for(let j=0;j<8;j++)if(i!==j){let k=adj[refs[i]].find(v=>un[v]===charts[j]);let p=C[k].map(a=>C[refs[j]].findIndex(b=>JSON.stringify(a)===JSON.stringify(b)));gains[i+","+j]=p;for(let a=0;a<3;a++)B3[3*j+p[a]][3*i+a]=1}
let residual=0;for(let a=0;a<24;a++)for(let b=0;b<24;b++){assert(B3[a][b]===B3[b][a]);let x=B3[a].reduce((s,v,k)=>s+v*B3[k][b],0);let expected=Math.floor(a/3)===Math.floor(b/3)?(a===b?7:0):2;residual=Math.max(residual,Math.abs(x-expected))}assert(residual===0);
let i0=[...orbit][0],j0=adj[i0][0];let eo=new Set(G.map(g=>[index.get(JSON.stringify(act(C[i0],g))),index.get(JSON.stringify(act(C[j0],g)))].join(",")));assert(eo.size===168);
toroidalCover.edgeOrbit=eo.size;toroidalCover.permutationGainTwoStepResidual=residual;toroidalCover.standardSector="A_std^2=7 I_16";toroidalCover.gains=gains;
// Oriented chart sections turn every gain into a reflection z -> omega^a conjugate(z).
let sameRefs=charts.map(c=>[...orbit].find(i=>un[i]===c)),M=Array.from({length:8},()=>Array(8).fill(null));
for(let i=0;i<8;i++)for(let j=0;j<8;j++)if(i!==j){let k=adj[sameRefs[i]].find(v=>un[v]===charts[j]);let p=C[k].map(a=>C[sameRefs[j]].findIndex(b=>JSON.stringify(a)===JSON.stringify(b)));assert(p[1]===(p[0]+2)%3&&p[2]===(p[0]+1)%3);M[j][i]=p[0]}
for(let i=0;i<8;i++)for(let j=i+1;j<8;j++){assert(M[i][j]===M[j][i]);let h=[0,0,0];for(let k=0;k<8;k++)if(k!==i&&k!==j)h[(M[i][k]-M[j][k]+3)%3]++;assert(h.every(x=>x===2))}
const N=Array.from({length:7},(_,i)=>Array.from({length:7},(_,j)=>i===j?null:(M[i+1][j+1]-M[0][i+1]-M[0][j+1]+6)%3));
const chi=[null,0,2,1,1,2,0],mod=x=>(x%7+7)%7,inv=x=>Array.from({length:7},(_,i)=>i).find(y=>mod(x*y)===1);
let paley=[];for(let a of perms)for(let t=0;t<3;t++)for(let s of [1,2])if(N.every((r,i)=>r.every((v,j)=>i===j||v===(s*chi[mod(a[i]-a[j])]+t)%3)))paley.push({a,s,t});assert(paley.length===42);
let coords=[7,...paley[0].a],got=new Set(G.map(g=>charts.map(m=>{let i=un.indexOf(m),j=index.get(JSON.stringify(act(C[i],g)));return coords[charts.indexOf(un[j])]}).join(","))),target=new Set();
for(let a=0;a<7;a++)for(let b=0;b<7;b++)for(let c=0;c<7;c++)for(let d=0;d<7;d++)if(mod(a*d-b*c)===1)target.add(coords.map(x=>{if(x===7)return c?mod(a*inv(c)):7;let den=mod(c*x+d);return den?mod((a*x+b)*inv(den)):7}).join(","));
assert(got.size===168&&target.size===168&&[...got].every(x=>target.has(x)));
toroidalCover.cubicConference={phaseMatrix:M,rowOverlapRootCounts:[2,2,2],paleyEquivalence:paley[0],paleyEquivalences:paley.length,projectiveLineCoordinates:coords,exactPSL2F7Action:got.size};
console.log(JSON.stringify({toroidalCover,tunnel,matchings:match.length,ordered_routings:C.length,automorphisms:G.length,visible_automorphism_orbit:orbit.size,symmetry_witness:witness,kempe_components:components(kempe),distance_histogram:hist,minimal_recolor_graph:{distance:9,degree:7,components:components(adj),crosses_orbits:true,characteristic_polynomial:"(x^2-49)(x^2-7)^16(x^2-1)^7",coefficients:coeff.map(String),lazy_gap:(1-1/Math.sqrt(7))/2,two_step_orbit_gap:6/7},nativeCases,visible_latency:{paths_length_2:14,paths_length_3:7,helpers:14,events:28,arcs:35,tracks:21}},null,2));

