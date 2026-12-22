/* Exact fixed-point certified first recurrence of E8 Grover block-product clocks.
   Run node dec22w_clock.js. No external dependencies. */
const D=10n**30n;
function isqrt(x){if(x<0n)throw Error("sqrt domain");if(x<2n)return x;let z=1n<<BigInt(Math.ceil(x.toString(2).length/2));while(true){let y=(z+x/z)/2n;if(y>=z)return z;z=y}}
function mul(x,y){return [(x[0]*y[0]-x[1]*y[1])/D,(x[0]*y[1]+x[1]*y[0])/D]}
const approx=[];
function rational(a,b){approx.push(BigInt(a)*D/BigInt(b))}
function radical(a,b,c,sign){approx.push((BigInt(a)*D+BigInt(sign)*isqrt(BigInt(c)*D*D))/BigInt(b))}
rational(3,10);rational(4,10);rational(7,10);
radical(0,10,5,1);
for(const [a,b,c] of [[2,10,13],[5,10,10],[7,20,97]])for(const s of [-1,1])radical(a,b,c,s);
if(approx.length!==10)throw Error("cos count");
const z4=approx.map(c=>{if(c>85n*D/100n||c<-85n*D/100n)throw Error("Lipschitz bound");let z=[c,isqrt(D*D-c*c)];let zz=mul(z,z);return mul(zz,zz)});
let z=z4.map(()=>[D,0n]), alpha=isqrt(D*D/2n);
const target1=308, target2=3112820;
let first1=0,first2=0,count1=Array(10).fill(0),count2=Array(10).fill(0),closest2=D,closest1=D;
for(let k=4;k<=target2;k+=4){
 for(let j=0;j<z.length;j++)z[j]=mul(z[j],z4[j]);
 // Bound each real coordinate's absolute error by 200 n / D, n=k/4.
 // Proof and derivation in report. Exact operation outcomes checked against outward margins.
 let e=200n*BigInt(k/4), m=z.reduce((a,b)=>a<b[0]?a:b[0],D), j=z.findIndex(x=>x[0]===m);
 if(!first1){if(m+e<0n){count1[j]++;if(-m-e<closest1)closest1=-m-e}else if(m-e>0n){first1=k}else throw Error("ambiguous b=1 "+k)}
 if(!first2){if(m+e<alpha){count2[j]++;if(alpha-m-e<closest2)closest2=alpha-m-e}else if(m-e>alpha+1n){first2=k;console.log(JSON.stringify({first1,first2,blockingCosLower:Number(m-e)/Number(D),testedPriorMultiplesOfFour: k/4-1,b1WitnessByPhase:count1,b2WitnessByPhase:count2,b1WorstStrictMargin:Number(closest1)/Number(D),b2WorstStrictMargin:Number(closest2)/Number(D),fixedPointDenominator:D.toString(),maxCoordinateError:Number(e)/Number(D)}));break}else throw Error("ambiguous b=2 "+k)}
}
if(first1!==target1||first2!==target2)throw Error("wrong obstruction");
