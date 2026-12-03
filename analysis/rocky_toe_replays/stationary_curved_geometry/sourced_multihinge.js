// Node.js standalone. Euclidean dual-face torsion and fixed-boundary curved Regge refinement.
const pi=Math.PI,A=[0,0,0,0],B=[1,0,0,0],C=[0,1,0,0];
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),sub=(a,b)=>a.map((x,i)=>x-b[i]);
const mag=a=>Math.sqrt(dot(a,a)),key=a=>[...a].sort((x,y)=>x-y).join(",");
const clamp=x=>Math.max(-1,Math.min(1,x));
function inv(M){
 const n=M.length,K=M.map((a,i)=>[...a,...a.map((_,j)=>+(i===j))]);
 for(let i=0;i<n;i++){
  let p=i;for(let j=i+1;j<n;j++)if(Math.abs(K[j][i])>Math.abs(K[p][i]))p=j;
  [K[i],K[p]]=[K[p],K[i]];
  if(Math.abs(K[i][i])<1e-13)throw Error("degenerate");
  const a=K[i][i];K[i]=K[i].map(x=>x/a);
  for(let j=0;j<n;j++)if(i!==j){const b=K[j][i];K[j]=K[j].map((x,k)=>x-b*K[i][k]);}
 }
 return K.map(r=>r.slice(n));
}
const c=-.3,ap=1.2,am=.8,vs=[3,4,5,6],ps=[1,2,3,4,5,6],curv=2*pi-3*Math.acos(c/(1+c));
const cells=[1,2].flatMap(k=>vs.map(v=>[0,k,...vs.filter(w=>w!==v)])),ts=new Map;
for(const C of cells)for(const x of C){const k=key(C.filter(j=>j!==x));ts.set(k,1+(ts.get(k)||0));}
const bd=[...ts].filter(([,n])=>n===1).map(([k])=>k.split(",").map(Number));
function ss(t){return [(am+t)**2,(ap-t)**2,...vs.map(()=>1+t*t)]}
function evaluate(s,tension=curv){
 const sq=(i,j)=>i===j?0:i>j?sq(j,i):i===0?s[j-1]:i===1?1+am*am:i===2?1+ap*ap:2-2*c;
 const tri=new Map;
 const sqD=(i,j,l)=>+(i!==j&&Math.min(i,j)===0&&Math.max(i,j)===l);
 for(const C of cells){
  const ed=C.slice(1),D=inv(ed.map(i=>ed.map(j=>(sq(0,i)+sq(0,j)-sq(i,j))/2)));
  const ip=(Q,i,j)=>i&&j?Q[i-1][j-1]:(i||j)?-Q.reduce((p,row)=>p+row[(i||j)-1],0):Q.flat().reduce((a,b)=>a+b,0);
  const inner=(i,j)=>ip(D,i,j);
  const dD=ps.map(l=>{
   const dg=ed.map(i=>ed.map(j=>(sqD(0,i,l)+sqD(0,j,l)-sqD(i,j,l))/2));
   return D.map((di,i)=>di.map((_,j)=>-di.reduce((sum,p,a)=>sum+p*dot(dg[a],D[j]),0)));
  });
  for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){
   const f=C.filter((_,k)=>k!==i&&k!==j),k=key(f);
   if(!tri.has(k)){const a=sq(f[0],f[1]),b=sq(f[0],f[2]),p=(a+b-sq(f[1],f[2]))/2;tri.set(k,{area:.5*Math.sqrt(a*b-p*p),angle:0,da:ps.map(()=>0),f});}
   const X=inner(i,i),Y=inner(j,j),Z=inner(i,j),m=Math.sqrt(X*Y),cs=-Z/m,v=tri.get(k);
   v.angle+=Math.acos(clamp(cs));
   for(let l=0;l<6;l++){
    const dX=ip(dD[l],i,i),dY=ip(dD[l],j,j),dZ=ip(dD[l],i,j);
    v.da[l]+=(dZ/m+cs*(dX/X+dY/Y)/2)/Math.sqrt(1-cs*cs);
   }
  }
 }
 let grav=0,source=0,error=0,curvedH=0,flatH=0;const g=ps.map(()=>0),Hstat=ps.map(()=>ps.map(()=>0));
 for(const {area,angle,da,f} of tri.values()){
  const boundary=bd.some(T=>f.every(i=>T.includes(i))),d=(boundary?pi:2*pi)-angle;
  grav+=d*area;if(boundary)continue;
  const curved=f.includes(0)&&f.some(i=>i===1||i===2),tau=curved?tension:0;
  if(curved){source-=tau*area;curvedH++;}else flatH++;
  error=Math.max(error,Math.abs(d-(curved?curv:0)));
  for(const j of f)if(j!==0){const k=f.find(i=>i!==0&&i!==j);const coeff=(sq(0,k)+sq(j,k)-sq(0,j))/(16*area);g[j-1]+=(d-tau)*coeff;
   for(let l=0;l<6;l++)Hstat[j-1][l]-=coeff*da[l];}
 }
 return {grav,source,total:grav+source,g,error,curvedH,flatH,Hstat};
}
const mx=a=>Math.max(...a.flat(Infinity).map(Math.abs));
function hess(t,h){
 const s=ss(t),col=s.map((_,i)=>{
   const p=s.slice(),m=s.slice();p[i]+=h;m[i]-=h;
   const g1=evaluate(p).g,g0=evaluate(m).g;return g1.map((x,j)=>(x-g0[j])/(2*h));
 });
 const H=col[0].map((_,i)=>col.map(a=>a[i])),v=[2*(am+t),-2*(ap-t),...vs.map(()=>2*t)];
 return {H,sym:mx(H.map((r,i)=>r.map((_,j)=>r[j]-H[j][i]))),v,Hv:mx(H.map(r=>dot(r,v)))};
}
const rows=[-.3,0,.25,.55].map(t=>({t,sourced:evaluate(ss(t)),vacuumG:evaluate(ss(t),0).g,
 Hr:[1e-3,1e-4,1e-5].map(h=>({h,...hess(t,h)}))}));
console.log(JSON.stringify({curv,rows:rows.map(r=>({t:r.t,src:r.sourced,vac:r.vacuumG,Hv:r.Hr.map(x=>x.Hv),H:r.t===0?r.Hr[2].H:undefined}))},null,2));

const analytic=rows.map(({t,sourced})=>{
 const {Hstat:H}=sourced,v=[2*(am+t),-2*(ap-t),...vs.map(()=>2*t)];
 const w=mx(H.map(row=>dot(row,v))),sym=mx(H.map((r,i)=>r.map((_,j)=>r[j]-H[j][i])));
 if(w>1e-11||sym>1e-11||mx(sourced.g)>1e-11||sourced.error>1e-11)throw Error("analytic stationary Hessian gate");
 return {t,v,Hv:w,sym,H};
});
const H=analytic[1].H, rayTriplet=H[2][2]-H[2][3],R=H[2][2]+3*H[2][3];
const L=-2*Math.hypot(H[0][2],H[1][2]), d=Math.hypot(R,2*L);
const eigenAtZero=[(R-d)/2,rayTriplet,rayTriplet,rayTriplet,0,(R+d)/2];
console.log(JSON.stringify({analytic:analytic.map(a=>({t:a.t,Hv:a.Hv,sym:a.sym})),eigenAtZero},null,2));
const DD=Math.sqrt((1-c)**2*(1+2*c));
function determinant(M){
 M=M.map(r=>r.slice());let d=1;
 for(let k=0;k<M.length;k++){
  const a=M[k][k];d*=a;
  for(let i=k+1;i<M.length;i++){
   const u=M[i][k]/a;
   for(let j=k+1;j<M.length;j++)M[i][j]-=u*M[k][j];
  }
 }
 return d;
}
function volume(s){
 const sq=(i,j)=>i===j?0:i>j?sq(j,i):i===0?s[j-1]:i===1?1+am*am:i===2?1+ap*ap:2-2*c;
 return cells.reduce((z,C)=>{
  const E=C.slice(1);return z+Math.sqrt(determinant(E.map(i=>E.map(j=>(sq(0,i)+sq(0,j)-sq(i,j))/2))))/24;
 },0);
}
const K=3/(1+2*c), lam=rows.map(({t})=>{
 const s=ss(t),h=1e-5,g=s.map((_,i)=>{
  const p=s.slice(),m=s.slice();p[i]+=h;m[i]-=h;return (volume(p)-volume(m))/(2*h);
 });
 const expected=[DD*(1-K*am*t)/(12*(am+t)),DD*(1+K*ap*t)/(12*(ap-t))];
 if(t===0)expected.push(DD*(ap+am)/(16*(1+2*c)));
 if(mx(expected.map((x,i)=>x-g[i]))>1e-8)throw Error("volume derivative");
 return {t,lambdaFromEdges:evaluate(s,0).g.map((x,i)=>x/g[i])};
});
console.log(JSON.stringify({lam,exactLambdaAt0:[12*curv/DD,4*curv*(1+2*c)/DD]},null,2));
