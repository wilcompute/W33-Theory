console.log(JSON.stringify((()=>{
// Exact rational boost algebra for triangular link curvature.
const gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a;
const q=(a,b=1n)=>{let g=gcd(a,b);return [a/g*(b<0n?-1n:1n),(b<0n?-b:b)/g]};
const A=([a,b],[c,d])=>q(a*d+c*b,b*d), M=([a,b],[c,d])=>q(a*c,b*d), D=([a,b],[c,d])=>q(a*d,b*c), neg=([a,b])=>[-a,b], Z=q(0n), O=q(1n);
const dot=(a,b)=>a.map((x,i)=>M(x,i===0?neg(b[i]):b[i])).reduce(A,Z);
const n0=[O,Z,Z]; const go=(v,p,r)=>{const k=D(dot(v,r),A(O,neg(dot(p,r))));return v.map((x,i)=>A(x,M(k,A(p[i],r[i]))));};
let checks=0,example;
for(let k=2n;k<=50n;k++){
 const c=q(k*k+1n,k*k-1n),s=q(2n*k,k*k-1n),p=[c,s,Z],r=[c,Z,s];
 let e1=[Z,O,Z],e2=[Z,Z,O];
 let u=go(go(go(e1,n0,p),p,r),r,n0),w=go(go(go(e2,n0,p),p,r),r,n0);
 const c0=q(k**4n-1n,k**4n+1n),s0=q(2n*k*k,k**4n+1n);
 if(String(u)!==String([Z,c0,neg(s0)])||String(w)!==String([Z,s0,c0])||String(dot(u,w))!==String(Z)||String(dot(u,u))!==String(O))throw Error('holonomy');
 if(k===3n)example=[u,w].map(v=>v.map(x=>x.join('/')));
 checks+=4;
}
return {checks,example};
})(),null,2));
