const abs=n=>n<0n?-n:n;function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);let t=gcd(n,d);return [n/t,d/t]};
const add=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const mul=(x,y)=>Q(x[0]*y[0],x[1]*y[1]);
const inv=x=>Q(x[1],x[0]);const gt=(x,y)=>x[0]*y[1]>x[1]*y[0];
const pow=(x,n)=>Q(x[0]**BigInt(n),x[1]**BigInt(n));
const f=x=>Number(x[0])/Number(x[1]);
function exactSW(v0,v1,v4,Delta=Q(1),N=16){
 let v=Array(N+1).fill(Q(0)), S=[Q(0)]; v[0]=v0;v[1]=v1;v[4]=v4;
 for(let k=1;k<=N;k++){
  let s=mul(v[k],inv(Delta));S[k]=s;let vv=[...v];
  for(let j=k+1;j<=N;j++){
   let fac=1n, p=Q(1);
   for(let n=1;n*k<=j;n++){
    fac*=BigInt(n);p=mul(p,mul(Q(4*(j-(n-1)*k+1)),s));
    vv[j]=add(vv[j],mul(v[j-n*k],mul(p,Q(1n,fac))));
   }
  }
  v=vv;
 }
 const C=2*(2*N+4);let r=Q(1),l=0;
 const activity=x=>S.reduce((a,s,k)=>add(a,mul(mul(s,pow(x,k)),Q(2n**BigInt(2*k+1)))),Q(0));
 while(gt(mul(Q(2*C),activity(r)),Q(1))){r=mul(r,Q(1,2));l++;}
 const A=mul(Q(16),add(add(v0,mul(r,v1)),mul(pow(r,4),v4)));
 const R=g=>mul(A,mul(pow(mul(g,inv(r)),N+1),inv(add(Q(1),mul(Q(-1),mul(g,inv(r)))))));
 const B=g=>mul(inv(Delta),v.reduce((a,x,k)=>k?add(a,mul(mul(x,pow(g,k)),Q(4*(k+1)))):a,Q(0)));
 return {v, l, A, R, B};
}
let z=exactSW(Q(1),Q(6),Q(5,64));
let g=Q(1n,2n**60n), j=mul(Q(5,64),pow(g,4));
let ratio=mul(z.R(g),inv(pow(j,3)));
if(!gt(Q(1,1000000),ratio)) throw Error("target missed");
console.log({rExponent:z.l, remainderOverJ3:f(ratio), heavy:f(z.B(g))});
