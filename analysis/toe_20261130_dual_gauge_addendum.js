function run(){
const sum=a=>a.reduce((s,v)=>s+v,0),mod=x=>(x%3+3)%3,ids=n=>Array.from({length:n},(_,i)=>i),comb=(a,k)=>k===0?[[]]:a.flatMap((x,i)=>comb(a.slice(i+1),k-1).map(y=>[x,...y])),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),assert=(v,m)=>{if(!v)throw Error(m)};
const e=(x,y,d)=>3*((x%2+2)%2+2*((y%2+2)%2))+d,F=[];for(let y=0;y<2;y++)for(let x=0;x<2;x++){let a=Array(12).fill(0),b=a.slice();a[e(x,y,0)]=1;a[e(x+1,y,1)]=1;a[e(x,y,2)]=-1;b[e(x,y,2)]=1;b[e(x,y+1,0)]=-1;b[e(x,y,1)]=-1;F.push(a,b)}
let wx=Array(12).fill(0),wy=wx.slice();wx[e(0,0,0)]=wx[e(1,0,0)]=1;wy[e(0,0,1)]=wy[e(0,1,1)]=1;
let cycles={};for(let l=1;l<=4;l++){let hist={};for(let s of comb(ids(12),l))for(let mask=0;mask<2**(l-1);mask++){let d=Array(12).fill(0);s.forEach((j,i)=>d[j]=i===0?1:(mask>>(i-1))&1?-1:1);if(F.every(f=>mod(dot(f,d))===0)){let h=[mod(dot(wx,d)),mod(dot(wy,d))];let key=h.join(",");hist[key]=(hist[key]||0)+1}}cycles[l]=hist}
assert(Object.keys(cycles[1]).length===0&&Object.keys(cycles[2]).length===0&&Object.keys(cycles[3]).length===0,"short cycles");
const coeff=5/54,sector=ids(9).map(i=>{let q=[i%3,Math.floor(i/3)],rel=sum(Object.entries(cycles[4]).map(([k,n])=>{let p=k.split(",").map(Number);return n*(mod(dot(p,q))===0?0:3*coeff)}));return {q,leading_relative_energy_over_U4:rel}});
const max=Math.max(...sector.map(x=>x.leading_relative_energy_over_U4));const compare=[{u:.03,actual:.0000013947177706086222},{u:.1,actual:.00018740832831554144}].map(x=>({...x,leading:max*x.u**4,ratio:x.actual/(max*x.u**4)}));
function ground(h,c){let a=-2*h-1,b=0;const f=e=>e*(e-1)**2-h*h*(3*e-2)+2*h**3*c;for(let i=0;i<100;i++){let m=(a+b)/2;if(f(m)>0)b=m;else a=m}return (a+b)/2}
const conj=a=>[a[0],-a[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],plus=(a,b)=>[a[0]+b[0],a[1]+b[1]],scale=(a,k)=>a.map(x=>x*k),abs=a=>Math.hypot(...a),inner=(a,b)=>a.map((x,i)=>mul(conj(x),b[i])).reduce(plus,[0,0]);
const dressing=[.01,.03,.05,.1,.2,.3].map(h=>{let states=ids(3).map(q=>{let t=2*Math.PI*q/3,z=[Math.cos(t),-Math.sin(t)],E=ground(h,z[0]),d=1-E,D=d*d-h*h,a=scale(plus([d,0],scale(z,h)),h/D),b=scale(plus([h,0],scale(z,d)),h/D),v=[[1,0],a,b],n=Math.sqrt(sum(v.map(x=>abs(x)**2)));return v.map(x=>scale(x,1/n))});let o=ids(3).map(i=>inner(states[(i+1)%3],states[i]));let loop=o.reduce(mul,[1,0]);return {h,overlap_magnitudes:o.map(abs),loop_phase:Math.atan2(loop[1],loop[0]),min_overlap:Math.min(...o.map(abs))}});
return {cycles,sector,compare,dressing};
}
console.log(JSON.stringify(run(),null,2));
