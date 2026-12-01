const C=require('../data/toe_20261130_signed_e6_cubic.json');
function run(C){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),ok=(x,m)=>{if(!x)throw Error(m)},H=I(27).map(()=>I(27).map(()=>I(27).map(()=>0)));for(let {t,sign} of C.triples)for(let k of t){let [i,j]=t.filter(x=>x!==k);H[k][i][j]=H[k][j][i]=sign}
function tr4(x,y){let A=I(27).map(i=>I(27).map(j=>sum(x.map((v,k)=>v*H[k][i][j])))),B=I(27).map(i=>I(27).map(j=>sum(y.map((v,k)=>v*H[k][i][j])))),q=I(27).map(i=>sum(I(27).flatMap(j=>I(27).map(k=>H[i][j][k]*(x[j]*x[k]-y[j]*y[k]))))),w=I(27).map(i=>2*sum(I(27).flatMap(j=>I(27).map(k=>H[i][j][k]*x[j]*y[k])))),r=sum(x.map((v,i)=>v*v+y[i]*y[i])),d=sum(q.map((v,i)=>v*v+w[i]*w[i])),tr=sum(I(27).flatMap(i=>I(27).map(j=>sum(I(27).map(k=>A[k][i]*A[k][j]+B[k][i]*B[k][j]))**2+sum(I(27).map(k=>A[k][i]*B[k][j]-B[k][i]*A[k][j]))**2)));return {r,d,tr}}
let [i,j]=C.triples[0].t,x=I(27).map(k=>+(k===i||k===j)),t=tr4(x,I(27).map(()=>0)),c=(t.tr-10*t.r*t.r)/t.d;let seed=12773,rnd=()=>((seed=(1664525*seed+1013904223)>>>0)%5)-2,tests=[];for(let n=0;n<12;n++){let a=tr4(I(27).map(rnd),I(27).map(rnd));ok(a.tr===10*a.r*a.r+c*a.d,"box");tests.push(a)}
let trace=[];for(let n=1;n<=3;n++){let N=54*n,C=26/3,T=6*n,a=(N+8)/(N*(N+2)),G=12*(78*T*T+2*N*C*(C-3)),disc=104**2-4*a*G;trace.push({n,N,T,a,G,disc})}
return {c,tests,trace,scope:"Exact integer complex signed cubic contraction checks; scalar trace discriminants without direct Yukawa. Fermionic one-loop potential source -y^4*(10 norm^4+c||d(x,x)||²) per Weyl 27. Flavor diagonal Yukawa restricted model."}
}
console.log(JSON.stringify(run(C),null,2));
