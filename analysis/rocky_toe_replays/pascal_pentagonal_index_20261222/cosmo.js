console.log(JSON.stringify((()=>{
const M=2.435e18,g=114.25,Tg=1e6,dh=Math.sqrt(Math.PI**2*g/90),e=4e-6,r=3, ay=.35, aD=.01,m=10,k0=7.105489717146442e-8,f0=.007403166906291721,F0=4.433590651729513e-6;
const Y=8.6e-11,C=3*ay*ay/(16*Math.PI**2);
function run(k,f,N){let K=k*k*M/(100*dh),sv=T=>K*(1/T-1/Tg),end=[sv(160),sv(130)],Xs=[1,0],out=[];
 // ratio flip / pump decreases as k^0: pump ∝ f*T because u*∝k and S∝k.
 const d=(s,[x,y])=>{let ratio=F0/(1-F0)*(f0/f)*(1+Tg*s/K)**2;
  return [-(x+e*y)/r*ratio/(ratio+x*x),-y-e*x];};
 const step=(s,v,h)=>{const zz=(p,q,a)=>p.map((n,i)=>n+a*q[i]);let a=d(s,v),b=d(s+h/2,zz(v,a,h/2)),c=d(s+h/2,zz(v,b,h/2)),w=d(s+h,zz(v,c,h));return v.map((z,i)=>z+h*(a[i]+2*b[i]+2*c[i]+w[i])/6);};
 let s=0;for(const stop of end){let start=s,h=(stop-start)/N;for(let j=0;j<N;j++)Xs=step(start+j*h,Xs,h);s=stop;out.push(Xs);}
 const [x,y]=out[1]; const electronCoeff=ay*ay/(8*Math.PI**2),H0=dh*Tg*Tg/M,T=130,H=dh*T*T/M;
 const dy_ds=-y-e*x,dsdt=H*K/T;
 const ne5PerH=electronCoeff*2*(Math.PI**2*g/30)*f/k*2*y*dy_ds*dsdt/H;
 const mueOverT=6*ne5PerH*H/(.005*(2.94e-6)**2*T);
 return {k,f,out,yield:1.5*C*f/k*(y*y-out[0][1]**2),ne5PerH,mueOverT};}
function solve(k,N){let l=1e-7,h=.05;if(run(k,h,N).yield<Y)return null;for(let i=0;i<34;i++){let z=(l+h)/2;if(run(k,z,N).yield>Y)h=z;else l=z;}return run(k,h,N);}
let fixed=solve(k0,400), fine=solve(k0,800);if(Math.abs(fixed.f/fine.f-1)>1e-5)throw Error('resolution');
let best=fine;for(let i=0;i<120;i++){const k=k0*(.55+i*.012),a=solve(k,250);if(a&&a.f<best.f)best=a;}
return {fixed:fine,best,nominalHiddenCrossT:Tg*Math.sqrt(F0/(1-F0)),visibleQ130:.35**2*fine.mueOverT/(4*Math.PI**2*k0)};
})(),null,2));