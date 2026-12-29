const result=(function(){
const assert=(x,m)=>{if(!x)throw Error(m)};
function spectrum(K,U,shift,N=60){
  const diag=Array.from({length:2*N+1},(_,j)=>2*U*(j-N-shift)**2);
  function count(E){let c=0,p=diag[0]-E;for(let j=0;j<diag.length;j++){if(j)p=diag[j]-E-K*K/(4*(Math.abs(p)<1e-15?(p<0?-1e-15:1e-15):p));if(p<0)c++;}return c;}
  let lo=-K-1,hi=2*U+1;for(let i=0;i<100;i++){const mid=(lo+hi)/2;if(count(mid)>0)hi=mid;else lo=mid;}return (lo+hi)/2;
}
const Klist=[0,.3,1,3,8,15,30],diamond=Klist.map(K=>{let e=spectrum(K,1,0),e1=spectrum(K,1,.5); return {K,neutral:e,charged:e1+.5,staticGap:e1+.5-e,transverse:e1-e,cutoffDiff:Math.abs(e-spectrum(K,1,0,30))+Math.abs(e1-spectrum(K,1,.5,30))};});
function native(L,r){
const links=Array.from({length:7},(_,i)=>[i+1&1,(i+1>>1)&1,(i+1>>2)&1]); const l=new Float64Array(14);let G=0, sum=0,max=0, D=new Float64Array(7);
for(let a=0;a<L;a++)for(let b=0;b<L;b++)for(let c=0;c<L;c++){if(!a&&!b&&!c)continue;let q=[a,b,c].map(x=>2*Math.PI*x/L),ph=links.map(d=>d.reduce((s,x,j)=>s+x*q[j],0)), w=2*ph.reduce((s,x)=>s+1-Math.cos(x),0); let z=q[0]*r;G+=2*(1-Math.cos(z))/w;
for(let j=0;j<7;j++){
l[2*j]+=(1-Math.cos(ph[j])-Math.cos(z)+Math.cos(z+ph[j]))/w;
l[2*j+1]+=(1-Math.cos(ph[j])-Math.cos(z)+Math.cos(z-ph[j]))/w;
D[j]+=2*(1-Math.cos(ph[j]))/w;
}
}
const n=L**3;G/=n;for(let j=0;j<14;j++){l[j]/=n;sum+=l[j];max=Math.max(max,Math.abs(l[j]));}for(let j=0;j<7;j++)D[j]/=n;
return {L,r,G,sourceFlux:[...l],sourceSum:sum,sourceDist2:[...l].reduce((s,x)=>s+(x-Math.round(x))**2,0),maxSourceFlux:max,adjacentEffectiveResistance:[...D],globalBound:Math.max(...D)};
}
const rows=[8,16,32,48,64].map(L=>native(L,L/4));for(let r of rows){assert(Math.abs(r.sourceSum-1)<1e-10,'Gauss');assert(r.globalBound<1/3,'triangle bound');}
for(let r of diamond)assert(r.transverse>=-1e-12,'diamagnetism');
function contrast(K,m=6,U=1){if(K===0)return {C:1,invC2:1};let tau=Math.PI/(2*Math.sqrt(K*m*U)),a=Math.PI**2/(2*U*tau),s=1;for(let j=1;j<30;j++)s+=2*Math.exp(-((2*j-1)**2)*a);let logC=2*K*m*tau+a+Math.log(s);return {tau,logC,invC2:Math.exp(-2*logC)};}
const bounds=[.3,1,3,8,10].map(K=>({K,...contrast(K),pointTransferBound:contrast(K).invC2/14}));
const out={diamond,rows,bounds};return out;
})();
console.log(JSON.stringify(result,null,2));

