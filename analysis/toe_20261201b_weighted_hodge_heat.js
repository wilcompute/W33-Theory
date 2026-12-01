const D=require('../data/toe_20261201_eight_vertex_sphere_syndrome.json');
function run(D){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,v)=>s+v,0),dot=(a,b)=>sum(a.map((v,i)=>v*b[i])),comb=(a,k)=>k===0?[[]]:a.length<k?[]:comb(a.slice(1),k-1).map(x=>[a[0],...x]).concat(comb(a.slice(1),k)),key=a=>a.slice().sort((a,b)=>a-b).join(","),ok=(v,m)=>{if(!v)throw Error(m)};
let seed=12777;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32}
let maxError=0,maxChain=0,rows=[];for(let r of D.all.at(-1).rows){let C=I(4).map(k=>comb(I(8),k+1).filter(f=>r.facets.some(t=>f.every(v=>t.includes(v))))),weights=C.map(a=>a.map(()=>.4+2*rnd())),B=C.slice(1).map((A,k)=>C[k].map((f,i)=>A.map((t,j)=>{for(let l=0;l<t.length;l++)if(key(t.filter((_,q)=>q!==l))===key(f))return (-1)**l*Math.sqrt(weights[k+1][j]/weights[k][i]);return 0})));
for(let k=0;k<2;k++)maxChain=Math.max(maxChain,...B[k].flatMap(a=>I(B[k+1][0].length).map(j=>Math.abs(dot(a,B[k+1].map(r=>r[j]))))));
let actual=0,pred=0,t2=0;for(let k=0;k<4;k++){let L=C[k].map((_,i)=>C[k].map((_,j)=>(k?dot(B[k-1].map(r=>r[i]),B[k-1].map(r=>r[j])):0)+(k<3?dot(B[k][i],B[k][j]):0)));actual+=sum(L.flatMap(a=>a.map(v=>v*v)));t2+=sum(L.map((a,i)=>a[i]))}
for(let A of B){let col=I(A[0].length).map(i=>sum(A.map(a=>a[i]**2))),row=A.map(a=>sum(a.map(v=>v*v)));pred+=2*(sum(col.map(v=>v*v))+sum(row.map(v=>v*v))-sum(A.flatMap(a=>a.map(v=>v**4))))}
maxError=Math.max(maxError,Math.abs(actual-pred));rows.push({T:r.T,trace2:t2,trace4:actual,pred})}
ok(maxChain<1e-12&&maxError<1e-8,"weighted identity");
function sphere(t,r){let u=t/(r*r),s=0;for(let l=0;l<Math.ceil(12/Math.sqrt(u))+5;l++)s+=(2*l+1)*Math.exp(-u*l*(l+1));return 4*s-2}
function torus(t,L){let a=0;for(let n=-Math.ceil(12*L/(2*Math.PI*Math.sqrt(t)));n<=Math.ceil(12*L/(2*Math.PI*Math.sqrt(t)));n++)a+=Math.exp(-t*(2*Math.PI*n/L)**2);return 16*a**4}
let vol=16*Math.PI**2,L=vol**.25,times=[.04,.02,.01,.005,.002,.001,.0005],heat=[];
for(let r of [1,1.25,1.5,2]){let s=1/r,R=2*(1/r**2+1/s**2),rr=[];for(let t of times){let H=sphere(t,r)*sphere(t,s),flat=torus(t,L),h=(4*Math.PI*t)**2/(16*vol)*H,ff=(4*Math.PI*t)**2/(16*vol)*flat,coef=(h-ff)/t;rr.push({t,normalized:h,flatNormalized:ff,curvatureSlope:coef,expected:-R/12,relativeError:Math.abs(coef+R/12)/(R/12)})}heat.push({r,s,R,volume:vol,rows:rr})}
return {weighted:{maxError,maxChain,rows},heat,scope:"Diagonal Hodge weights preserve chain identity and weighted fourth-moment formula, unlike dense Whitney masses where only trace of individual Gram squares holds. Exact continuum de Rham heat trace of S2(r)xS2(1/r) compared to equal-volume T4, curvature coefficient -R/12 per fiber. Supplied smooth metric, regulator and matter operator; not native chiral theory or Einstein dynamics."}}
console.log(JSON.stringify(run(D),null,2));
