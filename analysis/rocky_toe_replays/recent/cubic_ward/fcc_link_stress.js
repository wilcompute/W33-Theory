const B=[[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1]];
const dot=(p,q)=>p.reduce((s,x,i)=>s+x*q[i],0);
const sub=(p,q)=>p.map((x,i)=>x-q[i]);
const E=(p,k,m)=>Math.sqrt(m*m+2*k*B.reduce((x,a)=>x+1-Math.cos(dot(p,a)),0));
const Q=(p,k)=>[0,1,2].map(i=>k*B.reduce((x,a)=>x+a[i]*Math.sin(dot(p,a)),0));
function vertex(p,r,k,m) {
 const e=E(p,k,m),f=E(r,k,m),den=Math.sqrt(e*f),q=sub(p,r);
 const s=B.map(a=>Math.sin(dot(p,a)/2)),t=B.map(a=>Math.sin(dot(r,a)/2));
 const c=B.map(a=>Math.cos(dot(p,a)/2)),d=B.map(a=>Math.cos(dot(r,a)/2));
 const h=(e*f+m*m+4*k*B.reduce((x,a,i)=>x+Math.cos(dot(q,a)/2)*s[i]*t[i],0))/(2*den);
 const j=B.map((a,i)=>k/den*(f*d[i]*s[i]+e*c[i]*t[i]));
 return {h,j,err:(e-f)*h-B.reduce((x,a,i)=>x+2*Math.sin(dot(q,a)/2)*j[i],0)};
}
const samples=[];
for(const a of [.14,.35,.64,1.01])for(const z of [.18,.44,.77])for(const h of [.23,.47])for(const sign of [-1,1])for(const m of [0.8,1.2]){
 const k=.71, p=[a,sign*h,z],r=[-sign*h,a-z,.35]; samples.push(vertex(p,r,k,m).err);
}
const quartet=(a,z,k,m)=>{const p=[a,0,z],q=[0,a,0],r=[0,a,z],s=[a,0,0];
const actual=Q(r,k).map((v,i)=>v+Q(s,k)[i]-Q(p,k)[i]-Q(q,k)[i]);
return {a,z,k,m,shells:[E(p,k,m)-E(r,k,m),E(q,k,m)-E(s,k,m)],actual,target:2*k*Math.sin(a)*(1-Math.cos(z))};};
console.log({samples:samples.length,energyWardMax:Math.max(...samples.map(Math.abs)),quartets:[quartet(Math.PI/3,Math.PI/3,1,1),quartet(.001,.001,1,1)]});
