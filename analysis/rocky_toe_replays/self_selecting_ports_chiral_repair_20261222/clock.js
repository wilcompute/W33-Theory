console.log(JSON.stringify((()=>{
const E=[[0,1],[1,3],[0,2],[2,3]],mod=x=>(x%3+3)%3;
function G(x,f,q){const g=[q,0,0,0];g[x]-=q;E.forEach(([u,v],i)=>{g[u]+=f[i];g[v]-=f[i];});return g.every(x=>mod(x)===0);}
const step=(x,f,i,q,forward)=>{
 const [u,v]=E[i];if(x!==(forward?u:v))throw Error('edge');
 let a=f.slice();a[i]=mod(a[i]+(forward?-q:q));return [forward?v:u,a];
};
let states=0,edges=0,shift=0;
for(let q of [1,2])for(let x=0;x<4;x++)for(let k=0;k<81;k++){
 let f=Array.from({length:4},(_,i)=>Math.floor(k/3**i)%3);if(!G(x,f,q))continue;states++;
 for(let i=0;i<4;i++)if(E[i].includes(x)){
  const fwd=E[i][0]===x,[y,a]=step(x,f,i,q,fwd),[z,b]=step(y,a,i,q,!fwd);
  if(!G(y,a,q)||z!==x||String(b)!==String(f))throw Error('Gauss reversibility');edges++;
 }
 if(x===0){
 let a=step(...step(x,f,0,q,true),1,q,true)[1],b=step(...step(x,f,2,q,true),3,q,true)[1];
 if(!G(3,a,q)||!G(3,b,q)||b.some((z,i)=>mod(z-a[i])!==mod((i<2?1:-1)*q)))throw Error('circulation');
 shift++;
 }
}
// Exact unnormalized Mach-Zehnder Kraus M±=I±T and their outcome sum.
const add=([a,b],[c,d])=>[a+c,b+d];
const power=[[1,0],[0,1],[-1,-1]];
let rows=[];
for(let q of [1,2])for(let k=0;k<3;k++){
 let vis=power[mod(-q*k)],P=(2*vis[0]-vis[1]+2)/4,Y=(1+vis[1]*Math.sqrt(3)/2)/2;
 rows.push({q,k,visibilityEisenstein:vis,pPlus:P,pPlusY:Y});
}
if(power.reduce(add,[0,0]).some(x=>x!==0))throw Error('Fourier');
const dot=(x,y)=>x.reduce((s,a,i)=>s+a*y[i],0);
let mats=[];for(let sign of [-1,1])mats.push(Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=> +(i===j)+sign*+(i===mod(j+1)))));
for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(mats.reduce((s,A)=>s+dot(A[i],A[j]),0)!==4*+(i===j))throw Error('instrument completeness');
let scans=[];
for(let D of [0,.3,1,4])for(let K of [.1,.5,1,4]){
 const d=4*D-K,Q=Math.sqrt(d*d+8*K*K),energy=(d-Q)/2;
 const r=-energy/(Math.sqrt(2)*K),u=1/Math.sqrt(1+r*r),v=r*u;
 const direct=Math.sqrt(2)*u*v+v*v/2;
 const closed=(1+(9*K-4*D)/Q)/4;
 if(Math.abs(direct-closed)>1e-13)throw Error('ground state visibility');
 scans.push({D,K,energy,visibility:closed,pPlus:(1+closed)/2});
}
return {states,edges,shift,basisFieldPortProbability:0.5,rows,scans};
})(),null,2));
