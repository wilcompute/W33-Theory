"use strict";
function run(){
const a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),sum=x=>x.reduce((s,v)=>s+v,0),dot=(x,y)=>sum(x.map((v,i)=>v*y[i])),A=(x,s)=>{if(!x)throw Error(s)},m=(x,p=3)=>(x%p+p)%p,mat=(n,k,f)=>a(n,i=>a(k,j=>f(i,j))),mm=(x,y)=>mat(x.length,y[0].length,(i,j)=>dot(x[i],y.map(r=>r[j]))),tr=x=>x[0].map((_,j)=>x.map(r=>r[j])),key=x=>x.join(",");
function rotor(){
function lowest(J,L,shift=0){let d=a(L+1,l=>2*l*(l+8)-(l===L?shift:0)),off=a(L,l=>J*Math.sqrt((l+1)*(l+8)/((2*l+8)*(2*l+10))));let lo=-J-1-shift,hi=0;for(let it=0;it<90;it++){let x=(lo+hi)/2,p=d[0]-x,neg=p<=0?1:0;for(let i=1;i<=L;i++){if(Math.abs(p)<1e-15)p=p<0?-1e-15:1e-15;p=d[i]-x-off[i-1]**2/p;if(p<=0)neg++}if(neg)hi=x;else lo=x}return (lo+hi)/2}
let rows=[];for(let J of [0,.1,.5,1,2,4,8,16,32,64]){let L=24,t=2*(L+1)*(L+9)-J,alpha=(L+1)*(L+8)/((2*L+8)*(2*L+10)),up=lowest(J,L),low=lowest(J,L,J*J*alpha/t),prev=lowest(J,12);A(low<=up+1e-10&&up<=prev+1e-10,"variational");rows.push({J,ground_lower:low,ground_upper:up,cutoff12:prev,gap_lower_minmax:Math.max(0,9-J-up),vector_first_order:9-J/10})}
return {cutoff:24,rows,small_J_ground_coefficient:-1/180,one_particle_hopping_coefficient:1/10,scope:"Two-rotor invariant singlet Jacobi problem, uniform small-J phase by product-state perturbation theorem."}}
function selectors(){
let V=a(729,i=>a(6,j=>Math.floor(i/3**j)%3)),P=V.filter(v=>v.find(Boolean)===1),Q=v=>m(v[0]*v[5]-v[1]*v[4]+v[2]*v[3]),B=(u,v)=>m(Q(u.map((x,i)=>m(x+v[i])))-Q(u)-Q(v)),S=P.filter(v=>Q(v)),canon=v=>v.map(x=>m(x*(v.find(Boolean)||1))),pkey=x=>key(x),hist=[{234:1},{},{}],planes=new Map();
for(let u of P){let z=S.filter(v=>!B(u,v)).length;hist[1][z]=(hist[1][z]||0)+1}
for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){let u=P[i],v=P[j],w=[u,v,canon(u.map((x,k)=>m(x+v[k]))),canon(u.map((x,k)=>m(x-v[k])))],k=w.map(pkey).sort().join(";");if(!planes.has(k))planes.set(k,[u,v])}
A(planes.size===11011,"planes");
for(let [u,v] of planes.values()){let z=S.filter(w=>!B(u,w)&&!B(v,w)).length;hist[2][z]=(hist[2][z]||0)+1}
let pairs={};for(let r=0;r<=2;r++)for(let [k,v] of Object.entries(hist[r]))pairs[k]=(pairs[k]||0)+v*[1,8,48][r];
A(sum(Object.values(pairs))===729**2,"pair count");let ground=sum(Object.entries(pairs).map(([k,v])=>Number(k)*v));A(ground===234*3**10,"ground");
let map=v=>v.map((x,i)=>i>=3?m(-x):x);A(P.every(v=>Q(map(v))===m(-Q(v))),"similitude");
return {selectors:S.length,norm_classes:[1,2].map(q=>S.filter(v=>Q(v)===q).length),span_hist:hist,holonomy_pair_ground_hist:pairs,total_ground_dimension:ground,scope:"Unpinned flat-sector degeneracy; symmetry equalizes trivial-holonomy selector energies; finite-volume tunneling not thermodynamic order."}}
function fcc(){
let b=[];for(let z=0;z<3;z++)for(let s of [-1,1])for(let t of [-1,1]){let j=0;b.push(a(3,i=>i===z?0:[s,t][j++]))}
let faces=[];for(let s of [-1,1])for(let t of [-1,1])for(let u of [-1,1]){let v=[s,t,u],ids=a(12,i=>i).filter(i=>dot(b[i],v)===2);A(ids.length===3,"triangle");faces.push([ids,1])}
for(let i=0;i<3;i++)for(let s of [-1,1]){let ids=a(12,j=>j).filter(j=>b[j][i]===s),x=ids[0],opp=ids.find(j=>j!==x&&dot(b[x],b[j])===0),others=ids.filter(j=>j!==x&&j!==opp);A(ids.length===4&&opp!==undefined,"square");let [y,z]=others;for(let v of [[x,y,opp],[x,z,opp],[y,x,z],[y,opp,z]])faces.push([v,.5])}
let det=M=>M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]),adj=M=>mat(3,3,(i,j)=>M[(j+1)%3][(i+1)%3]*M[(j+2)%3][(i+2)%3]-M[(j+1)%3][(i+2)%3]*M[(j+2)%3][(i+1)%3]),p=1009,inv=x=>{x=m(x,p);A(x,"inverse");let y=1;for(let e=p-2;e;e>>=1){if(e&1)y=m(y*x,p);x=m(x*x,p)}return y};
function stiffness(x,scale,modular){let P=b.map(v=>v.map(z=>z*scale)).concat([x]),K=mat(13,13,()=>0),f=z=>modular?m(z,p):z;for(let [ids,w] of faces){let t=[12,...ids],M=mat(3,3,(i,j)=>P[t[j+1]][i]-P[t[0]][i]),D=det(M),N=adj(M),g=[a(3,i=>-sum(N.map(r=>r[i]))),...N],c=modular?m((w===1?1:inv(2))*inv(6)*inv(Math.abs(D))*inv(scale),p):w/(6*Math.abs(D)*scale);for(let i=0;i<4;i++)for(let j=0;j<4;j++)K[t[i]][t[j]]=f(K[t[i]][t[j]]+f(c*dot(g[i],g[j])))}return mat(12,12,(i,j)=>f(K[i][j]-f(K[i][12]*K[12][j])* (modular?inv(K[12][12]):1/K[12][12])))}
function rank(M){M=M.map(r=>r.map(v=>m(v,p)));let k=0;for(let j=0;j<M[0].length&&k<M.length;j++){let l=M.findIndex((r,i)=>i>=k&&r[j]);if(l<0)continue;[M[l],M[k]]=[M[k],M[l]];let u=inv(M[k][j]);M[k]=M[k].map(v=>m(v*u,p));for(let i=k+1;i<M.length;i++){let t=M[i][j];M[i]=M[i].map((v,j)=>m(v-t*M[k][j],p))}k++}return k}
let pol=b.map(([x,y,z])=>[1,x,y,z,x*x-y*y,y*y-z*z,x*y,x*z,y*z,x*(y*y-z*z),y*(z*z-x*x),z*(x*x-y*y)]);A(rank(pol)===12,"polynomial basis");
let base=stiffness([0,0,0],10,true),real=stiffness([0,0,0],10,false),rows=[];for(let x of [[1,2,0],[1,2,3],[2,-1,3],[1,0,0]]){let X=stiffness(x,10,true),D=mat(12,12,(i,j)=>m(X[i][j]-base[i][j],p)),Y=stiffness(x,10,false),res=mat(12,12,(i,j)=>Y[i][j]-real[i][j]);A(mm(D,pol.map(v=>v.slice(0,4))).every(r=>r.every(v=>m(v,p)===0)),"affine annihilation");rows.push({x:x.map(v=>v/10),exact_rank_mod1009:rank(D),max_difference:Math.max(...res.flat().map(Math.abs))})}
return {boundary_vertices:b,triangular_terms:faces.length,nonaffine_modes:8,polynomial_basis_rank:12,rows}}
function fano(){
let supportPairs=[[85,170],[153,102],[51,204],[240,15],[165,90],[105,150],[195,60]],roots=a(16,i=>a(8,j=>j===Math.floor(i/2)?2*(i%2?-1:1):0)),sectors=[roots];for(let pair of supportPairs){let r=[];for(let w of pair){let ids=a(8,i=>i).filter(i=>w>>i&1);for(let s=0;s<16;s++)r.push(a(8,j=>ids.includes(j)?(s>>ids.indexOf(j)&1?-1:1):0))}sectors.push(r)}
let ix=new Map();sectors.forEach((rs,c)=>rs.forEach(r=>ix.set(key(r),c)));A(ix.size===240,"roots");let table=mat(8,8,()=>0),opposites=mat(8,8,()=>0);for(let i=0;i<8;i++)for(let j=0;j<8;j++)for(let x of sectors[i])for(let y of sectors[j]){let z=x.map((v,k)=>v+y[k]);if(ix.has(key(z))){A(ix.get(key(z))===(i^j),"grading");table[i][j]++}if(z.every(v=>!v))opposites[i][j]++}
let lines=[];for(let i=1;i<8;i++)for(let j=i+1;j<8;j++)if((i^j)>j)lines.push([i,j,i^j]);A(lines.length===7,"Fano");
return {supportPairs,root_sum_counts:table,opposite_root_counts:opposites,Fano_lines:lines,subalgebra_dimensions:{fixed:24,one_sector:56,line:120,full:248}}}
return {status:"PASS",rotor:rotor(),selectors:selectors(),fcc:fcc(),fano:fano()}
}
console.log(JSON.stringify(run(),null,2));
