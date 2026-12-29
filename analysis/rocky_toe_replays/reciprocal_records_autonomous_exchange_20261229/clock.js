// Node.js exact counter identities and floating operational-clock replay.
const assert=(x,m)=>{if(!x)throw Error(m)};
const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],
 a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],
 a[0]*b[2]+a[2]*b[0]+a[3]*b[1]-a[1]*b[3],
 a[0]*b[3]+a[3]*b[0]+a[1]*b[2]-a[2]*b[1]];
const add=(a,b)=>a.map((x,i)=>x+b[i]);
const scale=(a,c)=>a.map(x=>x*c);
function base(k){
 const [a,b,c]=k.map(Math.cos),[x,y,z]=k.map(Math.sin);
 return [[a*b*c,x*b*c,y*c,z],
 [[-x*b*c,a*b*c,0,0],[-a*y*c,-x*y*c,b*c,0],[-a*b*z,-x*b*z,-y*z,c]]];
}
function clock(m,k,start=0) {
 const L=m**3+1,D=m**3-m;
 let h=[1,0,0,0],g=Array.from({length:3},()=>[0,0,0,0]),r=start,n=0,c3=0;
 do {
  let c=r===L-1?-m:1;
  const [b,db]=base(scale(k,c/D));
  g=g.map((v,j)=>add(mul(b,v),mul(scale(db[j],c/D),h)));
  h=mul(b,h);r=(r+1)%L;n+=c;c3+=c**3;
 }while(r!==start);
 assert(n===D&&c3===0,"debt balance");
 return [h[0],...g.map(x=>x[0])];
}
function E(m,k,r=0){const[d,...g]=clock(m,k,r);return 1-d*d-g.reduce((s,x)=>s+x*x,0)}
const dir=[1,2,3].map(x=>x/Math.sqrt(14));
for(const m of [2,3,4,5]){
 const L=m**3+1,D=m**3-m;
 for(const q of [.4,.2,.1]){
  const k=scale(dir,q),a=clock(m,k);
  for(let r=0;r<L;r++)assert(clock(m,k,r).every((x,i)=>Math.abs(x-a[i])<3e-13),"cyclic trace derivative");
  const axis=E(m,[q,0,0]);assert(Math.abs(axis)<3e-13,"axis");
  let d=a[0],mu=.3,den=Math.sqrt(1-Math.cos(mu)**2*d*d);
  let rate=Math.sin(mu)/den,v=a.slice(1).map(x=>-Math.cos(mu)*x/den);
  let error=1-rate*rate-v.reduce((s,x)=>s+x*x,0);
  assert(Math.abs(error-Math.cos(mu)**2*E(m,k)/(den*den))<3e-13,"clock identity");
  console.log(m,L,D,q,E(m,k),error);
 }
}


