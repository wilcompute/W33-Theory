// Standalone Node.js. Real edge matching and soft-cut Schmidt-scale comparison, flat 4→2 example.
// Standalone Node.js, ~20 seconds. All integrals remove exp(i*S(x_center)/h) and scale by h^(-1/3).

const pi=Math.PI,sqrt=Math.sqrt;
const eq=[[1,0,0],[0,1,0],[0,0,1],[-1/3,-2/3,-2/3]];
const dot=(x,y)=>x.reduce((s,a,i)=>s+a*y[i],0);
function inv3(A){
const [a,b,c]=A[0],[d,e,f]=A[1],[g,h,i]=A[2];
const j=e*i-f*h,k=c*h-b*i,l=b*f-c*e,n=f*g-d*i,o=a*i-c*g,p=c*d-a*f,q=d*h-e*g,r=b*g-a*h,s=a*e-b*d;
const D=a*j+b*n+c*q;
return [[j,k,l],[n,o,p],[q,r,s]].map(row=>row.map(x=>x/D));
}
const triples=eq.map((_,i)=>eq.filter((_,j)=>j!==i)).map(P=>{
 const Q=inv3(P.map(v=>P.map(w=>dot(v,w))));
 const qc=Q.map(r=>r.reduce((a,b)=>a+b,0));return [Q,qc,qc.reduce((a,b)=>a+b,0)];
});
const cmax=1+1/Math.max(...triples.map(T=>T[2]));
function setup(r){
 const d=1-r*r,k=cmax, root=2*sqrt(k*(k-d)), hi=2*k-d+root, lo=d*d/hi;
 const m=(r*r+r+2);
 function Sx(x){
  const t2=x===0?0:(x+d)*(x+d)/(4*x), a=t2-1;
  let eps=8*pi;
  for(const [Q,q,f] of triples){
   // Keep exact rank-1 inverse and a stable scaled form at singular boundary.
   const g=Math.max(0,1-a*f);
   const M=(i,j)=>g*Q[i][j]+a*q[i]*q[j];
   for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
    let c=-M(i,j)/sqrt(M(i,i)*M(j,j));c=Math.max(-1,Math.min(1,c));
    eps-=Math.acos(c);
   }
  }
  return (r*r+3-x)*eps/(8*sqrt(x*Math.max(1e-100,2-t2)));
 }
 return {r,d,lo,hi,m,Sx};
}

function SxPart(x,r,group){
 const d=1-r*r,t2=x===0?0:(x+d)*(x+d)/(4*x), a=t2-1;
 let eps=(2*group.length)*pi;
 for(const k of group){
  const [Q,q,f]=triples[k],g=Math.max(0,1-a*f);
  const M=(i,j)=>g*Q[i][j]+a*q[i]*q[j];
  for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
   let c=-M(i,j)/sqrt(M(i,i)*M(j,j));c=Math.max(-1,Math.min(1,c));
   eps-=Math.acos(c);
  }
 }
 return (r*r+3-x)*eps/(8*sqrt(x*Math.max(1e-100,2-t2)));
}

function makeAction(group,L=.055,N=2048){
 const step=L/N, p=new Float64Array(2*N+1), dp=new Float64Array(2*N+1);
 for(let i=-N;i<=N;i++)dp[N+i]=SxPart(4+i*step,1,group);
 for(const s of [1,-1])for(let i=1;i<=N;i++){
  let j=N+s*i,k=j-s,m=4+s*(i-.5)*step;
  p[j]=p[k]+s*step*(dp[k]+4*SxPart(m,1,group)+dp[j])/6;
 }
 return x=>{
  let q=(x-4)/step+N, j=Math.floor(q),t=q-j;
  if(j<0||j>=2*N)throw Error("outside analytic window");
  return (1+2*t)*(1-t)**2*p[j]+(3-2*t)*t*t*p[j+1]+t*(1-t)**2*step*dp[j]-t*t*(1-t)*step*dp[j+1];
 };
}
const U=8,W=7, phi=w=>Math.exp(-w*w/2)/sqrt(2*pi);
function window(u){const a=Math.abs(u)/U;return a>=1?0:a<.75?1:(1+Math.cos(4*pi*(a-.75)))/2;}
function integrateGlued(H,lam,balanced,Nu=5000,Nw=256){
 const g=balanced?[[0,3],[1,2]]:[[0,1],[2,3]], L=makeAction(g[0]),R=makeAction(g[1]),eta=Math.cbrt(H), sig=lam*eta**2;
 let real=0,imag=0,target=0, q=balanced?0:pi/32;
 const wg=Array.from({length:Nw+1},(_,j)=>{
   let w=-W+2*W*j/Nw;
   return [w,((j===0||j===Nw)?1:j%2?4:2)*phi(w)*2*W/(3*Nw)];
 });
 for(let i=0;i<=Nu;i++){
  let u=-U+2*U*i/Nu, z=4+eta*u,weight=(i===0||i===Nu?1:i%2?4:2)*window(u)*2*U/(3*Nu);
  target+=weight*Math.cos(u*u*u/3)*Math.exp(-((q*lam*u)**2)/2);
  if(weight===0)continue;
  if(lam===0){let t=(L(z)+R(z))/H;real+=weight*Math.cos(t);imag+=weight*Math.sin(t);continue;}
  for(const [w,m] of wg){
   let t=(L(z+sig*w/2)+R(z-sig*w/2))/H;real+=weight*m*Math.cos(t);imag+=weight*m*Math.sin(t);
  }
 }
 return {real,imag,target,eta,sig};
}
for(let bal of [false,true])for(let H of [1e-7,1e-9])for(let a of [0,4,10]){
 console.log("actual soft gluing",bal,H,a,integrateGlued(H,a,bal));
}

for(const g of [[[0,1],[2,3]],[[0,3],[1,2]]]){
  const r=1,s=setup(r);
  function domain(G){
   const k=1+1/Math.max(...G.map(i=>triples[i][2])), d=1-r*r;
   const hi=2*k-d+2*sqrt(k*(k-d));return [(d*d)/hi,hi];
  }
  let A=domain(g[0]),B=domain(g[1]),J=[Math.max(A[0],B[0]),Math.min(A[1],B[1])];
  let err=0;for(let j=1;j<512;j++){let x=J[0]+(J[1]-J[0])*j/512;err=Math.max(err,Math.abs(SxPart(x,r,g[0])+SxPart(x,r,g[1])-s.Sx(x)));}
  if(err>1e-12||Math.abs(J[1]-208/51)>1e-13)throw Error('matching');
  const h=1e-5, hs=g.map(G=>(SxPart(4+h,r,G)-SxPart(4-h,r,G))/(2*h));
  console.log('gluing full domain and derivative check',g,A,B,J,err,'half-hessians',hs);
}

