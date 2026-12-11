const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-11_toe_protected_reconciliation/full_quadratic_image_results.json"];
function verify(d){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},bit=i=>1n<<BigInt(i),N=18,L=1<<N,M=L-1,mon=R(36).flatMap(i=>R(i).map(j=>[i,j])),Q=d[0].nativeFormRows.map(s=>BigInt("0x"+s)),par=x=>{x^=x>>>16;x^=x>>>8;x^=x>>>4;return (0x6996>>>(x&15))&1};
function put(P,x,c=0n){while(x){let k=x.toString(2).length-1;if(P.has(k)){let [a,b]=P.get(k);x^=a;c^=b}else{P.set(k,[x,c]);return null}}return c}
let B=new Map();Q.forEach(x=>put(B,x));let qs=[...B.values()].map(x=>x[0]);ck(qs.length===132,"rank");
let ymask=R(N).reduce((s,i)=>s|bit(N+i),0n)|mon.reduce((s,[i,j],k)=>j>=N?s|bit(36+k):s,0n),P=new Map(),linear=[];for(let q of qs){let z=put(P,q&ymask,q);if(z!==null){ck(!(z&ymask),"linear");linear.push(z)}}
function decode(q){let lx=Number(q&BigInt(M)),ly=Number(q>>18n&BigInt(M)),px=Array(N).fill(0),py=Array(N).fill(0),cx=Array(N).fill(0);for(let [k,[i,j]] of mon.entries())if(q&bit(36+k)){if(i<N){px[i]|=1<<j;px[j]|=1<<i}else if(j>=N){py[i-N]|=1<<(j-N)}else cx[j]|=1<<(i-N)}return {lx,ly,px,py,cx}}
let lin=linear.map(decode),full=qs.map(decode),current=new Int32Array(lin.length),piv=new Int32Array(N),rankHist={},consistent=0,tested=0,solutions=[],prev=0,allCandidateCount=0;
function check(x,y){tested++;for(let f of full){let v=par(f.lx&x)^par(f.ly&y);let u=x;while(u){let j=31-Math.clz32(u&-u);v^=par(f.px[j]&x&((1<<j)-1))^par(f.cx[j]&y);u&=u-1}u=y;while(u){let j=31-Math.clz32(u&-u);v^=par(f.py[j]&y);u&=u-1}if(v)return false}return true}
for(let i=0;i<L;i++){let x=i^(i>>1);if(i){let j=31-Math.clz32(x^prev);for(let k=0;k<lin.length;k++){let f=lin[k];current[k]^=f.cx[j]|((par(f.px[j]&prev)^((f.lx>>j)&1))<<N)}}prev=x;piv.fill(0);let rank=0,bad=false;for(let v0 of current){let v=v0;while(v&M){let j=31-Math.clz32(v&M);if(piv[j])v^=piv[j];else{piv[j]=v;rank++;v=0;break}}if(v){bad=true;break}}if(bad)continue;consistent++;rankHist[rank]=(rankHist[rank]||0)+1;let free=R(N).filter(j=>!piv[j]);allCandidateCount+=1<<free.length;for(let k=0;k<(1<<free.length);k++){let y=free.reduce((s,j,l)=>s|((k>>l&1)<<j),0);for(let j=0;j<N;j++)if(piv[j])y|=(par(piv[j]&M&y)^((piv[j]>>N)&1))<<j;if(check(x,y))solutions.push((BigInt(x)|(BigInt(y)<<18n)).toString(16))}}
ck(tested===allCandidateCount&&solutions.includes("0"),"counts");
return {variables:36,firstHalfAssignments:L,quadraticRank:qs.length,secondHalfRestrictionRank:P.size,affineConstraintCount:linear.length,consistentFirstHalfAssignments:consistent,consistentRankHistogram:rankHist,candidatePairsChecked:tested,compatibleLatentCount:solutions.length,compatibleLatents:solutions,compatibilityProbability:solutions.length/2**36,entropyPenaltyBits:36-Math.log2(solutions.length)};
}
console.log(JSON.stringify(verify(paths.map(p=>JSON.parse(fs.readFileSync(path.join(__dirname,'../..',p),'utf8')))),null,2));
