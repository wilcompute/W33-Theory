"use strict";
const calc=function calc(){
 const L=128,V=L**3,pi=Math.PI,q=Array.from({length:L},(_,i)=>2*Math.sin(pi*i/L)),r=q.map(x=>x*x);
 function weights(w,type,axis){
  let f=Array.from({length:w},(_,j)=>{let x=(j+.5)/w;return type==="haar"?(axis===0?(x<.5?1:-1):1):Math.sin(pi*x)**2*(axis===0?Math.sin(2*pi*x):1)});
  let n=Math.sqrt(f.reduce((s,x)=>s+x*x,0));f=f.map(x=>x/n);
  return Array.from({length:L},(_,k)=>{let a=0,b=0;for(let j=0;j<w;j++){let t=2*pi*k*j/L;a+=f[j]*Math.cos(t);b+=f[j]*Math.sin(t)}return (a*a+b*b)/L})
 }
 let rows=[];
 for(let type of ["haar","smooth"])for(let w of [4,8,16,32,64]){
  let x=weights(w,type,0),y=weights(w,type,1),norm=0,vq=0,vp=0,ct=0;
  for(let i=0;i<L;i++)for(let j=0;j<L;j++)for(let k=0;k<L;k++){let R=r[i]+r[j]+r[k];if(!R)continue;let py=r[j]/R,pz=r[k]/R;
   // e=diag(0,1,-1)/sqrt2; || TT(e)||² = tr(e P e P)-tr(P e)^2/2.
   let tt=((1-py)**2+(1-pz)**2-2*py*pz)/2-(py-pz)**2/4;
   let W=x[i]*y[j]*y[k]*tt;let om=Math.sqrt(2*R);norm+=W;vq+=W/(2*om);vp+=W*om/2;
  }
  vq/=norm;vp/=norm;let nu=Math.sqrt(vq*vp),lambda=(nu-.5)/(nu+.5),unsqueezedN=(vq+vp-1)/2,squeeze=Math.pow(vp/vq,.25);
  if(nu<.5-1e-10)throw Error("uncertainty");
  rows.push({type,w,projectedNormSquared:norm,vq,vp,nu,squeeze,unsqueezedN,squeezedN:nu-.5,tail9:Math.pow(lambda,9),tail27:Math.pow(lambda,27)})
 }
 return {L,rows,scope:"Gaussian TT-projected normalized single canonical wavepacket in supplied real free graviton vacuum, A rescaled to identity. Exact Fourier sum numerically, optimal single-mode squeeze yields thermal reduced state. Smooth windows not orthonormal complete basis; TT projection nonlocal; no full interacting register or state convergence."}
};
console.log(JSON.stringify(calc(),null,2));
