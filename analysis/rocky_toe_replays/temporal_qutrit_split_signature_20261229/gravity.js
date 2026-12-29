// node replay.js; deterministic RK4 on the normalized two-site source/spin comparator
function run(d,spin) {
 let r=new Float64Array(2*d), i=new Float64Array(2*d); r[0]=1;
 const F=.5, hop=.35, dt=.0005, steps=8000;
 const w=Array.from({length:d-1},(_,n)=>Math.sqrt(n+1)*(spin?Math.sqrt(1-n/(d-1)):1));
 function deriv(rr,ii) {
  const dr=new Float64Array(2*d),di=new Float64Array(2*d);
  for(let s=0;s<2;s++)for(let n=0;n<d;n++){
   let a=s*d+n,b=(1-s)*d+n,f=F*(1-2*s);
   let hr=n*rr[a]+hop*rr[b]+f*((n?w[n-1]*rr[a-1]:0)+(n<d-1?w[n]*rr[a+1]:0));
   let hi=n*ii[a]+hop*ii[b]+f*((n?w[n-1]*ii[a-1]:0)+(n<d-1?w[n]*ii[a+1]:0));
   dr[a]=hi;di[a]=-hr;
  }return [dr,di]
 }
 let plus=(x,y,s)=>Float64Array.from(x,(v,a)=>v+s*y[a]);
 for(let t=0;t<steps;t++){
  let a=deriv(r,i),b=deriv(plus(r,a[0],dt/2),plus(i,a[1],dt/2)),c=deriv(plus(r,b[0],dt/2),plus(i,b[1],dt/2)),e=deriv(plus(r,c[0],dt),plus(i,c[1],dt));
  for(let k=0;k<2*d;k++){r[k]+=dt*(a[0][k]+2*b[0][k]+2*c[0][k]+e[0][k])/6;i[k]+=dt*(a[1][k]+2*b[1][k]+2*c[1][k]+e[1][k])/6}
 }
 let p=[0,0], nr=0, cr=0,ci=0;
 for(let n=0;n<d;n++){for(let s=0;s<2;s++){let a=s*d+n,pr=r[a]**2+i[a]**2;p[s]+=pr;nr+=n*pr}cr+=r[n]*r[d+n]+i[n]*i[d+n];ci+=i[n]*r[d+n]-r[n]*i[d+n]}
 console.assert(Math.abs(p[0]+p[1]-1)<1e-9)
 return {d,spin,prob:p[1],purity:p[0]**2+p[1]**2+2*(cr**2+ci**2),N:nr,norm:p[0]+p[1]};
}
const out=[3,7,17,31,67,131].map(d=>run(d,true));out.push(run(100,false));console.log(JSON.stringify(out,null,2));

