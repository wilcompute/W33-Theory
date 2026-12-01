"use strict";
function run(){
const a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),sum=x=>x.reduce((s,v)=>s+v,0),dot=(x,y)=>sum(x.map((v,i)=>v*y[i])),A=(x,s)=>{if(!x)throw Error(s)},add=(x,y)=>x.map((v,i)=>v+y[i]),sub=(x,y)=>x.map((v,i)=>v-y[i]),sc=(x,t)=>x.map(v=>v*t),eta=(x,y)=>dot(x,y)-2*x[0]*y[0],mat=(n,k,f)=>a(n,i=>a(k,j=>f(i,j))),mv=(M,x)=>M.map(r=>dot(r,x)),cross=(x,y)=>[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]];
function inv(M){let c=M.map((r,i)=>cross(M[(i+1)%3],M[(i+2)%3])),d=dot(M[0],c[0]);A(Math.abs(d)>1e-8,"inverse");return mat(3,3,(i,j)=>c[j][i]/d)}
let rows=[];
for(let n of [6,12,24,48]){
let h=2*Math.PI/n,sites=n**3,grid=a(sites,i=>a(3,j=>Math.floor(i/n**j)%n)),idx=v=>sum(v.map((x,i)=>((x%n+n)%n)*n**i)),fcc=[[0,1,1],[1,0,1],[1,1,0]],X=grid.map(v=>{let [x,y,z]=sc(v,h),r=mv(fcc,[x+.07*Math.sin(y+z),y+.06*Math.sin(x-z),z+.05*Math.cos(x+y)]);return [.12*Math.sin(x+y)+.08*Math.cos(y-z),...r]}),N=grid.map(v=>{let [x,y,z]=sc(v,h);return 1+.2*Math.cos(x)+.1*Math.sin(y+z)}),M=grid.map(v=>{let [x,y,z]=sc(v,h);return .8+.25*Math.sin(x-z)-.12*Math.cos(y)}),xi=grid.map(v=>{let [x,y,z]=sc(v,h);return [.3*Math.cos(y),.2*Math.sin(z),.15*Math.cos(x+y)]}),zeta=grid.map(v=>{let [x,y,z]=sc(v,h);return [.2*Math.sin(z),.1*Math.cos(x-z),.25*Math.sin(y)]});
let neigh=grid.map(v=>a(3,j=>[-1,1].map(s=>idx(v.map((x,k)=>x+(k===j?s:0))))));
function D(Y,wind=false){return a(sites,i=>a(3,j=>{let [lo,hi]=neigh[i][j],v=sub(Y[hi],Y[lo]);if(wind&&(grid[i][j]===0||grid[i][j]===n-1))v=add(v,[0,...sc(fcc.map(r=>r[j]),2*Math.PI)]);return sc(v,1/(2*h))}))}
function geometry(Y){let e=D(Y,true);return e.map(es=>{let g=mat(3,3,(i,j)=>eta(es[i],es[j])),gi=inv(g),sp=es.map(v=>v.slice(1)),v=mv(inv(sp),es.map(x=>x[0])),s=1/Math.sqrt(1-dot(v,v)),normal=[s,...sc(v,s)];A(Number.isFinite(s)&&es.every(x=>Math.abs(eta(x,normal))<1e-10),"normal");return {es,gi,normal}})}
let geom=geometry(X),lin=(es,c)=>es.reduce((s,v,i)=>add(s,sc(v,c[i])),[0,0,0,0]),field=(g,P,t)=>g.map((q,i)=>t==="H"?sc(q.normal,P[i]):lin(q.es,P[i])),HN=field(geom,N,"H"),HM=field(geom,M,"H"),DX=field(geom,xi,"D"),DZ=field(geom,zeta,"D"),dHN=D(HN),dHM=D(HM),dDX=D(DX),dDZ=D(DZ),gradN=D(N.map(x=>[x])),gradM=D(M.map(x=>[x])),dxi=D(xi),dzeta=D(zeta);
let errors=[0,0,0],normalLeak=[0,0],fdError=0,maxMetric=0,exact=[];
for(let i=0;i<sites;i++){let {es,gi,normal}=geom[i],dn=v=>lin(es,mv(gi,v.map(x=>-eta(normal,x)))),hh=sub(sc(dn(dHN[i]),M[i]),sc(dn(dHM[i]),N[i])),dd=sub(lin(dDX[i],zeta[i]),lin(dDZ[i],xi[i])),dh=sub(sc(dn(dDX[i]),M[i]),lin(dHM[i],xi[i])),hh0=lin(es,mv(gi,a(3,j=>M[i]*gradN[i][j][0]-N[i]*gradM[i][j][0]))),dd0=lin(es,sub(lin(dxi[i],zeta[i]),lin(dzeta[i],xi[i]))),dh0=sc(normal,-dot(xi[i],gradM[i].map(x=>x[0])));for(let [j,v,w] of [[0,hh,hh0],[1,dd,dd0],[2,dh,dh0]])errors[j]=Math.max(errors[j],Math.hypot(...sub(v,w)));normalLeak[0]=Math.max(normalLeak[0],Math.abs(eta(normal,hh)));normalLeak[1]=Math.max(normalLeak[1],Math.abs(eta(normal,dd)));exact.push(hh)}
// Independent finite derivative check only at smaller grids
if(n<=12){let eps=1e-6,pert=(u,s)=>geometry(X.map((x,i)=>add(x,sc(u[i],s*eps)))),mplus=field(pert(HN,1),M,"H"),mminus=field(pert(HN,-1),M,"H"),nplus=field(pert(HM,1),N,"H"),nminus=field(pert(HM,-1),N,"H");for(let i=0;i<sites;i++)fdError=Math.max(fdError,Math.hypot(...sub(exact[i],sc(sub(sub(mplus[i],mminus[i]),sub(nplus[i],nminus[i])),1/(2*eps)))))}
A(normalLeak[0]<1e-10&&fdError<1e-7,"bracket");rows.push({n,sites,spacing:h,HH:errors[0],DD:errors[1],DH:errors[2],HH_normal:normalLeak[0],DD_normal:normalLeak[1],finite_difference: n<=12?fdError:null})}
return {status:"PASS",rows,order:rows.slice(1).map((x,i)=>[Math.log2(rows[i].HH/x.HH),Math.log2(rows[i].DD/x.DD),Math.log2(rows[i].DH/x.DH)])}
}
console.log(JSON.stringify(run(),null,2));
