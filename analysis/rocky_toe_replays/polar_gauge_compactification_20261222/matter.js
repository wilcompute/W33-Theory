const assert=(x,m)=>{if(!x)throw Error(m)};
const pow=(a,b)=>a**BigInt(b);
const rows=[];
for(let n of [100n,1000n,10000n,1000000n,100000000n]){
 // A=δ³+t, Y=t; scaled t=-δ³+δ⁴z. limiting cubic.
 // 27 ((1+ 9δ/4)^4-1) < 121/16, exact rational comparison.
 const d=4n*n;
 const upper=27n*(pow(d+9n,4)-pow(d,4));
 assert(16n*upper<121n*pow(d,4),'Rouche III');
 // A=δ⁴+t², Y=t; scaled t=δ³z. limiting quartic.
 // |z|<4/5, lower 27(1/10)(7/10)^3=9261/10000.
 const e=25n*n*n, up=4n*(pow(e+16n,3)-pow(e,3));
 assert(10000n*up<9261n*pow(e,3),'Rouche IV');
 rows.push({delta:'1/'+n,III:{diskCount:3,epsilon:'1/'+pow(n,3),clusterRadiusUpper:'9/'+(4n*pow(n,4))},IV:{diskCount:4,epsilon:'1/'+pow(n,4),clusterRadiusUpper:'4/'+(5n*pow(n,3))}});
}
const deg=[];
for(let D=0;D<=8;D++){let count=0,e3Sq=0;for(let a=0;a<=D;a++)for(let b=0;2*b<=D-a;b++)for(let c=0;3*c<=D-a-2*b;c++){if(a+2*b+3*c!==D)continue;count++;if(c>=2)e3Sq++}if(D<6)assert(e3Sq===0,'e3-square before degree six');if(D===6)assert(e3Sq===1,'first e3²');deg.push({D,monomials:count,quadraticOrHigherE3:e3Sq});}
function cross(a,b){return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]}
function dot(a,b){return a.reduce((s,x,i)=>s+x*b[i],0n)}
let scaling=[];
for(let n of [10n,100n,10000n,100000000n,1000000000000000000000n]){
 // r=(1,1/n,1/n²), all scaled by n²; e2-gradient scaled n², e3-gradient by n⁴
 const r=[n*n,n,1n],j1=[1n,1n,1n],j2=r.map((x,i)=>r.filter((_,j)=>j!==i).reduce((a,b)=>a+b,0n)),j3=r.map((x,i)=>r.filter((_,j)=>j!==i).reduce((a,b)=>a*b,1n));
 const w=cross(j1,j2);assert(dot(w,j1)===0n&&dot(w,j2)===0n,'cross');
 const v=(r[0]-r[1])*(r[1]-r[2])*(r[2]-r[0]);
 assert(dot(w,j3)===v||dot(w,j3)===-v,'Vandermonde');
 const upper2=dot(w,j3)**2n,lower2=dot(w,w)*n**8n;
 // resulting curvature bound divided by ||H_e|| = (w·grad e3)^2/||w||² = O(1/n²).
 assert(upper2*n*n<lower2,'curvature bound < epsilon²');
 scaling.push({epsilon:'1/'+n,upperRatio:Number(upper2)/Number(lower2)});
}
const span=12.3,eps=Math.exp(-4*span),step=Math.exp(-4*6.2);
console.log(JSON.stringify({Rouche:rows,weightedInvariantDegree:deg,curvature:scaling,logMassSpan:span,normalizedCoefficientSmall:eps,III_splitScale:eps**(4/3),IV_radialScale:eps**.75,adjacentStepCoefficientRatio:step,adjacentStepRratio:step*step},null,2));
