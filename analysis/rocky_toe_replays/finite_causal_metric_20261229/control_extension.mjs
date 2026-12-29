// Additional coherent clock-reference results.
const A=(x,m='assert')=>{if(!x)throw Error(m)},mod=(x,p=3)=>(x%p+p)%p;
// Calibrated inverse-T program via native injection.
let calibratedChecks=0,calibrated=[];
for(let r=0;r<3;r++)for(let e=0;e<3;e++){let exponent=[];for(let x=0;x<3;x++){let j=mod(x-e),q=(x-e-j)/3,total=x-3*r*x-j-3*q;A(mod(total-e+3*r*x,9)===0);exponent.push(mod(total,9));calibratedChecks++}calibrated.push({r,e,exponent})}
// Calibrated same-T qutrit battery plus T_r clock. Bell basis on integer E=2.
let bellChecks=0,bellRows=[];
for(let r=0;r<3;r++)for(let t=0;t<3;t++){let exponents=[];for(let j=0;j<3;j++){let m=2-j;exponents.push(mod(m+j-3*r*m-3*t*j,9));bellChecks++}let re=exponents.reduce((s,v)=>s+Math.cos(2*Math.PI*v/9),0),im=exponents.reduce((s,v)=>s+Math.sin(2*Math.PI*v/9),0);let prob=(re*re+im*im)/27;A(Math.abs(prob-(r===t?1/3:0))<1e-12);bellRows.push({r,t,exponents,prob})}
let a=[1n],rows=[],exactChecks=0;
for(let n=1;n<=256;n++){let b=Array(a.length+2).fill(0n);a.forEach((x,i)=>{b[i]+=x;b[i+1]+=x;b[i+2]+=x});a=b;
let den=3n**BigInt(n),sum=a.reduce((s,x)=>s+x,0n);A(sum===den);
for(let m=1;m<=n;m++)A(a[m]>=a[m-1]&&a[m]===a[2*n-m]);
let get=m=>a[m]||0n,min=(x,y,z)=>x<y?(x<z?x:z):(y<z?y:z),overlap=0n;
for(let e=0;e<2*n+3;e++)overlap+=min(get(e),get(e-1),get(e-2));
A(overlap===den-a[n]-a[n-1]);exactChecks++;
if([1,2,3,4,8,16,32,64,128,256].includes(n))rows.push({n,numerator:overlap.toString(),denominator:den.toString(),ud:Number(overlap)/Number(den)})}
// Numeric extension verifies n^-1/2 rate.
let v=Float64Array.of(1),asym=[];
for(let n=1;n<=4096;n++){let w=new Float64Array(v.length+2);for(let i=0;i<v.length;i++){let x=v[i]/3;w[i]+=x;w[i+1]+=x;w[i+2]+=x}v=w;
if([16,64,256,1024,4096].includes(n)){let err=v[n]+v[n-1];asym.push({n,ud:1-err,errorSqrtN:err*Math.sqrt(n),limit:Math.sqrt(3/Math.PI)})}}
console.log(JSON.stringify({calibratedChecks,calibrated,bellChecks,bellRows,exactChecks,rows,asym},null,2));
