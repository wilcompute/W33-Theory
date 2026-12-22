console.log(JSON.stringify((()=>{
let out=[];
for(const e of [.5,.25,.125,.0625])for(const n of [6,10]){
 const V=.375*e*e, J=4*n*n+1;let a=Array(2*n+1).fill(0);a[n]=1;
 function L(a,i){return (V-4*(i-n)**2)*a[i]-V/2*((a[i-1]??0)+(a[i+1]??0));}
 for(let j=0;j<20000;j++){let b=a.map((x,i)=>J*x+L(a,i));a=b.map(x=>x/b[n]);}
 const l=L(a,n), H2=4*l/9;
 let min=Infinity,err=0;
 for(let j=0;j<512;j++){
  let z=j*Math.PI/256,u=0,up=0,upp=0;
  a.forEach((x,i)=>{let k=2*(i-n);u+=x*Math.cos(k*z);up-=k*x*Math.sin(k*z);upp-=k*k*x*Math.cos(k*z);});
  min=Math.min(min,u);const bp=(2/3)*up/u,bpp=(2/3)*(upp/u-(up/u)**2);
  err=Math.max(err,Math.abs(-4*bpp-6*bp*bp-2*(e*Math.sin(z))**2+6*H2));
 }
 if(err>1e-11||min<=0)throw Error('constraint or positivity');
 out.push({epsilon:e,cutoff:n,H2,quartic:(H2-e*e/6)/e**4,residual:err,min});
}
return out;
})(),null,2));
