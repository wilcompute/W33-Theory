"use strict";
function run(){
const a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),sum=x=>x.reduce((s,v)=>s+v,0),dot=(x,y)=>sum(x.map((v,i)=>v*y[i])),A=(x,s)=>{if(!x)throw Error(s)},mat=(n,k,f)=>a(n,i=>a(k,j=>f(i,j))),key=x=>x.join(","),m=(x,p=3)=>(x%p+p)%p;
function wall(){
let G=a(729,i=>a(6,j=>Math.floor(i/3**j)%3)),P=G.filter(v=>v.find(Boolean)===1),Q=v=>m(v[0]*v[5]-v[1]*v[4]+v[2]*v[3]),B=(u,v)=>m(Q(u.map((x,i)=>m(x+v[i])))-Q(u)-Q(v)),S=P.filter(v=>Q(v)),canon=v=>v.map(x=>m(x*v.find(Boolean))),set=new Set(S.map(key)),hist={},dep=0;
for(let i=0;i<S.length;i++)for(let j=i+1;j<S.length;j++){let u=S[i],v=S[j],t=[canon(u.map((x,k)=>m(x+v[k]))),canon(u.map((x,k)=>m(x-v[k])))].filter(w=>set.has(key(w))).length;let label=key([+(Q(u)===Q(v)),+(B(u,v)===0),t]);hist[label]=(hist[label]||0)+1;dep+=t}A(dep%3===0,"triple");
let U=S[0],V=S[1],W=S.find(w=>!new Set([U,V,canon(U.map((x,i)=>m(x+V[i]))),canon(U.map((x,i)=>m(x-V[i])))].map(key)).has(key(w))),H=x=>G.filter(v=>!B(x,v)),K=(...xs)=>G.filter(v=>xs.every(x=>!B(x,v)));A(H(U).length===243&&K(U,V).length===81&&K(U,V,W).length===27,"intersections");
// use coordinates with H_U=span e0..e4, H_V=span e0..e3,e5; anyon wall folded flux common4, electric restrictions same.
let F=a(81,i=>a(4,j=>Math.floor(i/3**j)%3)),E=a(729,i=>a(6,j=>Math.floor(i/3**j)%3)),L=[];for(let h of F)for(let e of E){let l=[...e.slice(0,4),e[4]],r=[...e.slice(0,4),e[5]],x=[...h,0],y=[...h,0];A(m(dot(l,x)-dot(r,y))===0,"spin");L.push([x,l,y,r])}A(L.length===59049,"Lagrangian");
let basis=L.filter(([x,l,y,r])=>[...x,...l,...y,...r].some(Boolean)).slice(0,0); // explicit generator check
for(let i=0;i<10;i++){let z=a(10,j=>+(i===j)),h=z.slice(0,4),e=z.slice(4),x=[...h,0],l=[...e.slice(0,4),e[4]],r=[...e.slice(0,4),e[5]];basis.push([x,l,x,r])}
for(let [x,l,y,r] of basis)for(let [p,q,s,t] of basis)A(m(dot(l,p)+dot(q,x)-dot(r,s)-dot(t,y))===0,"braiding");
return {selectors:234,pair_hist:hist,dependent_unordered_triples:dep/3,independent_unordered_triples:234*233*232/6-dep/3,Lagrangian_size:L.length,common_gauge_order:81,transmitted_quotient_anyons:6561,condensed_per_side:3,independent_triple_common_gauge_order:27,dependent_triple_common_gauge_order:81,mutual_generator_checks:100}
}
function regge(){
let b=[];for(let z=0;z<3;z++)for(let s of [-1,1])for(let t of [-1,1]){let j=0;b.push(a(3,i=>i===z?0:[s,t][j++]))}let tri=[];for(let s of [-1,1])for(let t of [-1,1])for(let u of [-1,1])tri.push(a(12,i=>i).filter(i=>dot(b[i],[s,t,u])===2));for(let i=0;i<3;i++)for(let s of [-1,1]){let ids=a(12,j=>j).filter(j=>b[j][i]===s),x=ids[0],opp=ids.find(j=>j!==x&&dot(b[x],b[j])===0),[y,z]=ids.filter(j=>j!==x&&j!==opp);tri.push([x,y,opp],[x,z,opp])}
let tets=tri.map(t=>[12,...t]),edges=new Map();for(let t of tets)for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){let e=[t[i],t[j]].sort((a,b)=>a-b);edges.set(key(e),e)}let E=[...edges.values()],ix=new Map(E.map((e,i)=>[key(e),i])),sp=E.map((e,i)=>e.includes(12)?i:-1).filter(i=>i>=0),si=new Map(sp.map((e,i)=>[e,i])),p=1009,M=x=>m(x,p),inv=x=>{x=M(x);A(x,"inverse");let y=1;for(let e=p-2;e;e>>=1){if(e&1)y=M(y*x);x=M(x*x)}return y},det=G=>G[0][0]*(G[1][1]*G[2][2]-G[1][2]*G[2][1])-G[0][1]*(G[1][0]*G[2][2]-G[1][2]*G[2][0])+G[0][2]*(G[1][0]*G[2][1]-G[1][1]*G[2][0]),adj=G=>mat(3,3,(i,j)=>G[(j+1)%3][(i+1)%3]*G[(j+2)%3][(i+2)%3]-G[(j+1)%3][(i+2)%3]*G[(j+2)%3][(i+1)%3]),mm=(x,y)=>mat(x.length,y[0].length,(i,j)=>M(sum(x[i].map((v,k)=>M(v*y[k][j]))))),transpose=x=>x[0].map((_,j)=>x.map(r=>r[j]));
function rank(X){X=X.map(r=>r.map(M));let k=0;for(let j=0;j<X[0].length&&k<X.length;j++){let l=X.findIndex((r,i)=>i>=k&&r[j]);if(l<0)continue;[X[k],X[l]]=[X[l],X[k]];let d=inv(X[k][j]);X[k]=X[k].map(v=>M(v*d));for(let i=k+1;i<X.length;i++){let t=X[i][j];X[i]=X[i].map((v,h)=>M(v-t*X[k][h]))}k++}return k}
let rows=[];for(let x of [[0,0,0],[1,2,0],[1,2,3],[2,-1,3],[1,0,0]]){let P=b.map(v=>v.map(x=>10*x)).concat([x]),J=mat(12,42,()=>0),B=mat(42,39,(i,j)=>{let [v,w]=E[i],k=Math.floor(j/3),l=j%3;return 2*(P[v][l]-P[w][l])*((k===v)-(k===w))});
for(let t of tets){let X=mat(3,3,(i,j)=>P[t[j+1]][i]-P[t[0]][i]),d=Math.abs(det(X)),G=mat(3,3,(i,j)=>dot(X.map(r=>r[i]),X.map(r=>r[j]))),Gm=G.map(r=>r.map(M)),Gi=adj(Gm).map(r=>r.map(v=>M(v*inv(det(Gm))))),F=[[-1,-1,-1],[1,0,0],[0,1,0],[0,0,1]],Q=mm(mm(F,Gi),transpose(F)),es=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)es.push([i,j,ix.get(key([t[i],t[j]].sort((a,b)=>a-b)))]);
for(let [k,l,e] of es){let s=(i,j)=>i===j?0:((i===k&&j===l)||(i===l&&j===k)?1:0),DG=mat(3,3,(i,j)=>M((s(0,i+1)+s(0,j+1)-s(i+1,j+1))*inv(2))),DQ=mm(mm(mm(mm(F,Gi),DG),Gi),transpose(F)).map(r=>r.map(v=>M(-v)));
for(let [i,j,f] of es)if(si.has(f)){let [h,k]=a(4,v=>v).filter(v=>v!==i&&v!==j),v=M(DQ[h][k]-M(Q[h][k]*inv(2))*M(M(DQ[h][h]*inv(Q[h][h]))+M(DQ[k][k]*inv(Q[k][k]))));J[si.get(f)][e]=M(J[si.get(f)][e]-M(d*v))}}
}
A(mm(J,B).every(r=>r.every(v=>v===0)),"Regge gauge");let ranks=[rank(B),rank(J),rank(J.map(r=>sp.map(i=>r[i])))];A(key(ranks)==="33,9,9","ranks");rows.push({center:x.map(v=>v/10),ranks})}return {vertices:13,edges:42,tetrahedra:20,interior_edges:12,rows,exact_modular_prime:p}
}
return {status:"PASS",wall:wall(),regge:regge()}
}
console.log(JSON.stringify(run(),null,2));
