function gravity(){
 const ck=(x,m)=>{if(!x)throw Error(m)},eta=[-1,1,1,1],pairs=[];for(let i=0;i<4;i++)for(let j=i;j<4;j++)pairs.push([i,j]);const p=101,mod=x=>(x%p+p)%p;
 const rank=A=>{let M=A.map(r=>r.map(mod)),r=0;for(let j=0;j<M[0].length;j++){let k=r;while(k<M.length&&!M[k][j])k++;if(k===M.length)continue;[M[k],M[r]]=[M[r],M[k]];let z=1;while(z*M[r][j]%p!==1)z++;for(let l=j;l<M[r].length;l++)M[r][l]=M[r][l]*z%p;for(let k=r+1;k<M.length;k++){let z=M[k][j];if(z)for(let l=j;l<M[k].length;l++)M[k][l]=mod(M[k][l]-z*M[r][l]);}r++;}return r;};
 function symbol(k){
  const q=k.reduce((s,x,i)=>s+eta[i]*x*x,0),ku=k.map((x,i)=>eta[i]*x),D=Array.from({length:4},(_,i)=>pairs.map(([a,b])=>k[a]*Number(b===i)+(a!==b?k[b]*Number(a===i):k[a]*Number(a===i))));
  function calc(h){
   const tr=h.reduce((s,r,i)=>s+eta[i]*r[i],0),v=h.map(r=>r.reduce((s,x,i)=>s+x*ku[i],0)),w=v.reduce((s,x,i)=>s+x*ku[i],0);
   // 2G, Fourier sign convention irrelevant.
   const G=h.map((r,i)=>r.map((x,j)=>k[i]*v[j]+k[j]*v[i]-q*x-k[i]*k[j]*tr-(i===j?eta[i]*(w-q*tr):0)));
   const R=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)for(let a=0;a<4;a++)for(let b=a+1;b<4;b++)R.push(k[i]*k[a]*h[j][b]+k[j]*k[b]*h[i][a]-k[i]*k[b]*h[j][a]-k[j]*k[a]*h[i][b]);
   ck(G.every((r,i)=>r.reduce((s,x,j)=>s+x*ku[j],0)===0),"Bianchi");
   return {G:pairs.map(([i,j])=>G[i][j]),R};
  }
  const mats=pairs.map(([a,b])=>calc(Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>Number(i===a&&j===b||i===b&&j===a)))));
  const g=mats.map(x=>x.G),r=mats.map(x=>x.R),gauge=D.length===4?rank(D):0;
  for(let a=0;a<4;a++){let h=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>k[i]*Number(j===a)+k[j]*Number(i===a)));let c=calc(h);ck([...c.G,...c.R].every(x=>!x),"gauge");}
  const rg=rank(g),rr=rank(r);return {k,norm:q,gaugeRank:gauge,curvatureRank:rr,einsteinRank:rg,vacuumPhysicalDimension:10-rg-gauge};
 }
 let rows=[];for(let t=-3;t<=3;t++)for(let x=-3;x<=3;x++)for(let y=-3;y<=3;y++)for(let z=-3;z<=3;z++){let k=[t,x,y,z];if(k.every(x=>!x))continue;let r=symbol(k);ck(r.gaugeRank===4&&r.curvatureRank===6&&r.einsteinRank===(r.norm===0?4:6),"rank "+k);rows.push(r);}
 let nullCount=rows.filter(x=>x.norm===0).length;
 // Centered symbol sin(k) has 2^4 zero points, half-edge symbol no zeros besides origin on momentum torus.
 const modes=[];for(let n of [8,16,32]){let center=0,half=0;for(let i=0;i<n;i++)if(Math.abs(Math.sin(2*Math.PI*i/n))<1e-12)center++;for(let i=0;i<n;i++)if(Math.abs(Math.sin(Math.PI*i/n))<1e-12)half++;modes.push({n,centeredZeroModes:center**4,halfEdgeZeroModes:half**4});}
 // Dispersion for standard leapfrog wave (TT component), c=1, time step a/sqrt3.
 const disp=[];for(let x of [.1,.5,1,2,Math.PI]){let dt=1/Math.sqrt(3),w=2/dt*Math.asin(dt*Math.sin(x/2));disp.push({ka:x,omegaA:w,phaseVelocity:w/x});}
 return {testedMomenta:rows.length,nullMomenta:nullCount,nonNullMomenta:rows.length-nullCount,examples:[symbol([1,0,0,0]),symbol([0,1,0,0]),symbol([1,0,0,1]),symbol([3,2,2,1])],zeroModes:modes,disp};
}
function fusion(){
 const ck=(x,m)=>{if(!x)throw Error(m)},phi=(1+Math.sqrt(5))/2,a=phi**-2,b=Math.sqrt(a*(1-a)),P=[[a,b],[b,1-a]],Z=[[1,0],[0,-1]],I=[[1,0],[0,1]],mul=(a,b)=>a.map(r=>b[0].map((_,i)=>r.reduce((s,x,j)=>s+x*b[j][i],0))),sub=(a,b)=>a.map((r,i)=>r.map((x,j)=>x-b[i][j])),norm=a=>Math.sqrt(a.flat().reduce((s,x)=>s+x*x,0)),U=I.map((r,i)=>r.map((x,j)=>2*P[i][j]-x)),twirl=Z.map((r,i)=>r.map((x,j)=>(x+mul(mul(U,Z),U)[i][j])/2));
 ck(norm(sub(mul(P,twirl),mul(twirl,P)))<1e-12,"twirl");
 // Three Fibonacci anyons total tau, adjacent projectors diag(1,0) and P. Twirl first project's conjugation on second loses off-diagonal.
 const D=[[1,0],[0,0]],V=[[1,0],[0,-1]],twP=P.map((r,i)=>r.map((x,j)=>(x+mul(mul(V,P),V)[i][j])/2));
 // Full common commutant of adjacent P and D scalar by offdiagonal b.
 const rows=[];
 for(let n=3;n<=12;n++){
  const words=Array.from({length:1<<n},(_,i)=>i),good=words.filter(x=>!(x&(x>>1))),set=new Set(good);
  let bad=0,inside=0;for(let x of good)for(let i=0;i<n;i++)if(set.has(x^1<<i))inside++;else bad++;
  const varying=Array.from({length:n},(_,i)=>new Set(good.map(x=>x>>i&1)).size===2).every(Boolean);ck(varying,"Z logical");
  rows.push({n,D:good.length,allowedFlipFraction:inside/(good.length*n),leakageFlipFraction:bad/(good.length*n),occupationSplitting:2});
 }
 // Exact two-level leakage penalty H=[[0,g],[g,Delta]]: leakage of low eigenstate.
 const penalties=[1,2,5,10,20,100].map(Delta=>({Delta,leakage:(1-Delta/Math.sqrt(Delta*Delta+4))/2,internalSplitting:2}));
 return {P,twirl,twirledNeighbor:twP,neighborDistortionFrobenius:norm(sub(P,twP)),occupationCommutatorFrobenius:norm(sub(mul(P,Z),mul(Z,P))),rows,penalties};
}
console.log(JSON.stringify({gravity:gravity(),fusion:fusion()},null,2));
