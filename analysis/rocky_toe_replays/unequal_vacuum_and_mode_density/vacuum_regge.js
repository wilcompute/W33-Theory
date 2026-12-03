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
const c=-2/5,vs=[3,4,5,6],ps=[1,2,3,4,5,6],curv=0;
const cells=[1,2].flatMap(k=>vs.map(v=>[0,k,...vs.filter(w=>w!==v)])),ts=new Map;
for(const C of cells)for(const x of C){const k=key(C.filter(j=>j!==x));ts.set(k,1+(ts.get(k)||0));}
const bd=[...ts].filter(([,n])=>n===1).map(([k])=>k.split(",").map(Number));
function station(x){
 const s=x-15,R=15/7+25/s,O=10/7+25/s;
 const da=2*pi-3*Math.acos(-O/R),db=2*pi-4*Math.acos(5/Math.sqrt(s*R));
 return {x,da,db,g:da*Math.sqrt(x-1)/2+3*db*(1-c)/(4*Math.sqrt(1-c*c))};
}
function evaluate(s,bound){
 const sq=(i,j)=>i===j?0:i>j?sq(j,i):i===0?s[j-1]:i<3?bound:2-2*c;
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
 let grav=0;const deficits=[];const g=ps.map(()=>0),Hstat=ps.map(()=>ps.map(()=>0));
 for(const {area,angle,da,f} of tri.values()){
  const boundary=bd.some(T=>f.every(i=>T.includes(i))),d=(boundary?pi:2*pi)-angle;
  grav+=d*area;if(boundary)continue;
  deficits.push({f,d,area});
  for(const j of f)if(j!==0){const k=f.find(i=>i!==0&&i!==j);const coeff=(sq(0,k)+sq(j,k)-sq(0,j))/(16*area);g[j-1]+=d*coeff;
   for(let l=0;l<6;l++){
    const q=l+1;
    const A_l=f.includes(q)?(sq(0,f.find(i=>i!==0&&i!==q))+sq(q,f.find(i=>i!==0&&i!==q))-sq(0,q))/(16*area):0;
    const A_jl=(sqD(0,k,q)+sqD(j,k,q)-sqD(0,j,q))/(16*area)-coeff*A_l/area;
    Hstat[j-1][l]+=-coeff*da[l]+d*A_jl;
   }}
 }
 return {grav,g,deficits,Hstat};
}
const mx=a=>Math.max(...a.flat(Infinity).map(Math.abs));

let lo=22.5,hi=30;
const bracket=[station(lo),station(hi)];
for(let n=0;n<60;n++){const z=(lo+hi)/2;if(station(z).g>0)lo=z;else hi=z;}
const root=station((lo+hi)/2),x=root.x,bound=x-1,s=[x,x,1,1,1,1];
const ev=evaluate(s,bound),H=ev.Hstat;
const hAs=H[0][0]+H[0][1],hAa=H[0][0]-H[0][1];
const hRs=H[2][2]+3*H[2][3],hRt=H[2][2]-H[2][3],hAR=Math.sqrt(8)*H[0][2];
const tr2=hAs+hRs,disc=Math.hypot(hAs-hRs,2*hAR);
const hSpectrum=[hAa,hRt,hRt,hRt,(tr2-disc)/2,(tr2+disc)/2].sort((a,b)=>a-b);
const df=[],hs=[1e-3,1e-4,1e-5];
for(const h of hs){
 const fd=s.map((_,j)=>{
  const sp=s.slice(),sm=s.slice();sp[j]+=h;sm[j]-=h;
  const a=evaluate(sp,bound).g,b=evaluate(sm,bound).g;
  return a.map((v,i)=>(v-b[i])/(2*h)-H[i][j]);
 });
 df.push({h,maxError:mx(fd)});
}
if(!(bracket[0].g>0&&bracket[1].g<0&&mx(ev.g)<1e-11&&df[2].maxError<1e-7))throw Error("stationarity");
console.log(JSON.stringify({bracket,root,rootSquareLengths:s,bound,stationaryAction:ev.grav,
 maxGradient:mx(ev.g),fullHessian:H,hSpectrum,maxHessianAsymmetry:mx(H.map((r,i)=>r.map((v,j)=>v-H[j][i]))),
 finiteDifference:df,hingeDeficits:ev.deficits},null,2));
