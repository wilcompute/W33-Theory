const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-10_toe_phase_defect_gravity/results.json","data/explore_pass12853g_e6_yukawa_on_torus.json"];
function verify(d){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},idx=(a,i,j)=>9*a+3*i+j,terms=[],perm=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
for(let a of R(3))for(let p of perm){let s=1;for(let i of R(3))for(let j of R(i))if(p[j]>p[i])s=-s;terms.push({idx:R(3).map(i=>idx(a,i,p[i])),s})}
for(let i of R(3))for(let j of R(3))for(let k of R(3))terms.push({idx:[idx(0,i,j),idx(1,j,k),idx(2,k,i)],s:-1});
let parallel=JSON.parse(d[1]);ck(terms.length===parallel.zero_sum_triples&&terms.filter(t=>t.idx.every(i=>Math.floor(i/9)===Math.floor(t.idx[0]/9))).length===parallel.cubic_terms_parallel,"support counts");
const h=v=>{let M=R(27).map(()=>Array(27).fill(0));for(let {idx:a,s} of terms)for(let k of R(3)){let i=a[(k+1)%3],j=a[(k+2)%3];M[i][j]+=s*v[a[k]];M[j][i]+=s*v[a[k]]}return M},mul=(A,B)=>A.map(r=>R(B[0].length).map(j=>r.reduce((s,v,k)=>s+v*B[k][j],0))),tr=A=>A.reduce((s,r,i)=>s+r[i],0);
function spec(v,expected){let M=h(v),S=mul(M,M),P=R(27).map(i=>R(27).map(j=>i===j?1:0)),trace=[];for(let j=0;j<4;j++){trace.push(tr(P));ck(trace[j]===Object.entries(expected).reduce((s,[x,k])=>s+k*Number(x)**j,0),"moments");P=mul(P,S)}
let poly=R(27).map(i=>R(27).map(j=>i===j?1:0));for(let x of Object.keys(expected)){poly=mul(poly,S.map((r,i)=>r.map((y,j)=>y-(i===j?Number(x):0))))}ck(poly.every(r=>r.every(x=>!x)),"annihilating polynomial");return {squaredMasses:expected,moments:trace}}
let rank1=R(27).map(i=>spec(R(27).map(j=>i===j?1:0),{0:17,1:10}));let diag=k=>R(27).map(i=>R(k).some(j=>i===idx(0,j,j))?1:0),rank2=spec(diag(2),{0:9,1:16,2:2}),rank3=spec(diag(3),{1:26,4:1});
// SU3^3 Cartan weights: A=(3,bar3,1), B=(1,3,bar3), C=(bar3,1,3).
let w=[[1,0],[0,1],[-1,-1]],weights=R(27).map(x=>{let a=Math.floor(x/9),i=Math.floor(x%9/3),j=x%3,v=Array(6).fill(0);for(let k of R(2)){v[2*a+k]+=w[i][k];v[2*((a+1)%3)+k]-=w[j][k]}return v});
for(let {idx:a} of terms)ck(R(6).every(i=>a.reduce((s,j)=>s+weights[j][i],0)===0),"Cartan invariant");
let rank0=R(27).map(()=>0),massMatch={vectorlike:"M Q Qbar; scalar M†M and fermion singular values coincide in F=D=0",rankOne:rank1[0],rankOneAllBasisChecks:rank1.length,rankTwo:rank2,rankThree:rank3,threeFamilies:{rank1:{0:51,1:30},rank2:{0:27,1:48,2:6},rank3:{1:78,4:3}},cubicTerms:terms,weightChecks:terms.length*6,anomaly:{a:"261/16",c:"105/8",chiralMultiplets:81,vectorMultiplets:78}};
// Native quadratic polar radical comparison.
let phase=JSON.parse(d[0]).selection.find(x=>x.label==="57"),K=phase.kernelHex.map(x=>BigInt("0x"+x)),n=56,mon=R(n).map(i=>[i,i]).concat(R(n).flatMap(j=>R(j).map(i=>[i,j]))),par=x=>{let s=0;while(x){x&=x-1n;s^=1}return s};
let mat=c=>{let A=Array(n).fill(0n);mon.forEach(([i,j],k)=>{if(i!==j&&((c>>BigInt(k))&1n)){A[i]|=1n<<BigInt(j);A[j]|=1n<<BigInt(i)}});return A},rank=A=>{let P=new Map();for(let x of A)while(x){let k=x.toString(2).length-1;if(P.has(k))x^=P.get(k);else{P.set(k,x);break}}return P.size},M=R(8).map(i=>mat(K.reduce((s,x,j)=>i>>j&1?s^x:s,0n))),ranks=M.map(rank),r20=ranks.indexOf(20),r36=R(8).filter(i=>ranks[i]===36),rads=r36.map(i=>({i,intersectionRadicalWithRank20:n-rank(M[i].concat(M[r20])),sumRank:ranks[i^r20]}));
let geometric={ranks,r20,r36:rads,allThreeRank36PairRadicalIntersections:r36.flatMap((i,j)=>r36.slice(0,j).map(k=>({i,k,dimension:n-rank(M[i].concat(M[k]))})))};
// Supplied same field counts at different even d; free normalized graph determinant log(P+m²) with massive Golay eigenvalues.
function heat(u){let s=0;for(let i=0;i<512;i++)s+=Math.exp(-u*(2-2*Math.cos(2*Math.PI*i/512)));return s/512}
const shells=[[16,330],[24,616],[32,77]],dim=[];
for(let dd of [2,4,6,8,10,12,14]){let spin=2**(dd/2-1),a0=81*(2-spin)+78*(dd-2-spin);let D=0;
for(let [m,count] of shells){let lo=-25,hi=3,step=(hi-lo)/4096,s=0;for(let i=0;i<=4096;i++){let t=Math.exp(lo+i*step),val=Math.exp(-m*t)*(-Math.expm1(dd*Math.log(heat(t/dd))));s+=(i===0||i===4096?1:i%2?4:2)*val}D+=count*s*step/3}
dim.push({d:dd,weylComponents:spin,signedA0:a0,positiveNormalizedLogDet:D,oneLoopPerSite:a0*D/2})}
ck(dim.filter(x=>x.signedA0===0).map(x=>x.d).join()==="4","unique cancellation");ck(dim.some(x=>x.oneLoopPerSite<0),"not energy minimum");
let soft=[];for(let delta of [.01,.1,1]){let f=x=>x===0?0:x*x*(Math.log(x)-1.5),v=2*shells.reduce((s,[m,k])=>s+k*(f(m+delta)-f(m)),0)/(64*Math.PI**2);soft.push({scalarMassSquaredShift:delta,oneLoopVacuumShift:v})}
return {massMatch,geometric,dim,soft};
}
const root=path.resolve(__dirname,'../..');
console.log(JSON.stringify(verify(paths.map(p=>fs.readFileSync(path.join(root,p),'utf8'))),null,2));
