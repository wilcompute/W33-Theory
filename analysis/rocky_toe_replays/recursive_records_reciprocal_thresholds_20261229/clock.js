// Self-contained Node / JS replay. No dependencies.
const assert=(v,m='assertion failed')=>{if(!v)throw Error(m)};
const C=(r,i=0)=>[r,i], add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],scale=(a,x)=>[a[0]*x,a[1]*x],conj=a=>[a[0],-a[1]],abs2=a=>a[0]**2+a[1]**2,ph=x=>[Math.cos(x),Math.sin(x)];
const s0=1/6, roots=[(s0+Math.sqrt((4-s0*s0)/3))/2,(s0-Math.sqrt((4-s0*s0)/3))/2];
assert(Math.abs(roots.reduce((s,r)=>s+r*(1-r*r),0))<1e-14);
const echo=[],single=[{u:0,v:0,r:-1/3}];
for(let u=0;u<2;u++)for(let v=0;v<2;v++)for(const r of roots)echo.push({u,v,r:(-1)**(u+v)*r});
function amp(b,p,q,e){
 const P=p^b.u,Q=q^b.v,r=b.r,g0=Math.sqrt(1-r*r)/2,d=r*(1+e.dFrac)+e.dAdd;
 const A=add(C(P*(1+e.p)),scale(ph(2*Math.PI/3+e.phase),Q*(1+e.q)));
 const O=Math.hypot(d,2*g0*Math.sqrt(abs2(A))), t=2*Math.PI*(1+e.time);
 if(!O)return [C(1),C(0)];
 const z=ph(-d*t/2), sn=Math.sin(O*t/2),cs=Math.cos(O*t/2);
 return [mul(z,C(cs,d/O*sn)),mul(mul(z,A),C(0,-2*g0/O*sn))];
}
const zero={dFrac:0,dAdd:0,p:0,q:0,phase:0,time:0};
function states(buses,e){
 return [0,1,2,3].map(i=>{
  let a=[C(1)];
  for(const b of buses){const [f,l]=amp(b,i>>1,i&1,e); a=[...a.map(v=>mul(v,f)),...a.map(v=>mul(v,l))];}
  return a;
 });
}
function target(buses){return states(buses,zero).map(a=>a[0]);}
function entangle(t){return mul(mul(t[0],t[3]),conj(mul(t[1],t[2])))}
for(const b of [echo,single])assert(abs2(add(entangle(target(b)),scale(ph(2*Math.PI/3),-1)))<1e-25);
function evaluate(buses,e,noise){
 const a=states(buses,e),t=target(buses),N=2**buses.length;let success=0,numerator=0,leakAccepted=0;
 for(let l=0;l<N;l++){
  let weight=1;if(noise!==null){const k=l.toString(2).replace(/0/g,'').length;weight=noise**k*(1-noise)**(buses.length-k);}
  let sum=C(0),prob=0;
  for(let b=0;b<4;b++){const v=mul(a[b][l],conj(t[b]));sum=add(sum,v);prob+=abs2(v)/4;}
  let overlap=abs2(sum)/16;
  success+=weight*prob;numerator+=weight*overlap;if(l)leakAccepted+=weight*prob;
 }
 return {success,infidelity:1-numerator/success,falseAccept:leakAccepted/success};
}
let rows=[];
for(const k of Object.keys(zero)){
 const v=.001,e={...zero,[k]:v}; const U=states(echo,e).map(a=>a[0]),t=target(echo);
 const angles=U.map((a,i)=>{const z=mul(a,conj(t[i]));return Math.atan2(z[1],z[0]);});
 const spread=Math.max(...angles)-Math.min(...angles);
 rows.push({k,phaseSpread:spread,echo:evaluate(echo,e,0),single:evaluate(single,e,0)});
 assert(spread<2e-5);
}
const combined=[];
for(const v of [.03,.01,.003,.001]){
 const e={dFrac:v,dAdd:-v,p:v,q:-.4*v,phase:v,time:.6*v};
 combined.push({v,echo:evaluate(echo,e,0),single:evaluate(single,e,0),noisyEcho:evaluate(echo,e,.001),unheraldedEcho:evaluate(echo,e,null)});
}
assert(combined.at(-1).echo.infidelity<combined.at(-1).single.infidelity/100);
console.log(JSON.stringify({roots,moment:roots.reduce((s,r)=>s+r*(1-r*r),0),target:target(echo),rows,combined},null,2));

