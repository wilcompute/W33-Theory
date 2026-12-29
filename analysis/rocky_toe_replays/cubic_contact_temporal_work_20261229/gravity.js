// Standalone exact-symbol replay (all represented integer magnitudes safely small).
const add=(...A)=>A[0].map((r,i)=>r.map((_,j)=>A.reduce((s,a)=>s+a[i][j],0)));
const mul=(s,A)=>A.map(r=>r.map(v=>s*v));
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const outer=(a,b)=>a.map(x=>b.map(y=>x*y));
const mv=(A,d)=>A.map(r=>dot(r,d));
const tr=A=>A.reduce((s,r,i)=>s+r[i],0);
const norm=A=>A.reduce((s,r)=>s+dot(r,r),0);
const I=[[1,0,0],[0,1,0],[0,0,1]];
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const curl=(d,A)=>[0,1,2].map(i=>[0,1,2].map(j=>cross(d,A.map(r=>r[j]))[i]));
const B=(d,h)=>{let k2=dot(d,d),v=mv(h,d),t=tr(h);return add(mul(-k2,h),outer(d,v),outer(v,d),mul(-t,outer(d,d)),mul(k2*t-dot(d,v),I))};
let tests=0;
for(let x=-2;x<=2;x++)for(let y=-2;y<=2;y++)for(let z=-2;z<=2;z++){
 let d=[x,y,z],k=dot(d,d);if(!k)continue;
 // R gauge shift: r=d d^T - k I, twice trace reversal is 2 d d^T.
 const r=add(outer(d,d),mul(-k,I));
 if(norm(curl(d,add(mul(2,r),mul(-tr(r),I))))!==0)throw Error('p gauge');
 for(let i=0;i<3;i++){
  const e=I[i],g=add(outer(d,e),outer(e,d));
  if(norm(B(d,g))!==0)throw Error('h gauge');
 }
 let a=cross(d,I.find(e=>dot(cross(d,e),cross(d,e))>0)),b=cross(d,a);
 let V=add(mul(k,outer(a,a)),mul(-1,outer(b,b))),W=add(outer(a,b),outer(b,a));
 for(let h of [V,W]){
  if(tr(h)||norm([mv(h,d)])||norm(h)===0)throw Error('TT');
  if(norm(add(B(d,h),mul(k,h)))!==0||norm(curl(d,h))!==k*norm(h))throw Error('TT stiffness');
 }
 tests++;
}
let contacts=0;
for(let k=1;k<=8;k++)for(let rho=-3;rho<=3;rho++)for(let j=-3;j<=3;j++){
 // denominator-cleared static h=k^(-2)rho diag(1,1,0), p=k^(-1)j(xz+zx)
 let d=[0,0,k],h=[[rho,0,0],[0,rho,0],[0,0,0]],p=[[0,0,j],[0,0,0],[j,0,0]];
 if(norm(B(d,h))!==2*k**4*rho**2||norm(curl(d,p))!==k*k*j*j)throw Error('contact');
 contacts++;
}
let jet=0;
for(let a=0;a<3;a++)for(let i=0;i<3;i++)for(let j=i;j<3;j++){
 const T=(u,v,w)=>u===a&&((v===i&&w===j)||(v===j&&w===i))?1:0;
 const twiceG=(u,v,w)=>T(u,v,w)+T(v,u,w)-T(w,u,v);
 for(let u=0;u<3;u++)for(let v=0;v<3;v++)for(let w=0;w<3;w++){
  if(twiceG(u,v,w)+twiceG(u,w,v)!==2*T(u,v,w))throw Error('jet');
 }jet++;
}
console.log(JSON.stringify({nonzeroDerivativeDirections:tests,staticContactTests:contacts,surjectiveFirstJetBasis:jet,positiveVacuumExponent:3,dispersion:[.4,.2,.1,.05].map(k=>({k,omega:(2*Math.sin(k))**3,omegaOverK:(2*Math.sin(k))**3/k}))},null,2));

