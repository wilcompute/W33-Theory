"use strict";
const T={"parent_X":[2896,1440,2692,1992,1601,3970],"parent_Z":[89,174,314,543,1067,2070]};
function verify(T){
const ck=(x,m)=>{if(!x)throw Error(m)},pop=x=>{let n=0;while(x){x&=x-1;n++}return n},sum=a=>a.reduce((s,x)=>s+x,0);
const S=[...T.parent_X.map(x=>[x,0]),...T.parent_Z.map(z=>[0,z])],m=12,D=4096,n=48,edges=[];
for(let i=0;i<m;i++){edges.push([i,(i+1)%m,0,0]);const [x,z]=S[i],f=Array.from({length:6},(_,j)=>[x&(3<<(2*j)),z&(3<<(2*j))]).filter(([a,b])=>a||b);ck(f.length===4,"local");let vertices=[i,m+3*i,m+3*i+1,m+3*i+2];for(let j=0;j<4;j++)edges.push([vertices[j],vertices[(j+1)%4],...f[j]])}
const signedDegree=new Int16Array(n*D);let transitions=0,windings=0;
for(let [u,v,x,z] of edges)for(let a=0;a<D;a++){let b=a^x,w=pop(a&z)%2?-1:1;ck((b^x)===a&&w===(pop(b&z)%2?-1:1),"hermitian");signedDegree[u*D+a]+=w;signedDegree[v*D+b]+=w;transitions++}
for(let i=0;i<m;i++)for(let a=0;a<D;a++){let b=a,sg=1;for(let [u,v,x,z] of edges.slice(5*i+1,5*i+5)){sg*=pop(b&z)%2?-1:1;b^=x}ck(b===(a^S[i][0])&&sg===(pop(a&S[i][1])%2?-1:1),"winding");windings++}
let degreeHist={};for(let s of signedDegree)degreeHist[s]=(degreeHist[s]||0)+1;
const native={clockDataVertices:n*D,matchedBlockEdges:transitions,triangleCarriers:3*n*D,intercellExchangeEdges:3*transitions,triangleExchangeEdges:3*n*D,windings,degreeHist,clockEdges:edges};
const gauss=[];
for(let p of [31,61,127,251,509,1021]){let delta=Math.sqrt(2*Math.PI/p),J=(p-1)/2,x=Array.from({length:p},(_,j)=>(j-J)*delta),modes=[x.map(y=>Math.exp(-y*y/2)/Math.PI**.25)];
 modes.push(x.map((y,j)=>Math.sqrt(2)*y*modes[0][j]));for(let k=1;k<6;k++)modes.push(x.map((y,j)=>Math.sqrt(2/(k+1))*y*modes[k][j]-Math.sqrt(k/(k+1))*modes[k-1][j]));
 modes=modes.map(a=>{let norm=Math.sqrt(sum(a.map(x=>x*x)));return a.map(x=>x/norm)});
 let gram=0;for(let i=0;i<7;i++)for(let j=0;j<7;j++)gram=Math.max(gram,Math.abs(sum(modes[i].map((x,k)=>x*modes[j][k]))-+(i===j)));
 const residual=modes.map((a,k)=>Math.sqrt(sum(a.map((v,j)=>{let H=(4*v-a[(j+1)%p]-a[(j+p-1)%p]-2*Math.cos(delta*x[j])*v)/(2*delta*delta);return (H-(k+.5)*v)**2}))));
 let psi=modes[0],overlap={};for(let k of [.5,1,2]){let re=0,im=0;for(let j=0;j<p;j++){let phase=k*delta*x[j]+k*delta*delta/2;re+=psi[j]*psi[(j+1)%p]*Math.cos(phase);im+=psi[j]*psi[(j+1)%p]*Math.sin(phase)}overlap[k]=Math.hypot(re,im)}
 gauss.push({p,gramResidual:gram,residual,realChirpShiftOverlap:overlap});
}
const casimir=[];
function spec(L,s){let arr=L.map((l,i)=>Array.from({length:l},(_,j)=>4*Math.sin(Math.PI*(j+((s>>i)&1)/2)/l)**2));let val=0;for(let a of arr[0])for(let b of arr[1])for(let c of arr[2])val+=Math.sqrt(a+b+c);return val/(L[0]*L[1]*L[2])}
for(let W of [2,4,6,8,12,16]){let cube=[2*W,2*W,2*W],thin=[W,W,8*W];let c=Array.from({length:8},(_,s)=>spec(cube,s)),t=Array.from({length:8},(_,s)=>spec(thin,s)),best=a=>a.indexOf(Math.max(...a));ck(c.slice(1).every(x=>x>c[0])&&t.slice(1).every(x=>x>t[0]),"fermion twist");
 const Nb=28,Nf=96,periodic=(Nb-Nf)*(t[0]-c[0])/2,annealed=(Nb*(t[0]-c[0])-Nf*(Math.max(...t)-Math.max(...c)))/2;
 casimir.push({W,cube:c,thin:t,cubeMinFermionSector:best(c),thinMinFermionSector:best(t),periodicDelta:periodic,annealedDelta:annealed,periodicScaled:periodic*W**4,annealedScaled:annealed*W**4});
}
const uv=[];
for(let N of [3,4,5,6,7,8,9]){let diag=Array(N).fill(1);diag[N-1]=1-N;let weights=[];for(let i=0;i<N;i++)for(let j=i;j<N;j++)weights.push(diag[i]+diag[j]);let A=sum(weights.map(x=>x**3))/sum(diag.map(x=>x**3)),T=sum(weights.map(x=>x*x))/sum(diag.map(x=>x*x))/2;ck(A===N+4&&T===(N+2)/2,"index");uv.push({N,A,T})}
const su5={familyAnomaly:27-3*9,E6b0:44-2/3*(5*3),SU5b0Fermions:55/3-2/3*(27/2+3*7/2),SU5b0TwoScalarFundamentals:55/3-2/3*(27/2+3*7/2)-1/3,lowSU3anomaly:27-3*7-6,lowSU3b0:11-2/3*(27/2+3*5/2+6/2)};
ck(su5.familyAnomaly===0&&su5.lowSU3anomaly===0,"anomaly match");
return {native,gauss,casimir,uv,su5};
}
console.log(JSON.stringify(verify(T),null,2));
