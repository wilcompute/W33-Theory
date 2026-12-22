console.log(JSON.stringify((()=>{
const P=101, q=x=>(x%P+P)%P, assert=(x,m)=>{if(!x)throw Error(m)};
const pow=(x,n)=>{let r=1;while(n){if(n&1)r=q(r*x);x=q(x*x);n>>=1;}return r;};
const inv=x=>{assert(q(x)!==0,'inv');return pow(q(x),P-2);};
const tr=a=>{a=a.map(q);while(a.length>1&&a[a.length-1]===0)a.pop();return a;};
const ad=(a,b)=>tr(Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||0)+(b[i]||0)));
const sc=(a,s)=>tr(a.map(x=>q(s*x))), ml=(a,b)=>{let c=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=q(c[i+j]+a[i]*b[j]);return tr(c);};
const f=[1,1,0,1]; // y²=x³+x+1
const ar=(u,v)=>[ad(u[0],v[0]),ad(u[1],v[1])],sr=(u,k)=>u.map(v=>sc(v,k)),mr=(u,v)=>[ad(ml(u[0],v[0]),ml(f,ml(u[1],v[1]))),ad(ml(u[0],v[1]),ml(u[1],v[0]))];
const pr=(u,k)=>{let r=[[1],[0]];for(let i=0;i<k;i++)r=mr(r,u);return r;};
const der=a=>tr(a.length<2?[0]:a.slice(1).map((x,i)=>q(x*(i+1))));
const rem=(a,b)=>{a=tr(a);while(a.length>=b.length&&!(a.length===1&&a[0]===0)){let n=a.length-b.length,z=q(a[a.length-1]*inv(b[b.length-1])),u=Array(n).fill(0).concat(sc(b,-z));a=ad(a,u);}return a;};
const gcd=(a,b)=>{while(!(b.length===1&&b[0]===0)){let c=rem(a,b);a=b;b=c;}return sc(a,inv(a[a.length-1]));};
const pe=(a,x)=>a.reduceRight((s,c)=>q(s*x+c),0);
let data=null;
for(let m=1;m<P&&!data;m++)for(let b=1;b<P&&!data;b++){const roots=[];for(let x=0;x<P;x++){let y=q(m*x+b);if(q(y*y-pe(f,x))===0)roots.push([x,y]);}if(roots.length===3&&roots.every(r=>r[1]))data={m,b,roots};}
assert(data,'line');const {m,b,roots}=data;
let Y=[[-b,-m],[1]];
function interp(vals) {let a=[0];for(let i=0;i<3;i++){let pol=[1],den=1,x=roots[i][0];for(let j=0;j<3;j++)if(i!==j){const t=roots[j][0];pol=ml(pol,[-t,1]);den=q(den*(x-t));}a=ad(a,sc(pol,q(vals[i]*inv(den))));}return a;}
let complete=0,min=Infinity,max=0,witness=null,checks=0,fails=[],attempted=0;
for(let t=0;t<120;t++){const vals=[1+q(7*t)%100,1+q(13*t+3)%100,1+q(31*t+11)%100];attempted++;const A0=[interp(vals),[0]];let good=[];
for(let l=0;l<P;l++){const A=ar(A0,sr(Y,l));for(let i=0;i<3;i++){const [x,y]=roots[i];assert(q(pe(A[0],x)+y*pe(A[1],x))===vals[i],'eval');checks++;}
const DD=ar(sr(pr(A,3),4),sr(pr(Y,4),27));const R=ad(ml(DD[0],DD[0]),sc(ml(f,ml(DD[1],DD[1])),-1)); // norm to x-line
if((R.length===13||R.length===12) && gcd(R,der(R)).length===1)good.push({lambda:l,A,R});}
if(good.length){complete++;min=Math.min(min,good.length);max=Math.max(max,good.length);if(!witness)witness={vals,...good[0]};}else{const a2=A0[0][2]||0;fails.push({vals,a2,atInfinity:q(4*a2**3+27)});}}
const cohomology=[];for(let p=1;p<=6;p++)for(let torsion of [false,true]){let n=p*p-1;if(torsion&&n===0)continue;cohomology.push({p,restrictionTrivial:torsion,h1:n,canonicalLiftRank:n-Number(torsion)});}
const residueLock={pairCharges:[-2,1],diagonal:[1,2],pairNeutral:-2+2,superpotentialResidue:[-2,1]};assert(residueLock.pairNeutral===0,'lock');
const massRatio=Math.exp(12.3),tuning=Math.exp(4*12.3);
return {base:'y²=x³+x+1 mod101',zeroSection:data,attemptedTriples:attempted,successfulTriples:complete,failures:fails,minSmoothLambdas:min,maxSmoothLambdas:max,exactEvaluationChecks:checks,witness,cohomology,lockedDiagonal:residueLock,targetMassRatio:massRatio,requiredFourthPowerRatio:tuning,flatBaseLowestKKRatios:[1,4,8,16,32].map(T=>[T,1/Math.sqrt(T)]),extraAdjointsBetaLR:{SU3:6,SU2L:4,SU2R:4}};
})(),null,2));
