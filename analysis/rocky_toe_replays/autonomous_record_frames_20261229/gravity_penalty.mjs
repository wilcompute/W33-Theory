// Six-component positive constraint-penalty comparator; node gravity_penalty.mjs.
const assert=(p,m)=>{if(!p)throw Error(m)};
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const scl=(a,s)=>a.map(x=>x*s);
const sub=(a,b)=>a.map((x,i)=>x-b[i]);
const add=(a,b)=>a.map((x,i)=>x+b[i]);
const outer=(a,b)=>a.flatMap(x=>b.map(y=>x*y));
const norm=a=>Math.sqrt(dot(a,a)),unit=a=>scl(a,1/norm(a));
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const I=[1,0,0,0,1,0,0,0,1],mv=(A,v)=>[dot(A.slice(0,3),v),dot(A.slice(3,6),v),dot(A.slice(6,9),v)];
const applyC=(h,k)=>{const c=sub(outer(k,k),scl(I,dot(k,k)));return scl(c,dot(c,h));}
const applyD=(p,k)=>{const v=mv(p,k);return scl(add(outer(v,k),outer(k,v)),.5);}
let checks=0,maxResidual=0;const cases=[];
for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let c=-2;c<=2;c++){
 if(a===0&&b===0&&c===0)continue;
 const n=unit([a,b,c]),u=unit(cross(n,Math.abs(n[0])<.8?[1,0,0]:[0,1,0])),v=cross(n,u);
 const basis=[
 scl(sub(outer(u,u),outer(v,v)),1/Math.sqrt(2)),
 scl(add(outer(u,v),outer(v,u)),1/Math.sqrt(2)),
 scl(add(outer(n,u),outer(u,n)),1/Math.sqrt(2)),
 scl(add(outer(n,v),outer(v,n)),1/Math.sqrt(2)),
 scl(add(outer(u,u),outer(v,v)),1/Math.sqrt(2)),outer(n,n)
 ];
 for(let d of [.05,.15,.6]){
  const k=scl(n,d),q=dot(k,k),aC=[0,0,0,0,2*q*q,0],aD=[0,0,q/2,q/2,0,q];
  for(let i=0;i<6;i++){
   const er=norm(sub(applyC(basis[i],k),scl(basis[i],aC[i])))+norm(sub(applyD(basis[i],k),scl(basis[i],aD[i])));
   assert(er<1e-12,"constraint eigen");maxResidual=Math.max(maxResidual,er);checks++;
  }
 }
}
const alpha=5,beta=7,c=1;
for(const L of [8,16,32,64,128,256,512]){
 const k=2*Math.PI/L,q=k*k,omega=[c*k,c*k,c*k*Math.sqrt(1+beta*q/2),c*k*Math.sqrt(1+beta*q/2),Math.sqrt(c*c*q+2*alpha*q*q),c*k*Math.sqrt(1+beta*q)];
 cases.push({L,omega,ratio:omega.map(x=>x/k),alphaForUnitGap:(1-c*c*q)/(2*q*q),betaVectorForUnitGap:2*(1-c*c*q)/(c*c*q*q)});
}
console.log(JSON.stringify({checks,maxResidual,alpha,beta,c,cases},null,2));
