// node fcc_regular_scattering_obstruction.js
const kap=1/4,m2=1,L=12,N=L**3/2;
const sub=(p,r)=>p.map((x,i)=>x-r[i]);
const sum=(p,r)=>p.map((x,i)=>x+r[i]);
const cross=(u,v)=>[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];
function band(p){
 const [x,y,z]=p, c=p.map(Math.cos),s=p.map(Math.sin);
 const D=m2+4*kap*(3-c[0]*c[1]-c[0]*c[2]-c[1]*c[2]); const E=Math.sqrt(D);
 const Q=[0,1,2].map(i=>2*kap*s[i]*(c[(i+1)%3]+c[(i+2)%3]));
 const gradQx=[2*kap*c[0]*(c[1]+c[2]),-2*kap*s[0]*s[1],-2*kap*s[0]*s[2]];
 return {p,D,E,Q,gradQx,v:Q.map(v=>v/E),filter:(4-D)/3};
}
const err=(x,y)=>Math.abs(x-y);
function assert(b,msg){if(!b)throw Error(msg);}
function quartet(a){
 const vals=[[a,0,a],[0,a,0],[0,a,a],[a,0,0]].map(band);
 const [p,r,f,g]=vals,tr=sub(sum(p.p,r.p),sum(f.p,g.p));
 const energyErr=p.E+r.E-f.E-g.E, dq=f.Q[0]+g.Q[0]-p.Q[0]-r.Q[0];
 const M=p.filter*r.filter*f.filter*g.filter;
 const V= M/(4*N*Math.sqrt(p.E*r.E*f.E*g.E));
 const fdJac=sub(p.v,r.v), gdJac=sub(f.v,g.v);
 assert(tr.every(x=>x===0)&&err(energyErr,0)<1e-14,"on-shell normal collision");
 assert(Math.hypot(...fdJac)>0.1&&Math.hypot(...gdJac)>0.1,"incoming/outgoing regular");
 return {a,D:vals.map(x=>x.D),filter:vals.map(x=>x.filter),dq,V,comm:-dq*V,
  vertexRatio:M,gradientDifference:sub(p.gradQx,r.gradQx),velocityDifference:fdJac,
  cross:cross(sub(p.gradQx,r.gradQx),fdJac)};
}
const A=quartet(Math.PI/2), B=quartet(Math.PI/3);
assert(err(A.dq,.5)<1e-14 && Math.abs(A.V)<1e-16,"filtered old quartet");
assert(err(A.cross[0],-1/(2*Math.sqrt(3)))<1e-14 && err(A.cross[2],1/(2*Math.sqrt(3)))<1e-14, "analytic wedge witness");
assert(err(B.vertexRatio,25/324)<1e-14 && err(B.dq,Math.sqrt(3)/8)<1e-14, "new bright quartet");
assert(err(B.V,25/(648*N*Math.sqrt(22)))<1e-14 &&Math.abs(N*B.comm)>1e-3,"nonzero filtered commutator");
console.log(JSON.stringify({L,N,old:A,new:B},null,2));

