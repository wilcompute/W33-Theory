// Native clock discrimination, stabilizer obstruction and energy-reference resource.
const A=(x,m='assert')=>{if(!x)throw Error(m)},mod=(x,p=3)=>(x%p+p)%p;
function vec(n,k){return Array.from({length:n},(_,i)=>Math.floor(k/3**i)%3)}
const key=v=>v.join(''),dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0));
function add(a,b){return a.map((x,i)=>mod(x+b[i]))}
function mul(a,c){return a.map(x=>mod(x*c))}
function scale(z){let a=[0,0];for(let j=0;j<9;j++){a[0]+=z[j]*Math.cos(2*Math.PI*j/9);a[1]+=z[j]*Math.sin(2*Math.PI*j/9)}return a[0]*a[0]+a[1]*a[1]}
function zero(z){return [0,1,2].every(j=>z[j]===z[j+3]&&z[j]===z[j+6])}
function phase(x,coeff){let k=0,s=0;for(let i=0;i<x.length;i++)s+=coeff[k++]*x[i];for(let i=0;i<x.length;i++)for(let j=i;j<x.length;j++)s+=coeff[k++]*x[i]*x[j];return mod(s)}
// Enumerate affine subspaces and all quadratic-phase stabilizer vectors, n<=3.
function subspaces(n){let points=Array.from({length:3**n},(_,i)=>vec(n,i)),maps=Array.from({length:n+1},()=>new Map());maps[0].set(key(points[0]),{basis:[],points:[points[0]]});
for(let k=1;k<=n;k++)for(let {basis,points:old} of maps[k-1].values())for(let v of points){if(old.some(x=>key(x)===key(v)))continue;let grown=old.flatMap(x=>[x,add(x,v),add(x,mul(v,2))]);let id=grown.map(key).sort().join(';');if(!maps[k].has(id))maps[k].set(id,{basis:[...basis,v],points:grown})}
return {points,maps}}
function enumerate(n){let s=subspaces(n),num=0,best=0,allzero=0,checks=0,counts=[],bestSupport=null,smallest=1;
for(let k=0;k<=n;k++){let subtotal=0,zsubtotal=0;
for(let {basis,points} of s.maps[k].values()){let seen=new Set();for(let b of s.points){if(seen.has(key(b)))continue;
let coords=Array.from({length:3**k},(_,i)=>vec(k,i)),aff=coords.map(x=>x.reduce((r,c,i)=>add(r,mul(basis[i],c)),b));for(let p of aff)seen.add(key(p));
for(let cf=0;cf<3**(k+k*(k+1)/2);cf++){let coeff=vec(k+k*(k+1)/2,cf);let z=Array.from({length:3},()=>Array(9).fill(0));
for(let i=0;i<aff.length;i++){let t=aff[i].reduce((a,b)=>a+b,0),q=phase(coords[i],coeff);for(let r=0;r<3;r++)z[r][mod(t-3*(q+r*t),9)]++}
let vanished=z.map(zero);A(vanished.every(x=>x===vanished[0]),'Galois zero mismatch');checks+=3;
if(vanished[0]){allzero++;zsubtotal++}
for(let r=0;r<3;r++){let p=scale(z[r])/(3**(n+k));if(!vanished[r])smallest=Math.min(smallest,p);if(p>best){best=p;bestSupport={k,basis,b,coeff,r,z:z[r]}}}
num++;subtotal++;
}}}counts.push({k,subtotal,zsubtotal})}
let expected=3**n;for(let i=1;i<=n;i++)expected*=3**i+1;A(num===expected);return {n,num,allzero,checks,counts,best,smallest,bestSupport}}
const stabilizer=[1,2,3].map(enumerate);
// Orthogonality of the three T clock states: exponent differences sum root omega = 0.
let ortho=0;for(let r=0;r<3;r++)for(let s=0;s<3;s++){let z=Array(9).fill(0);for(let j=0;j<3;j++)z[mod(3*(r-s)*j,9)]++;A(zero(z)===(r!==s));ortho++}
function batteryStats(p){let N=p.length,x=i=>Math.sqrt(p[i]||0),ud=0,minerr=0,g=[0,0];for(let e=0;e<N+2;e++){let a=[0,1,2].map(j=>x(e-j));ud+=Math.min(...a)**2;minerr+=(a[0]+a[1]+a[2])**2/9}
for(let k=1;k<=2;k++)for(let i=0;i<N-k;i++)g[k-1]+=x(i)*x(i+k);
A(Math.abs(minerr-(1/3+4*g[0]/9+2*g[1]/9))<1e-11);A(ud<=Math.max(0,1-2/N)+1e-12);return {N,ud,minerr,g}}
function normalized(a){let S=a.reduce((s,x)=>s+x*x,0);return a.map(x=>x*x/S)}
function power(N){let a=Array.from({length:N},(_,i)=>Math.sin(Math.PI*(i+1)/(N+1)));let norm=Math.sqrt(a.reduce((s,x)=>s+x*x,0));a=a.map(x=>x/norm);
for(let k=0;k<25000;k++){let b=a.map((x,i)=>x/3+(2/9)*((a[i-1]||0)+(a[i+1]||0))+(1/9)*((a[i-2]||0)+(a[i+2]||0)));let norm=Math.sqrt(b.reduce((s,x)=>s+x*x,0));b=b.map(x=>x/norm);let err=Math.max(...b.map((x,i)=>Math.abs(x-a[i])));a=b;if(err<1e-13)break}
let s=batteryStats(normalized(a)),res=Math.max(...a.map((x,i)=>Math.abs(x/3+(2/9)*((a[i-1]||0)+(a[i+1]||0))+(1/9)*((a[i-2]||0)+(a[i+2]||0))-x*s.minerr)));return {...s,res,scaledError:(1-s.minerr)*N*N}}
const ladder=[1,2,3,4,5,8,16,32,64,128].map(N=>{let uniform=batteryStats(Array(N).fill(1/N));A(Math.abs(uniform.ud-Math.max(0,1-2/N))<1e-12);return {N,uniform,sine: batteryStats(normalized(Array.from({length:N},(_,i)=>Math.sin(Math.PI*(i+1)/(N+1))))),optimal:power(N)}});
let seed=33991,random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32};
let randomChecks=0,filterChecks=0;
for(let N=1;N<=20;N++)for(let k=0;k<20;k++){let p=normalized(Array.from({length:N},()=>random()));batteryStats(p);randomChecks++;
for(let e=0;e<N+2;e++){let a=[0,1,2].map(j=>p[e-j]||0),m=Math.min(...a);for(let j=0;j<3;j++){if(a[j]===0)continue;let f=Math.sqrt(m/a[j]);A(f<=1&&Math.abs(f*Math.sqrt(a[j])-Math.sqrt(m))<1e-12);filterChecks++}}}
// Independent copies of a common, externally supplied discrete tick; never clone unknown data.
const commonTick=[4,8,16,32].map(N=>{let fail=2/N;return {N,independentOne:1-fail,independentThree:1-fail**3,neededFor99:Math.ceil(Math.log(.01)/Math.log(fail))}});
// Calibrated inverse-T program readout: diagonal feedforward phase with opposite sign.
let calibratedChecks=0, calibrated=[];
for(let r=0;r<3;r++)for(let e=0;e<3;e++){let exponent=[];for(let x=0;x<3;x++){let j=mod(x-e),q=(x-e-j)/3;
// Input phase x-3rx, program phase -j; after affine recovery correct by -3q.
let total=x-3*r*x-j-3*q;A(mod(total-e+3*r*x,9)===0);exponent.push(mod(total,9));calibratedChecks++}
calibrated.push({r,e,exponent})}
let result={stabilizer,ortho,ladder,randomChecks,filterChecks,commonTick,calibratedChecks,calibrated};console.log(JSON.stringify(result,null,2));

