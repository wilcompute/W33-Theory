"use strict";
function run(D){
const a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),sum=x=>x.reduce((s,v)=>s+v,0),dot=(x,y)=>sum(x.map((v,i)=>v*y[i])),A=(x,s)=>{if(!x)throw Error(s)},mat=(n,k,f)=>a(n,i=>a(k,j=>f(i,j))),key=x=>x.join(","),mod=(x,p)=>(x%p+p)%p;
function mirror(){
const cm=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]],cc=x=>[x[0],-x[1]],B=D.B,mon=B.map(M=>M.map(r=>{let j=r.findIndex(x=>x[0]||x[1]);A(j>=0&&r.filter(x=>x[0]||x[1]).length===1,"monomial");return [j,r[j]]})),dag=mon.map(M=>a(16,i=>{let j=M.findIndex(x=>x[0]===i);return [j,cc(M[j][1])]}));
let checks=0;for(let i=0;i<10;i++)for(let j=0;j<10;j++)for(let k=0;k<10;k++)for(let l=0;l<10;l++){let re=0,im=0;for(let x=0;x<16;x++){let y=x,z=[1,0];for(let M of [mon[i],dag[j],mon[k],dag[l]]){let [t,w]=M[y];y=t;z=cm(z,w)}if(y===x){re+=z[0];im+=z[1]}}A(re===16*(+(i===j&&k===l)- +(i===k&&j===l)+ +(i===l&&j===k))&&im===0,"Clifford trace");checks++}
let vec=a(10,i=>a(10,j=>+(i===j))),diff=(x,y)=>x.map((v,i)=>v-y[i]),cycles=[];for(let j=0;j<4;j++)for(let s of [-1,1])cycles.push(a(4,i=>(j+s*i+8)%4));
function loop(n){return sum(cycles.map(c=>{let d=c.map((i,j)=>diff(n[i],n[c[(j+1)%4]]));return 2+3*dot(d[0],d[1])+5/8*(dot(d[0],d[1])*dot(d[2],d[3])-dot(d[0],d[2])*dot(d[1],d[3])+dot(d[0],d[3])*dot(d[1],d[2]))}))}
let cases=[[0,0,0,0],[0,1,0,1],[0,1,2,3],[0,0,1,1],[0,1,2,1]].map(x=>({axes:x,coefficient:loop(x.map(i=>vec[i]))}));cases.push({axes:"alternating antiparallel",coefficient:loop([vec[0],vec[0].map(x=>-x),vec[0],vec[0].map(x=>-x)])});
return {checks,cases,uniform_frozen_gap:"g-z|t|",trace_expansion:"E4=Tr K^4/16-3Tr F² K²/32+5Tr F⁴/256"}
}
function regge(){
let p=1009,m=x=>mod(x,p),inv=x=>{x=m(x);A(x,"nonzero pivot");let y=1;for(let e=p-2;e;e>>=1){if(e&1)y=m(y*x);x=m(x*x)}return y},tr=x=>x[0].map((_,i)=>x.map(r=>r[i])),mm=(x,y)=>mat(x.length,y[0].length,(i,j)=>m(sum(x[i].map((v,k)=>m(v*y[k][j])))));
function elim(X,aug=false){X=X.map(r=>r.map(m));let n=X.length,k=0,cols=aug?n:X[0].length;for(let j=0;j<cols&&k<n;j++){let l=X.findIndex((r,i)=>i>=k&&r[j]);if(l<0)continue;[X[k],X[l]]=[X[l],X[k]];let z=inv(X[k][j]);X[k]=X[k].map(x=>m(x*z));for(let i=0;i<n;i++)if(i!==k){let c=X[i][j];X[i]=X[i].map((v,h)=>m(v-c*X[k][h]))}k++}return {rank:k,X}}
let inverse=X=>{let n=X.length,e=elim(X.map((r,i)=>r.concat(a(n,j=>+(i===j)))),true);A(e.rank===n,"inverse");return e.X.map(r=>r.slice(n))};
function detInt(X){if(X.length===1)return X[0][0];return sum(X[0].map((v,i)=>(i%2?-1:1)*v*detInt(X.slice(1).map(r=>r.filter((_,j)=>j!==i)))))}
function star(boundary,facets,center){
let nb=boundary.length,P=boundary.concat([center]),tets=facets.map(t=>[nb,...t]),edges=new Map(),hinges=new Map();for(let t of tets)for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){let e=[t[i],t[j]].sort((a,b)=>a-b);edges.set(key(e),e);for(let k=j+1;k<5;k++){let h=[t[i],t[j],t[k]].sort((a,b)=>a-b);if(h.includes(nb))hinges.set(key(h),h)}}let E=[...edges.values()],H=[...hinges.values()],ix=new Map(E.map((e,i)=>[key(e),i])),hi=new Map(H.map((h,i)=>[key(h),i])),sp=E.map((e,i)=>e.includes(nb)?i:-1).filter(i=>i>=0),B=mat(E.length,P.length*4,(i,j)=>{let [v,w]=E[i],k=Math.floor(j/4),l=j%4;return 2*(P[v][l]-P[w][l])*((k===v)-(k===w))}),J=mat(H.length,E.length,()=>0);
for(let t of tets){let X=mat(4,4,(i,j)=>P[t[j+1]][i]-P[t[0]][i]),d=Math.abs(detInt(X)),G=mat(4,4,(i,j)=>dot(X.map(r=>r[i]),X.map(r=>r[j]))),Gi=inverse(G),F=[a(4,()=>-1),...mat(4,4,(i,j)=>+(i===j))],Q=mm(mm(F,Gi),tr(F)),es=[];for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)es.push([i,j,ix.get(key([t[i],t[j]].sort((a,b)=>a-b)))]);
for(let [k,l,e] of es){let s=(i,j)=>i!==j&&((i===k&&j===l)||(i===l&&j===k))?1:0,DG=mat(4,4,(i,j)=>m((s(0,i+1)+s(0,j+1)-s(i+1,j+1))*inv(2))),DQ=mm(mm(mm(mm(F,Gi),DG),Gi),tr(F)).map(r=>r.map(v=>m(-v)));
for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){let h=t.filter((_,k)=>k!==i&&k!==j).sort((a,b)=>a-b),f=hi.get(key(h));if(f===undefined)continue;let v=m(DQ[i][j]-m(Q[i][j]*inv(2))*m(m(DQ[i][i]*inv(Q[i][i]))+m(DQ[j][j]*inv(Q[j][j]))));J[f][e]=m(J[f][e]-m(d*v))}}
}
A(mm(J,B).every(r=>r.every(v=>!v)),"compatibility");let rb=elim(B).rank,rj=elim(J).rank,rs=elim(J.map(r=>sp.map(i=>r[i]))).rank;A(rb===4*P.length-10&&rj===E.length-rb&&rs===sp.length-4,"rank");return {vertices:P.length,edges:E.length,hinges:H.length,simplices:tets.length,spokes:sp.length,rankB:rb,rankR:rj,rankInterior:rs}
}
let simplex=[[-10,-10,-10,-10],...mat(4,4,(i,j)=>i===j?10:0)],fac=a(5,i=>a(5,j=>j).filter(j=>j!==i)),cross=a(8,i=>a(4,j=>Math.floor(i/2)===j?(i%2?10:-10):0)),cf=a(16,i=>a(4,j=>2*j+(i>>j&1))),rows=[];for(let x of [[0,0,0,0],[1,0,0,0],[1,1,-1,0]])rows.push({center:x,simplex:star(simplex,fac,x),cross_polytope:star(cross,cf,x)});return {prime:p,rows}
}
function walls(){
const m=x=>mod(x,3);function rank(M,n){M=M.map(r=>r.map(m));let k=0;for(let j=0;j<n&&k<M.length;j++){let l=M.findIndex((r,i)=>i>=k&&r[j]);if(l<0)continue;[M[k],M[l]]=[M[l],M[k]];let z=M[k][j];M[k]=M[k].map(v=>m(v*z));for(let i=k+1;i<M.length;i++){let c=M[i][j];M[i]=M[i].map((v,h)=>m(v-c*M[k][h]))}k++}return k}
let labels=[[1,0,0,0,0,1],[0,1,0,0,2,0],[1,1,0,0,2,1],[0,0,1,1,0,0]]; // Q nonsingular all four
A(labels.every(v=>m(v[0]*v[5]-v[1]*v[4]+v[2]*v[3])!==0),"selector");
function calc(L,pattern){let n=L*L,colors=a(n,i=>pattern(i%L,Math.floor(i/L))),edges=a(n,i=>a(2,d=>{let x=i%L,y=Math.floor(i/L),j=d===0?y*L+(x+1)%L:((y+1)%L)*L+x;return {i,j,w:d===0?[+(x===L-1),0]:[0,+(y===L-1)]}})).flat(),adj=a(n,()=>[]),def=0;for(let e of edges){if(colors[e.i]!==colors[e.j]){def++;continue}adj[e.i].push([e.j,e.w]);adj[e.j].push([e.i,e.w.map(x=>-x)])}
let seen=new Map(),cons=[],c=0;for(let i=0;i<n;i++)if(!seen.has(i)){c++;seen.set(i,[0,0]);let q=[i];for(let k=0;k<q.length;k++)for(let [j,w] of adj[q[k]]){let t=seen.get(q[k]).map((v,i)=>v+w[i]);if(!seen.has(j)){seen.set(j,t);q.push(j)}else{let z=t.map((v,i)=>v-seen.get(j)[i]);cons.push(z.flatMap(v=>labels[colors[i]].map(x=>v*x)))}}}let r=rank(cons,12),s=rank([...new Set(colors)].map(i=>labels[i]),6);return {L,components:c,defective_bonds:def,holonomy_constraint_rank:r,selector_span:s,holonomies:3**(12-r),matter_orbits_per_holonomy:3**(c-s),total_exponent:12-r+c-s}}
return {uniform:calc(4,()=>0),stripes:calc(4,x=>x<2?0:1),island:calc(4,(x,y)=>x===0&&y===0?1:0),checkerboard:calc(4,(x,y)=>(x+y)%2),three_dependent:calc(6,x=>Math.floor(x/2)),three_independent:calc(6,x=>[0,1,3][Math.floor(x/2)])}
}
return {status:"PASS",mirror:mirror(),regge:regge(),walls:walls()}
}
console.log(JSON.stringify(run(require("../data/toe_20261129_native_E6_spin10_pairing_bridge.json")),null,2));
