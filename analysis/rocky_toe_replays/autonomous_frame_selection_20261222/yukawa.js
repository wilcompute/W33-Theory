console.log(JSON.stringify((()=>{
const p=1009,N=10, mod=x=>((x%p)+p)%p;function pow(a,n){let y=1;while(n){if(n&1)y=mod(y*a);a=mod(a*a);n>>=1}return y}const rat=(a,b)=>mod(a*pow(b,p-2));
const z=()=>Array.from({length:N},()=>Array(N).fill(0)), add=(...q)=>q[0].map((r,i)=>r.map((_,j)=>mod(q.reduce((v,x)=>v+x[i][j],0)))), sc=(c,A)=>A.map(r=>r.map(x=>mod(c*x))), mul=(A,B)=>A.map((r,i)=>r.map((_,j)=>mod(r.reduce((v,x,k)=>v+x*B[k][j],0)))), diag=d=>d.map((d,i)=>Array.from({length:N},(_,j)=>i===j?mod(d):0)), tr0=A=>add(A,diag(Array(N).fill(-rat(A.reduce((s,r,i)=>s+r[i],0),N)))), norm=A=>A.flat().reduce((s,x)=>s+((x>p/2)?x-p:x)**2,0);
const S=diag([8,8,8,8,8,8,-12,-12,-12,-12]),A=z(),mA=mod(-8),mS=rat(161,40);for(let k=0;k<6;k+=2){A[k][k+1]=1;A[k+1][k]=p-1;}
if(norm(add(sc(mA,A),sc(rat(1,2),add(mul(A,S),mul(S,A))))) || norm(add(sc(mS,S),tr0(add(sc(rat(1,2),mul(A,A)),mul(S,S)))) ))throw Error("F not zero");
const b=[];for(let i=0;i<N;i++)for(let j=i+1;j<N;j++){const X=z(),Y=z();X[i][j]=1;X[j][i]=p-1;Y[i][j]=Y[j][i]=1;b.push([X,z()],[z(),Y]);}for(let i=0;i<N-1;i++){const Y=z();Y[i][i]=1;Y[N-1][N-1]=p-1;b.push([z(),Y]);}
const H=b.map(([X,Y])=>[...add(sc(mA,X),sc(rat(1,2),add(mul(S,X),mul(X,S),mul(A,Y),mul(Y,A)))).flat(),...add(sc(mS,Y),tr0(add(sc(rat(1,2),add(mul(A,X),mul(X,A))),mul(S,Y),mul(Y,S)))).flat()]);
let rank=0;for(let j=0;j<200;j++){let k=H.findIndex((r,i)=>i>=rank&&r[j]);if(k<0)continue;[H[k],H[rank]]=[H[rank],H[k]];const q=pow(H[rank][j],p-2);for(let i=rank+1;i<H.length;i++){const c=mod(H[i][j]*q);for(let l=j;l<200;l++)H[i][l]=mod(H[i][l]-c*H[rank][l]);}rank++;}
if(rank!==69)throw Error("rank");const d=[-4,3,0,1,-2,4,-1,2],q=[1,-1,-3,3,-2,2,0,0],psi=[1,1,1,1,-2,-2,-2,4],L=d.map((x,i)=>[1,q[i],psi[i],x,x*x,x*x*x].map(mod));let r=0;
for(let j=0;j<6;j++){const t=L.findIndex((row,i)=>i>=r&&row[j]);if(t<0)continue;[L[t],L[r]]=[L[r],L[t]];const inv=pow(L[r][j],p-2);for(let i=r+1;i<L.length;i++){const c=mod(L[i][j]*inv);L[i]=L[i].map((x,k)=>mod(x-c*L[r][k]));}r++;}
if(r!==6)throw Error("trace-only stationarity rank");return {traceStationarityRank:r,rank,kernel:99-rank,vectorRatio:2/Math.sqrt(401),fitRatio:.1};
})(),null,2));