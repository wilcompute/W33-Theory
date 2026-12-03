// node fcc_metric_pair_tide.js
const C=.8,M=5,e2=.4,c2=4*C/M,mu2=C*e2,kg=1,N=96;
const eta=[-1,1,1,1], S=k=>2*Math.sin(k/2), E=k=>Math.sqrt(mu2+c2*S(k)**2), ch=k=>Math.cos(k/2);
const mat=f=>eta.map((_,i)=>eta.map((__,j)=>f(i,j)));
function pair(i,j,qi,N){
 const k=t=>2*Math.PI*t/N,p=k(i),r=k(j),q=k(qi),s=S(q),mod=(i+j-qi)/N, wrap=(-1)**mod;
 const ep=E(p),er=E(r),w=ep+er,b=1/(2*Math.sqrt(ep*er));
 const eps=b*(mu2-ep*er-c2*S(p)*S(r)*ch(q)*wrap);
 const jz=-c2*b*(ep*ch(p)*S(r)+er*ch(r)*S(p))*wrap;
 const zz=c2*b*(-ep*er-mu2-c2*S(p)*S(r)*Math.cos((p-r)/2));
 const err1=w*eps-s*jz,err2=w*jz-s*zz;
 const T=mat(()=>0);T[0][0]=eps;T[0][3]=T[3][0]=-jz;T[3][3]=zz;
 // The axial check is independent of any common Txx=Tyy. Set a nonzero arbitrary common pressure.
 T[1][1]=T[2][2]=.41*b;
 const tr=eta.reduce((a,en,t)=>a+en*T[t][t],0), den=s*s-w*w;
 const h=mat((a,c)=>kg*(T[a][c]-(a===c?eta[a]*tr/2:0))/den);
 const d=[-w,0,0,s],diff=(h,a,b,c,e)=>-d[c]*d[e]*h[a][b];
 const R=(h,a,b,c,e)=>(diff(h,a,e,b,c)+diff(h,b,c,a,e)-diff(h,a,c,b,e)-diff(h,b,e,a,c))/2;
 const xi=[.1,-.7,.23,.88], hg=mat((i,j)=>h[i][j]+d[i]*xi[j]+d[j]*xi[i]);
 const tide=R(h,0,1,0,1), tideExpected=s===0?kg*zz/4:kg*w*w*eps/(4*s*s);
 const normal=1/(N*(i===j?2:1));
 return {i,j,q,w,eps,jz,zz,err1,err2,tide,exp:tideExpected,
   stressEnergyWeight:eps*eps*normal,tidalWeight:tide*tide*normal,
   tideErr:Math.abs(tide-tideExpected),gaugeErr:Math.abs(tide-R(hg,0,1,0,1)),tt:Math.abs(h[1][1]-h[2][2])};
}
const scans=[0,2,4,8,16].map(qi=>{
 let rows=[];for(let i=-N/2;i<N/2;i++)for(let j=i;j<N/2;j++)if((i+j-qi)%N===0)rows.push(pair(i,j,qi,N));
 rows.sort((a,b)=>a.w-b.w);return {qi,k:2*Math.PI*qi/N,rows:rows.length,min:rows[0],
  totals:{energy:rows.reduce((s,x)=>s+x.stressEnergyWeight,0),tide:rows.reduce((s,x)=>s+x.tidalWeight,0)},
  max:Object.fromEntries(["err1","err2","tideErr","gaugeErr","tt"].map(key=>[key,Math.max(...rows.map(r=>Math.abs(r[key])))]))};
});
function bcheck(x,p,g){
 const n=x.length, im=i=>(i+n)%n, d=i=>x[im(i+1)]-x[im(i)], z=i=>x[im(i)],v=i=>p[im(i)];
 const V=t=>mu2*t*t/2+g*t**4/24;
 const ez=i=>.5*v(i)**2+V(z(i))+.25*c2*(d(i)**2+d(i-1)**2);
 const force=i=>-mu2*z(i)+c2*(d(i)-d(i-1))-g*z(i)**3/6;
 const jd=i=>-.5*c2*(force(i)+force(i+1))*d(i)-.5*c2*(v(i)+v(i+1))*(v(i+1)-v(i));
 const j=i=>-.5*c2*(v(i)+v(i+1))*d(i);
 const tau=i=>c2*(.5*v(i)**2-V(z(i))+.5*c2*d(i)*d(i-1));
 const ed=i=>v(i)*(force(i)+mu2*z(i)+g*z(i)**3/6)+.5*c2*(d(i)*(v(i+1)-v(i))+d(i-1)*(v(i)-v(i-1)));
 let ene=0,mom=0,maxSrc=0,totalJdot=0;
 for(let i=0;i<n;i++){
  ene=Math.max(ene,Math.abs(ed(i)+j(i)-j(i-1)));
  const b=jd(i)+tau(i+1)-tau(i);mom=Math.max(mom,Math.abs(b));totalJdot+=jd(i);
  maxSrc=Math.max(maxSrc,Math.abs(b-c2*g*(z(i+1)+z(i))*d(i)**3/24));
 }
 return {x,g,ene,mom,maxSrc,totalJdot};
}
console.log(JSON.stringify({scans, continuity:[bcheck([0,1,2,0],[.13,-.3,.6,.7],0),bcheck([0,1,2,0],[.13,-.3,.6,.7],3)]},null,2));

