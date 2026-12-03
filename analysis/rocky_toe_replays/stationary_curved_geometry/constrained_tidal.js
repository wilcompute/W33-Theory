// node fcc_constrained_tidal_spectrum.js
const e2=.4,C=.8,g=.3,M=5,kg=1;
const bonds=[[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1]];
const dot=(u,v)=>u.reduce((r,x,i)=>r+x*v[i],0), mul=(A,x)=>A.map(r=>dot(r,x));
const vec=(a,b,f=1)=>a.map((x,i)=>x+f*b[i]);
const fmat=(n,f)=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>f(i,j)));
const prod=(A,B)=>fmat(A.length,(i,j)=>A[i].reduce((r,x,k)=>r+x*B[k][j],0));
function solve(A,b) {
 const X=A.map((r,i)=>[...r,b[i]]), n=b.length;
 for(let i=0;i<n;i++){
  let p=i;for(let j=i+1;j<n;j++)if(Math.abs(X[j][i])>Math.abs(X[p][i]))p=j;
  [X[i],X[p]]=[X[p],X[i]];const d=X[i][i];X[i]=X[i].map(x=>x/d);
  for(let j=0;j<n;j++)if(j!==i){const z=X[j][i];X[j]=X[j].map((v,k)=>v-z*X[i][k]);}
 }
 return X.map(v=>v[n]);
}
const S=k=>2*Math.sin(k/2), A1=k=>e2+4*S(k)**2/M, O=k=>Math.sqrt(C*A1(k));
const err=(x,y)=>Math.abs(x-y)/Math.max(1,Math.abs(y));
function scan(k,r,axis){
 const s=S(k), w=r*O(k), l=4*s*s, v=bonds.map(a=>a[axis]*s);
 const K=fmat(6,(i,j)=>(i===j?C+g*l:0)-g*v[i]*v[j]);
 const A=fmat(6,(i,j)=>(i===j?e2:0)+v[i]*v[j]/M), AK=prod(A,K);
 const gform=v.map(z=>-kg*C*z/(4*s)), denom=w*w-O(k)**2;
 const H=fmat(6,(i,j)=>(i===j?w*w:0)-AK[i][j]);
 const chi=dot(gform,solve(H,mul(A,gform))), expected=(kg*C/2)**2*A1(k)/denom;
 // Momentum source drives Pi through dot B=A Pi+ dQ/M, with d=i v.
 // After eliminating Pi, the B source is proportional to w v/M; overall Fourier phase set by T0x=-P.
 const WQ=dot(gform,solve(H,v.map(z=>-w*z/M))), dWQ=kg*C*w*s/(M*denom);
 const u=.21, chiGauge=-.7, Bt=[.31,-.78,.42,-.33,.11,.53], binv=vec(Bt,v,-u);
 const b2=vec(vec(Bt,v,chiGauge),v,-(u+chiGauge));
 const projector=(B)=>dot(v,B)/Math.sqrt(l);
 const rawP=-dot(v, [1,2,-3,4,-5,6]);
 const n0=[1,-2,3,-4,5,-6], dark=vec(n0,v,-dot(n0,v)/l);
 return {WQ,chi,denom,w,s,chiErr:err(chi,expected),sourceErr:err(WQ,dWQ),
  gaugeErr:Math.abs(projector(binv)-projector(b2)),darkErr:Math.abs(dot(gform,dark)),
  gauss:Math.abs(rawP+dot(v,[1,2,-3,4,-5,6])),
  omegaL:O(k),omegaT:Math.sqrt(e2*(C+g*l)),weight:kg*kg*C*O(k)/8,
  weightFit:chi*(w-O(k)),sourcePole:kg*C*s/(2*M),sourceFit:WQ*(w-O(k))};
}
const scans=[];for(const k of [.003,.03,.2,.6,1.3])for(const r of [.42,.72,1.24,1.51])for(let axis=0;axis<3;axis++)scans.push(scan(k,r,axis));
const residues=[.003,.03,.2,.6,1.3].map(k=>{let q=scan(k,1+1e-7,2);return {k,omegaL:q.omegaL,omegaT:q.omegaT,weight:q.weight,weightFit:q.weightFit,sourcePole:q.sourcePole,sourceFit:q.sourceFit};});
const stats=Object.fromEntries(["chiErr","sourceErr","gaugeErr","darkErr","gauss"].map(k=>[k,Math.max(...scans.map(x=>x[k]))]));
function epairs(N, qi, transverse=false){
 const K=k=>C+4*g*S(k)**2, Ot=k=>Math.sqrt(e2*K(k)), omega=transverse?Ot:O;
 const k=i=>2*Math.PI*i/N,q=k(qi), pmin=-N/2,pmax=N/2-1;
 const pairs=[];
 for(let i=pmin;i<=pmax;i++)for(let j=i;j<=pmax;j++){
  if(((i+j-qi)%N)!==0)continue;
  const p=k(i),l=k(j),m=(i+j-qi)/N, pp=Math.sqrt(C/(2*O(p))),pl=Math.sqrt(C/(2*O(l)));
  const beta=Math.sqrt(e2/(2*Ot(p)))*Math.sqrt(e2/(2*Ot(l)));
  const F=transverse?beta*(C-Math.sqrt(K(p)*K(l))-4*g*S(p)*S(l)*(-1)**m):pp*pl*(Math.sqrt(A1(p)*A1(l))-e2+(4/M)*S(p)*S(l)*(-1)**m);
  pairs.push({i,j,energy:omega(p)+omega(l),wei:F*F/(N*(i===j?2:1)),F});
 }
 pairs.sort((a,b)=>a.energy-b.energy);
 return {N,qi,q,transverse,paired:pairs.length,min:pairs[0],maxAbsF:Math.max(...pairs.map(x=>Math.abs(x.F))),sumWeight:pairs.reduce((s,r)=>s+r.wei,0)};
}
console.log(JSON.stringify({scans:scans.length,stats,residues,canonicalEnergyAxial:[false,true].flatMap(t=>[0,2,4,8,16].map(i=>epairs(96,i,t)))},null,2));

