function run(){
const sum=a=>a.reduce((s,x)=>s+x,0),mod=x=>(x%3+3)%3,ids=n=>Array.from({length:n},(_,i)=>i),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),assert=(v,m)=>{if(!v)throw Error(m)},tup=n=>Array.from({length:3**n},(_,i)=>ids(n).map(j=>Math.floor(i/3**j)%3)),id=x=>sum(x.map((v,i)=>v*3**i));
// Causal propagation on oscillator chain, canonical retarded mixed commutator.
const M=4096,ks=ids(M).map(i=>2*Math.PI*i/M),dist=ids(61),times=[1,2,4,8,16,24,32,40];
function bessel(n,z){return sum(ks.map(k=>Math.cos(n*k-z*Math.sin(k))))/M}
const responses=times.map(t=>{let a=dist.map(r=>sum(ks.map(k=>Math.cos(k*r)*Math.cos(2*t*Math.sin(k/2))))/M),res=Math.max(...a.map((v,r)=>Math.abs(v-bessel(2*r,2*t))));assert(res<1e-12,"Bessel identity");return {t,values:a,maximum_outside_1_5_cone:Math.max(...a.slice(Math.ceil(1.5*t)).map(Math.abs)),max_index:a.map(Math.abs).indexOf(Math.max(...a.map(Math.abs))),identity_residual:res}});
// Same graph spectrum and diagonal response but different geometry. Both strongly regular (16,6,2,2).
const rook=ids(16).map(i=>ids(16).map(j=>+(i!==j&&(i%4===j%4||Math.floor(i/4)===Math.floor(j/4)))));
const shr=ids(16).map(i=>ids(16).map(j=>{let a=((j%4-i%4)%4+4)%4,b=((Math.floor(j/4)-Math.floor(i/4))%4+4)%4;return +[[1,0],[3,0],[0,1],[0,3],[1,1],[3,3]].some(x=>x[0]===a&&x[1]===b)}));
function test(A){assert(A.every(r=>sum(r)===6)&&A.every((r,i)=>A.every((s,j)=>dot(r,s)===(i===j?6:2))),"SRG");let n=0;for(let a=0;a<16;a++)for(let b=a+1;b<16;b++)for(let c=b+1;c<16;c++)for(let d=c+1;d<16;d++)if(A[a][b]&&A[a][c]&&A[a][d]&&A[b][c]&&A[b][d]&&A[c][d])n++;return n}
const cliques=[test(rook),test(shr)];
// L=6I-A, eigenvalues 0,4,8. Interpolate cos(t sqrt(L))=aI+bA+cJ.
const iso=[.1,.5,1,2,4].map(t=>{let f4=Math.cos(2*t),f8=Math.cos(Math.sqrt(8)*t),a=(f4+f8)/2,b=(f4-f8)/4,c=(1-a-6*b)/16;return {t,diagonal:a+c,adjacent:b+c,nonadjacent:c,offdiag_01_rook:b*rook[0][1]+c,offdiag_02_rook:b*rook[0][2]+c,offdiag_02_shr:b*shr[0][2]+c,frobenius_difference:Math.abs(b)*Math.sqrt(sum(rook.flatMap((r,i)=>r.map((v,j)=>(v-shr[i][j])**2))))}});
// Discrete retarded matrix reconstructs labeled adjacency: first t^2 derivative is -L. Also compare continuum finite difference errors.
const continuum=[];for(const a of [1,.5,.25,.125,.0625]){let k=.7,w=2/a*Math.sin(k*a/2);continuum.push({a,k,omega:w,relative_error:Math.abs(w/k-1),group_velocity:Math.cos(k*a/2)})}
// Dynamical 2-2 flip with mobile matter; common edge order 01,12,23,03, then diagonal.
const edges=[[[0,1],[1,2],[2,3],[0,3],[0,2]],[[0,1],[1,2],[2,3],[0,3],[1,3]]],faces=[[[1,1,0,0,-1],[0,0,1,-1,1]],[[1,0,0,-1,1],[0,1,1,0,-1]]],states=tup(5),D=states.length,N=2*D;
const charge=(b,x)=>{let q=Array(4).fill(0);edges[b].forEach(([i,j],k)=>{q[i]=mod(q[i]-x[k]);q[j]=mod(q[j]+x[k])});return q};
const forward=x=>[mod(x[0]+x[4]),x[1],mod(x[2]-x[4]),x[3],x[4]],backward=x=>[mod(x[0]-x[4]),x[1],mod(x[2]+x[4]),x[3],x[4]];
for(const x of states){assert(charge(0,x).join()===charge(1,forward(x)).join()&&id(backward(forward(x)))===id(x),"gauge intertwiner")}
const graphMove=Int32Array.from(ids(N).map(i=>i<D?D+id(forward(states[i])):id(backward(states[i-D]))));
const adj=[];for(let k=0;k<7;k++)for(let s of [1,2])adj.push(Int32Array.from(ids(N).map(i=>{let b=+(i>=D),x=states[i%D],v=k<2?faces[b][k]:ids(5).map(j=>+(j===k-2));return b*D+id(x.map((z,j)=>mod(z+s*v[j])))})));
const charges=ids(N).map(i=>charge(+(i>=D),states[i%D]).filter(Boolean).length),cos=[2,-1,-1],rows=[];
for(const U of [.1,1,3])for(const J of [.02,.3])for(const gamma of [.01,.1,1]){let K=1,m=1,bias=.2,weights=[1,1.25,.75,1,1],di=ids(N).map(i=>m*charges[i]-U*sum(states[i%D].map((v,k)=>weights[k]*cos[v]))+(i>=D?bias:0)),shift=Math.max(...di)+4*K+10*J+gamma+1,x=Float64Array.from(ids(N).map(()=>1/Math.sqrt(N))),y=new Float64Array(N),res=1,E=0,it=0;
const apply=()=>{for(let i=0;i<N;i++){let v=di[i]*x[i]-gamma*x[graphMove[i]];for(let k=0;k<7;k++)v-=(k<2?K:J)*(x[adj[2*k][i]]+x[adj[2*k+1][i]]);y[i]=v}};
for(;it<14000;it++){apply();E=dot(x,y);res=Math.sqrt(sum(y.map((v,i)=>(v-E*x[i])**2)));if(res<2e-10)break;for(let i=0;i<N;i++)y[i]=shift*x[i]-y[i];let norm=Math.sqrt(dot(y,y));for(let i=0;i<N;i++)y[i]/=norm;[x,y]=[y,x]}
apply();E=dot(x,y);res=Math.sqrt(sum(y.map((v,i)=>(v-E*x[i])**2)));let p=sum(x.slice(D).map(v=>v*v)),coh=sum(x.map((v,i)=>v*x[graphMove[i]])),chargeDensity=dot(x.map(v=>v*v),charges)/4,plaquette=sum(adj.slice(0,4).filter((_,i)=>i%2===0).map(a=>sum(x.map((v,i)=>v*x[a[i]]))))/2;rows.push({U,J,gamma,geometry_B_probability:p,geometry_coherence:coh,charge_density:chargeDensity,plaquette,E,residual:res,iterations:it})}
return {causal:{responses,isospectral:{clique_counts:cliques,laplacian_spectrum:[[0,1],[4,6],[8,9]],responses:iso},continuum},dynamic:{dimension:N,geometry_branch_dim:D,verified_charge_preserving_maps:D,rows}};
}
console.log(JSON.stringify(run(),null,2));
