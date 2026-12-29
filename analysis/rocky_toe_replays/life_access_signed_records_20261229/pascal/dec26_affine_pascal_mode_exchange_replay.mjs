function replay(){
const n=7,N=21,M=63,r=3,mod=x=>(x%7+7)%7;
const range=n=>Array.from({length:n},(_,i)=>i);
const edge=(i,j)=>{let d=mod(j-i);return d<=3?[n*(d-1)+i,1]:[n*(6-d)+j,-1]};
const zeros=(n,m=n)=>range(n).map(()=>Array(m).fill(0));
const Y=zeros(n,N), F=zeros(N), G=range(r).map(()=>zeros(N));
for(const k of range(N)){let x=k%7,y=mod(x+1+Math.floor(k/7));Y[x][k]=-1;Y[y][k]=1;}
for(const a of range(N))for(const b of range(N)) F[a][b]=range(n).reduce((s,i)=>s+Y[i][a]*Y[i][b],0);
const tri=(X,verts)=>{
 const es=range(3).map(k=>edge(verts[k],verts[(k+1)%3]));
 for(const [a,s] of es)for(const [b,t] of es) X[a][b]+=s*t;
};
for(const i of range(n)){
  tri(F,[i,mod(i+1),mod(i+3)]);tri(F,[i,mod(i+2),mod(i+3)]);
  [1,2,4].forEach((s,j)=>tri(G[j],[i,mod(i+s),mod(i+2*s)]));
}
const dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0);
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(`${a} != ${b}`);};
const f=[1,1,-1], a=[[2,-1,0],[0,2,1],[-1,0,-2]];
const v=(c)=>range(N).map(k=>c[Math.floor(k/7)]);
const A=range(r).flatMap(()=>v(f));
const rows=a.map(x=>v(x.map((m,k)=>3*m-f[k])));
const B=rows.flat();
eq(dot(A,A),63);eq(dot(B,B),882);eq(dot(A,B),0);
eq(rows.map(x=>rows.map(y=>dot(x,y))),[[294,-147,-147],[-147,294,-147],[-147,-147,294]]);
const H=zeros(M);
for(let i=0;i<M;i++)for(let j=0;j<M;j++){
 const p=Math.floor(i/N), q=Math.floor(j/N), x=i%N,y=j%N;
 H[i][j]=(p===q?9*(F[x][y]+G[p][x][y]):0)+(x===y?15*(p===q?1:0)-5:0); // 9H_phys
}
const mat=z=>H.map(row=>dot(row,z));
eq(mat(A),A.map((x,i)=>57*x+3*B[i]));
eq(mat(B),B.map((x,i)=>42*A[i]+57*x));
for(const [scale,nl,nj,diag,off] of [[11,9,9,69,3],[1,1,1,0,0]]){
 const Q=zeros(M);
 for(let i=0;i<M;i++) for(let j=0;j<M;j++){
   const p=Math.floor(i/N),q=Math.floor(j/N),x=i%N,y=j%N;
   Q[i][j]=(p===q?scale*F[x][y]+nl*G[p][x][y]:0)+(x===y?nj*(3*(p===q?1:0)-1):0);
 }
 if(off){
   eq(Q.map(row=>dot(row,A)),A.map((x,i)=>diag*x+off*B[i]));
   eq(Q.map(row=>dot(row,B)),B.map((x,i)=>14*off*A[i]+diag*x));
 }else{
   eq(Q.map(row=>3*dot(row,A)),A.map((x,i)=>19*x+B[i]));
   eq(Q.map(row=>3*dot(row,B)),B.map((x,i)=>14*A[i]+23*x));
 }
}
let checked=0;
for(const m of range(6).map(i=>i+1))for(const b of range(n)){
 const orbit=[1,2,4].map(s=>[1,2,4].findIndex(t=>mod(m*s)===t||mod(m*s)===7-t));
 const P=range(M).map(i=>{
  const k=i%N, p=Math.floor(i/N), x=k%7, y=mod(x+1+Math.floor(k/7));
  const [ell,sign]=edge(mod(m*x+b),mod(m*y+b)); return [N*orbit[p]+ell,sign];
 });
 for(const i of range(M))for(const j of range(M)){
  const [pi,s]=P[i],[pj,t]=P[j];eq(H[pi][pj],s*t*H[i][j]);checked++;
 }
}
const g=Math.sqrt(14)/3,E=19/3,k=61*g/11-E,t=Math.PI*Math.sqrt(11/(2*g));
 if(!(k>0)||Math.abs(t*Math.sqrt(k+E+g)/Math.PI-6)>1e-12||Math.abs(t*Math.sqrt(k+E-g)/Math.PI-5)>1e-12)throw Error("oscillator benchmark");
 return {mechanicalBias:k,mechanicalTime:t,matrixSize:M,affineMaps:42,integerCovarianceChecks:checked,edgePhysicalTransferTime:3*Math.PI/(2*Math.sqrt(14)),exactPmaxAtUnitEqualRates:"7/9",exactResonantEqualRates:"9/11",schmidtWeights:[0.5,0.5,0]};
}
console.log(JSON.stringify(replay(),null,2));

