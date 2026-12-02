"use strict";
const calc=function calc(){
 const N=4,twopi=2*Math.PI,rows=[];
 for(const eta of [0,.1,1]){
  let zero=0,minPositive=1e9,max=0,metricAtZero=[];
  for(let a=0;a<N;a++)for(let b=0;b<N;b++)for(let c=0;c<N;c++){
    const k=[a,b,c].map(x=>twopi*x/N);
    for(const [i,j] of [[0,1],[0,2],[1,2]]){
      const l=3-i-j;
      const ci=4*Math.sin(k[i]/2)**2,cj=4*Math.sin(k[j]/2)**2,cl=4*Math.sin(k[l]/2)**2;
      // Add transverse differences for both bond fields (perpendicular to own bond).
      const A=4+ci+eta*(cj+cl),B=4+cj+eta*(ci+cl);
      const off=4*Math.abs(Math.cos(k[i]/2)*Math.cos(k[j]/2));
      const lo=(A+B-Math.hypot(A-B,2*off)),hi=(A+B+Math.hypot(A-B,2*off)); // Hessian factor 2
      for(const ev of [lo,hi]){if(Math.abs(ev)<1e-10){zero++;metricAtZero.push([a,b,c,i,j])}else minPositive=Math.min(minPositive,ev);max=Math.max(max,ev);if(ev< -1e-10)throw Error("negative")}
    }
  }
  if(zero!==(eta?3:3*N))throw Error("zero count");
  rows.push({eta,zero_modes:zero,min_positive:minPositive,max,zero_wavevectors:metricAtZero});
 }
 return {period:N,dimension:6*N**3,rows,uniform_metric_shear_hessian:16,uniform_rotation_hessian:0,scope:"Constructed orthogonality-complement frame stiffness, not information-derived gravity; metric Gram change is symmetric part, gapped at zero momentum. Rotations and subsystem flat bands are not helicity two."}
};
console.log(JSON.stringify(calc(),null,2));
