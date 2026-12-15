const assert=(b,m)=>{if(!b)throw Error(m)},dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),mod=(x,n)=>(x%n+n)%n;
function transport(){
 const rows=[],bounds=[];
 for(const [v,k,r,s,mu] of [[40,12,2,-4,4],[45,12,3,-3,3]]){
  function T(E,g,adj){
   const p=(i,j)=>i===0?1/v:i===1?(j-s*+(j===2)-(k-s)/v)/(r-s):0;
   const d=[1/v,(-s-(k-s)/v)/(r-s),1-1/v-(-s-(k-s)/v)/(r-s)];
   const o=[1/v,(adj-(k-s)/v)/(r-s),-1/v-(adj-(k-s)/v)/(r-s)];
   const lam=[k,r,s],gp=d.reduce((z,x,i)=>z+(x+o[i])/(E-lam[i]),0),gm=d.reduce((z,x,i)=>z+(x-o[i])/(E-lam[i]),0);
   return g*g*(gp-gm)**2/((1+g*g*gp*gp)*(1+g*g*gm*gm));
  }
  for(const gamma of [.1,1,3])for(const adj of [0,1]){
   let best=0,energy=0;
   for(let j=0;j<5000;j++){const E=-6+20*(j+.37)/5000,x=T(E,gamma,adj);assert(x>=0&&x<=1+1e-10,'unitarity');if(x>best){best=x;energy=E}}
   rows.push({v,gamma,adj,best,energy,samples:[-5,0,5,8,9,11,12.000001].map(E=>({E,T:T(E,gamma,adj)}))});
  }
  for(const g of [.1,1,3]){assert(T(k-mu,g,1)<1e-25,'exact Fano zero');assert(T(r+1e-6,g,1)<1e-8&&T(s+1e-6,g,0)<1e-8,'degenerate pole')}
  bounds.push({v,adjacentZero:k-mu,nonadjacentNumerator:mu});
 }
 return {rows,bounds,checks:60000};
}
function gravity(){
 // inventory of N=1 vector and chiral multiplets; weights relative to one minimal real scalar.
 const rows=[];
 for(const [name,V,C] of [['E6 three 27',78,81],['E6 x SU3 three 27',86,81],['E8 adjoint N4',248,744],['SM MSSM',12,49]]){
  for(const xi of [0,1/108,1/12,1/6])rows.push({name,V,C,xi,weight:-3*V+(3-12*xi)*C,inducedA2OverLP2:(-3*V+(3-12*xi)*C)/(12*Math.PI)});
 }
 const rep=[[3,2,1],[3,1,-4],[3,1,2],[1,2,-3],[1,1,6],[1,1,0],[3,1,-2],[3,1,2],[1,2,3],[1,2,-3],[1,1,0]];
 let dim=0,t3=0,y2=0,q2=0;
 for(const [color,weak,Y6] of rep){for(let i=0;i<weak;i++){const T=(weak-1-2*i)/2;dim+=color;t3+=color*T*T;y2+=color*(Y6/6)**2;q2+=color*(T+Y6/6)**2}}
 assert(dim===27&&Math.abs(t3-3)<1e-12&&Math.abs(y2-5)<1e-12&&Math.abs(q2-8)<1e-12,'charges');
 return {rows,chargeTrace:{dim,t3,y2,q2,sin2:t3/(t3+y2),three27WeylQEDb:2/3*3*q2,three27ChiralQEDb:3*q2},criticalXi:1/108};
}
function eig(A){
 const n=A.length;A=A.map(r=>r.slice());
 for(let sweep=0;sweep<100;sweep++){
  let max=0;
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
   const b=A[i][j];max=Math.max(max,Math.abs(b));if(Math.abs(b)<1e-13)continue;
   const t=Math.sign((A[j][j]-A[i][i])/(2*b)||1)/(Math.abs((A[j][j]-A[i][i])/(2*b))+Math.hypot(1,(A[j][j]-A[i][i])/(2*b))),c=1/Math.hypot(1,t),s=t*c;
   const a=A[i][i],d=A[j][j];A[i][i]=a-t*b;A[j][j]=d+t*b;A[i][j]=A[j][i]=0;
   for(let k=0;k<n;k++)if(k!==i&&k!==j){const x=A[k][i],y=A[k][j];A[k][i]=A[i][k]=c*x-s*y;A[k][j]=A[j][k]=s*x+c*y}
  }
  if(max<1e-11)return A.map((x,i)=>x[i]).sort((a,b)=>a-b);
 }
 throw Error('Jacobi convergence');
}
function rotor(){
 const rows=[];let checks=0;
 for(const r of [.0145947051,.05,.1,.25,.5,1,2,4]){
  for(const N of [3,9,27,81]){
   const mid=(N-1)/2,center=n=>mod(n+mid,N)-mid,E=[];
   for(let k=0;k<=2;k++){
    const H=Array.from({length:N},()=>Array(N).fill(0));
    for(let j=0;j<N;j++){
     const n=j-mid,fields=Array.from({length:4},(_,i)=>center(n+ +(i<k)));
     const charge=fields.map((v,i)=>mod(v-fields[(i+3)%4],N));
     const expected=fields.map((_,i)=>mod(+(i<k)-+((i+3)%4<k),N));
     assert(charge.every((v,i)=>v===expected[i]),'mod Gauss');checks++;
     H[j][j]=r/2*dot(fields,fields)+1/r;
     H[j][(j+1)%N]=H[(j+1)%N][j]=-1/(2*r);
    }
    E.push(eig(H)[0]);
   }
   rows.push({r,N,E0:E[0],V1:E[1]-E[0],V2:E[2]-E[0],ratio:(E[2]-E[0])/(E[1]-E[0]),weakV1:3*r/8,weakV2:r/2});
  }
 }
 return {rows,gaussChecks:checks};
}
function optical(){
 const x=1-Math.sqrt(2),y=2**(-.25),z=.5,a=Math.sqrt(1-x*x-y*y),b=-Math.sqrt(1-y*y-z*z);
 const u=[x,y,a],v=[y,z,b],w=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]],U=[u,v,w];
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)assert(Math.abs(dot(U[i],U[j])- +(i===j))<1e-12,'orthogonal');
 const fact=n=>n<2?1:n*fact(n-1);
 const dist=[];
 for(let n=0;n<3;n++){
  let P=new Map([['0,0,0',1]]);
  for(const j of [...Array(n).fill(0),1]){
   const Q=new Map();for(const [k,v] of P){for(let i=0;i<3;i++){const m=k.split(',').map(Number);m[i]++;const key=m.join(',');Q.set(key,(Q.get(key)||0)+v*U[i][j])}}P=Q;
  }
  const outcomes=[...P].map(([key,amp])=>{const m=key.split(',').map(Number);return {m,amp:amp*Math.sqrt(m.reduce((s,x)=>s*fact(x),1)/fact(n))}});
  assert(Math.abs(outcomes.reduce((s,x)=>s+x.amp*x.amp,0)-1)<1e-12,'Fock norm');
  const A=outcomes.find(x=>x.m.join(',')===[n,1,0].join(',')).amp;assert(Math.abs(A-(n===2?-.5:.5))<1e-12,'NS');
  dist.push(outcomes);
 }
 const rows=[];
 for(const eta of [1,.99,.95,.9,.8,.5]){
  const A=dist.map(o=>o.reduce((s,{m,amp})=>s+(m[1]?amp*amp*m[1]*eta*(1-eta)**(m[1]+m[2]-1):0),0));
  const probs=[A[0]**2,A[0]*A[1],A[0]*A[2]],mean=(4*probs[0]+4*probs[1]+probs[2])/9,good=eta**2/16;
  assert(mean>=good-1e-12,'herald');
  rows.push({eta,good,meanAccepted:mean,conditionalEntanglementFidelity:good/mean,worstAccepted:Math.min(...probs),falseAccepted:mean-good});
 }
 return {U,dist,rows,idealProbability:1/16};
}
function matter(){
 const rows=[];
 for(const g of [0,.1,.5,1,2,4,10]){
  const v=[g,g,g],D=[[v[1],-v[0],0],[v[2],0,-v[0]],[0,v[2],-v[1]]],K=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>+(i===j)+D.reduce((s,r)=>s+r[i]*r[j],0)));
  const M=[[0,1,1],[1,0,1],[1,1,0]],ev=eig(K),expected=1+3*g*g;
  assert(Math.abs(ev[0]-1)<1e-12&&Math.abs(ev[2]-expected)<1e-10,'rank2 metric');
  const Q=[[1/Math.sqrt(3),1/Math.sqrt(2),1/Math.sqrt(6)],[1/Math.sqrt(3),-1/Math.sqrt(2),1/Math.sqrt(6)],[1/Math.sqrt(3),0,-2/Math.sqrt(6)]];
  const C=Q.map(a=>Q.map(b=>a[0]*b[0]+(a[1]*b[1]+a[2]*b[2])/Math.sqrt(expected)));
  const mult=(A,B)=>A.map(a=>B[0].map((_,j)=>dot(a,B.map(r=>r[j])))),mass=eig(mult(mult(C,M),C)).map(Math.abs).sort((a,b)=>a-b);
  assert(Math.abs(mass[0]-1/expected)<1e-12&&Math.abs(mass[2]-2)<1e-12,'physical mass');
  rows.push({g,kineticEigenvalues:ev,mass,ratio:mass[2]/mass[1],heavyMassOverM:Math.sqrt(expected)});
 }
 return rows;
}
function main(){return {transport:transport(),gravity:gravity(),rotor:rotor(),optical:optical(),matter:matter()}}
console.log(JSON.stringify(main(),null,2));
