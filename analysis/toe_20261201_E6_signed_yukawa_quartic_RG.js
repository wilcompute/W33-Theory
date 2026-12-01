const C=require('../data/toe_20261130_signed_e6_cubic.json');
function run(C){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),ok=(x,m)=>{if(!x)throw Error(m)},W=C.weights,H=I(27).map(()=>I(27).map(()=>I(27).map(()=>0)));
for(let {t,sign} of C.triples)for(let k of t){let [i,j]=t.filter(i=>i!==k);H[k][i][j]=H[k][j][i]=sign}
let traceGram=H.map(a=>H.map(b=>dot(a.flat(),b.flat()))),fermionGram=I(27).map(i=>I(27).map(j=>sum(H.map(a=>dot(a[i],a[j])))));
let error=Math.max(...traceGram.flatMap((r,i)=>r.map((x,j)=>Math.abs(x-10*+(i===j)))),...fermionGram.flatMap((r,i)=>r.map((x,j)=>Math.abs(x-10*+(i===j)))));ok(error===0,"cubic Gram");
// Complex scalar x=(xR+i xI)/sqrt2; YR=y H/sqrt2 and YI=iYR. Vertex term cancels pairwise.
let nf=3,betaY={fermion:10,vertex:0,scalarTrace:5*nf,gauge:52,total:10+5*nf,Y4:30*nf},b0=9,b1=-5476,ratio=betaY.gauge/betaY.total,bEff=b1+betaY.Y4*ratio,alpha=-4*Math.PI*b0/bEff;
let G=[I(27).map(()=>1/Math.sqrt(27)),...I(6).map(j=>W.map(w=>(j<5?w[j]/2:sum(w.slice(5))/(2*Math.sqrt(3)))/Math.sqrt(6)))];let seed=314159;function rnd(){seed=(1664525*seed+1013904223)>>>0;return seed/2**32}
let q=[];for(let n=0;n<1000;n++){let s=I(27).map(()=>rnd()-.5);for(let g of G){let d=dot(g,s);s=s.map((v,i)=>v-d*g[i])}let norm=Math.sqrt(dot(s,s));s=s.map(v=>v/norm);let v=H.map(a=>sum(a.flatMap((r,i)=>r.map((x,j)=>x*x*s[j]*s[j]))));let scalarMassFourth=4*dot(v,v);q.push({scalarMassFourth,traceS4:sum(s.map(x=>x**4)),s:n<2?s:undefined})}
let min=q.reduce((a,b)=>a.scalarMassFourth<b.scalarMassFourth?a:b),max=q.reduce((a,b)=>a.scalarMassFourth>b.scalarMassFourth?a:b);
return {gramError:error,betaY,ratio,bEff,alphaGaugeYukawa:alpha,ySquared:ratio*4*Math.PI*alpha,quarticCounterterm:{samples:q.length,min:min.scalarMassFourth,max:max.scalarMassFourth,firstTwo:q.slice(0,2),normalization:"Tr S²=1, lambda=1, canonical real components of two complex 27 fields, Tr M_scalar^4=4 sum_a (Tr H_a S² H_a†)^2. One-loop portal divergence is nonzero and varies with S orientation; not closed without additional S quartics."},scope:"single complex scalar Yukawa with flavor-universal symmetric coupling to 3 Weyl27; other Yukawas set zero at this truncation, no full scalar beta system or physical threshold matching"}
}
console.log(JSON.stringify(run(C),null,2));
