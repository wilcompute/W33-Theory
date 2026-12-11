const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-11_toe_exchange_phase_dynamics/quaternary_cubic_results.json","analysis/2026-12-10_toe_hidden_graph_recoupling/quadratic_pencil_results.json","analysis/2026-12-10_toe_hidden_graph_recoupling/projective_graph_results.json"];
function verify(d){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},C=JSON.parse(d[0]),P=JSON.parse(d[2]),B=C.basisF4.flat().concat(JSON.parse(d[1]).basis20).map(x=>BigInt("0x"+x)),M=R(20).map(()=>R(18).map(()=>Array(18).fill(0))),mul=(a,b)=>{let x=(b&1?a:0)^(b&2?a<<1:0);return x&4?x^7:x},sq=a=>mul(a,a);
for(let [i,j,k,z] of C.nonzeroCoefficients)if(i>=36&&j>=18&&j<36&&k<18)M[i-36][k][j-18]=z;
const piv=new Map();for(let [i,b] of B.entries()){let x=b,y=1n<<BigInt(i);while(x){let k=x.toString(2).length-1;if(piv.has(k)){let [a,c]=piv.get(k);x^=a;y^=c}else{piv.set(k,[x,y]);break}}ck(x,"basis")}
const coords=x=>{let y=0n;while(x){let k=x.toString(2).length-1,[a,b]=piv.get(k);x^=a;y^=b}return y},Z=P.edgeToConjugatePair.map(e=>Number(coords(BigInt("0x"+e.vector))>>36n));
function nullspace(A){let B=A.map(r=>r.slice()),p=[],r=0;for(let j of R(18)){let i=B.findIndex((v,i)=>i>=r&&v[j]);if(i<0)continue;[B[i],B[r]]=[B[r],B[i]];let f=sq(B[r][j]);B[r]=B[r].map(x=>mul(x,f));for(let k of R(B.length))if(k!==r&&B[k][j]){let c=B[k][j];B[k]=B[k].map((x,l)=>x^mul(c,B[r][l]))}p.push(j);r++}return R(18).filter(j=>!p.includes(j)).map(j=>R(18).map(k=>k===j?1:p.includes(k)?B[p.indexOf(k)][j]:0))}
let radicals=Z.map(z=>{let H=R(18).map(i=>R(18).map(j=>R(20).reduce((s,k)=>z>>k&1?s^M[k][i][j]:s,0)));let N=nullspace(H);ck(N.length===4,"radical rank");return N});
const pack=v=>v.reduce((s,x,i)=>s|(BigInt(x)<<BigInt(2*i)),0n).toString(16),points=N=>{let out=new Set();for(let a=1;a<256;a++){let c=R(4).map(i=>a>>(2*i)&3),v=R(18).map(j=>c.reduce((s,x,i)=>s^mul(x,N[i][j]),0)),f=sq(v.find(x=>x));out.add(pack(v.map(x=>mul(x,f))))}ck(out.size===85,"projective");return out};
let S=radicals.map(points),inc=new Map();for(let [i,s] of S.entries())for(let p of s){if(!inc.has(p))inc.set(p,[]);inc.get(p).push(i)}
let I=R(171).map(()=>new Uint8Array(171));for(let a of inc.values())for(let i of a)for(let j of a)I[i][j]++;
let hist={},pointMultiplicity={},byRelation={},byCrossRatio={},adj=[],mod=x=>(x%19+19)%19,inv=x=>R(19).find(y=>mod(x*y)===1);
for(let a of inc.values())pointMultiplicity[a.length]=(pointMultiplicity[a.length]||0)+1;
for(let i of R(171))for(let j of R(i)){let k=I[i][j];ck([0,1,5,21,85].includes(k),"intersection");let dim=[0,1,5,21,85].indexOf(k);hist[dim]=(hist[dim]||0)+1;let a=P.edgeToConjugatePair[i],b=P.edgeToConjugatePair[j],line=a.edge.split(",").some(v=>b.edge.split(",").includes(v)),r=mod(mod((a.a-b.a)**2+(a.b-b.b)**2)*inv(mod((a.a-b.a)**2+(a.b+b.b)**2))),cr=Math.min(r,inv(r));let key=dim+":"+Number(line)+":"+Number(P.chosenClasses.includes(cr));byRelation[key]=(byRelation[key]||0)+1;let key2=cr+":"+dim;byCrossRatio[key2]=(byCrossRatio[key2]||0)+1}
let valencies=R(171).map(i=>R(171).filter(j=>i!==j&&I[i][j]>0).length);let tripleCensus={};for(let [p,a] of inc)if(a.length>1){let k=a.length;tripleCensus[k]=(tripleCensus[k]||0)+1}
return {radicalCount:radicals.length,distinctRadicals:new Set(S.map(s=>[...s].sort().join())).size,intersectionDimensions:hist,pointCount:inc.size,pointMultiplicity,byRelation,byCrossRatio,intersectionValencies:[...new Set(valencies)],radicals:radicals.map(N=>N.map(pack)),neutralLabels:Z,sharedPoints:[...inc].filter(([p,a])=>a.length>1)};
}
const root=path.resolve(__dirname,'../..');
console.log(JSON.stringify(verify(paths.map(p=>fs.readFileSync(path.join(root,p),'utf8'))),null,2));
