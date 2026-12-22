console.log(JSON.stringify((()=>{
const M=2.435e18,g=114.25,h=Math.sqrt(Math.PI**2*g/90),Tg=1e6,e=4e-6,C=3*.35**2/(16*Math.PI**2),f=.01,Y=8.6e-11;
const S=(T,k)=>k*k*M/(100*h)*(1/T-1/Tg);
function run(k,Thi,Tlo){const s=S(Thi,k),d=S(Tlo,k)-s,a=Math.exp(-d),b=-Math.expm1(-d),p=-Math.expm1(-s),x=Math.min(p,a/(1+a)),D=(a*x+b)**2-x*x;
const Ymax=1.5*C*f*e*e*D/k;
return {k,D,Ymax,effMin:Y/Ymax,y1:x,modes:[s,d]};}
function opt(f,upper,lower){let l=-25,u=-10; for(let i=0;i<150;i++){let a=(2*l+u)/3,b=(l+2*u)/3;if(f(Math.exp(a),upper,lower).Ymax>f(Math.exp(b),upper,lower).Ymax)u=b;else l=a;}return f(Math.exp((l+u)/2),upper,lower);}
function monotone(k,hi,lo){const s=S(hi,k),d=S(lo,k)-s,D=(-Math.expm1(-s-d))**2-(-Math.expm1(-s))**2;const Ymax=1.5*C*f*e*e*D/k;return {k,D,Ymax,effMin:Y/Ymax};}
function drop(k,hi,lo){const s=S(hi,k),d=S(lo,k)-s,D=(-Math.expm1(-2*d))*(-Math.expm1(-s))**2;const Ymax=1.5*C*f*e*e*D/k;return {k,D,Ymax,effMin:Y/Ymax};}
function slowDrop(k,hi,lo){const s=S(hi,k),d=S(lo,k)-s,a=Math.exp(-d),p=-Math.expm1(-s),r=3,L=1-1/r,pr=-Math.expm1(-L*s)/L,F=Math.exp(-d/r)*(-Math.expm1(-L*d))/L; const D=Math.max(0,1-(a+F/pr)**2)*p*p,Ymax=1.5*C*f*e*e*D/k;return {k,D,Ymax,effMin:Y/Ymax};}
const ranges=[[160,130],[150,130],[140,130],[135,130],[133,130],[132,130],[131,130]];
let l=.69,u=2;for(let i=0;i<80;i++){const t=(l+u)/2;if(1/(2*t)-1+1/Math.expm1(t)>0)l=t;else u=t;}const Cg=Math.sqrt(u)*Math.exp(-u)*(-Math.expm1(-u));
const ceiling=(hi,lo)=>1.5*C*f*e*e*4*Cg*(Math.sqrt(S(lo,1))-Math.sqrt(S(hi,1)));
let a=130,b=160;for(let i=0;i<70;i++){let m=(a+b)/2;if(ceiling(m,130)<Y)a=m;else b=m;}
return {Cg,minUpperWindowForUnitEfficiency:b,results:ranges.map(([hi,lo])=>({hi,lo,best:opt(run,hi,lo),monotone:opt(monotone,hi,lo),ceil:ceiling(hi,lo), drop:opt(drop,hi,lo),slowDrop:opt(slowDrop,hi,lo)}))};
})(),null,2));