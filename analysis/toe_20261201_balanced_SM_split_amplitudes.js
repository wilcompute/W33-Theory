const D=require('../data/toe_20261201_balanced_SM_split_search.json'),O=require('../data/toe_20261201_balanced_SM_check_extension.json');
function run(D,O){
const I=n=>Array.from({length:n},(_,i)=>i),mod=x=>(x%3+3)%3,dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0)),wt=a=>a.filter(Boolean).length,ok=(v,m)=>{if(!v)throw Error(m)},sum=a=>a.reduce((s,v)=>s+v,0),zero=n=>I(n).map(()=>0);
function stats(X,Z,LX,LZ,cap){let n=LX.length,as=[],bs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++)for(let b=0;b<8;b++){let a=zero(n);[i,j,k].forEach((v,t)=>a[v]=1+((b>>t)&1));if(X.every(r=>dot(r,a)===0)&&dot(LX,a)===1)as.push(a);if(Z.every(r=>dot(r,a)===0)&&dot(LZ,a)===1)bs.push(a)}
function syn(a,S){return I(n).filter(i=>a[i]).map(i=>S.filter(r=>r[i]).length)}
function amp(s,k){ok(s.every(Boolean),"syndrome");return 2*sum([1/(s[0]*s[1]),1/(s[0]*s[2]),1/(s[1]*s[2])])/k**2}
let cm=sum(bs.map(a=>amp(syn(a,Z),1))),rows=as.map(a=>{let s=syn(a,X),CJ=amp(s,2),K=1.5*sum(s.map(v=>1/v**2));return {a,syndrome:s,CJ,K,KoverJ:K/CJ,CmoverJ:cm/CJ}})
let oldLift=rows.filter(r=>r.a.slice(15).every(v=>!v)&&O.best.remaining.some(a=>a.every((v,i)=>v===r.a[i])));return {cap,n,as:as.length,bs:bs.length,Cm:cm,rows,oldLift:oldLift.length,range:[Math.min(...rows.map(r=>r.CmoverJ)),Math.max(...rows.map(r=>r.CmoverJ))],scope:"Minimal order coefficient sums for chosen commuting-projector presentation, only matched chosen logical representative on each vertex and isolated perturbative process. Ancilla participation changes physical interaction interpretation."}}
let rows=[stats(D.X,D.Z,O.best.a,O.best.remaining[0],8),...D.results.filter(r=>r.valid).map(r=>stats(r.X,r.Z,r.LX,r.LZ,r.cap))];return {rows}}
console.log(JSON.stringify(run(D,O),null,2));
