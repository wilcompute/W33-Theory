const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-10_toe_hidden_graph_recoupling/quadratic_pencil_results.json","analysis/2026-12-10_toe_intrinsic_interactions/eleven_linear_stabilizer.js","analysis/2026-12-10_toe_hidden_graph_recoupling/projective_graph_results.json"];
function verify(d){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},par=x=>{let s=0;while(x){x&=x-1n;s^=1}return s},bit=(x,i)=>Number(x>>BigInt(i)&1n),F=JSON.parse(d[0]),B=F.basis36.concat(F.basis20).map(x=>BigInt("0x"+x)),J=F.Jrows.map(x=>BigInt("0x"+x)),T=JSON.parse(d[1].split("const t=")[1].split(",g=")[0]).find(x=>x.label==="57").cup.encodedTensor.map(x=>BigInt("0x"+x)),n=56;
const col=(A,x)=>A.reduce((s,v,i)=>bit(x,i)?s^v:s,0n),row=(A,x)=>A.reduce((s,v,i)=>s|(BigInt(par(v&x))<<BigInt(i)),0n),mul=(a,b)=>{let p=0;for(let i=0;i<2;i++)if(b>>i&1)p^=a<<i;return p&4?p^7:p},sq=x=>mul(x,x);
function ins(P,x,y=0n){while(x){let k=x.toString(2).length-1;if(P.has(k)){let [a,b]=P.get(k);x^=a;y^=b}else{P.set(k,[x,y]);return true}}return false}
let piv=new Map(),pair=[];for(let i of R(36)){let x=1n<<BigInt(i);if(ins(piv,x)){let y=row(J,x);ck(ins(piv,y),"F4 pair");pair.push([x,y])}}ck(pair.length===18,"basis");
let realBasis=pair.flat().map(x=>col(B,x)).concat(B.slice(36)),sup=realBasis.map(x=>R(n).filter(i=>bit(x,i))),C=R(n).map(i=>R(n).map(j=>{let v=0n;for(let a of sup[i])for(let b of sup[j])v^=T[a*n+b];return realBasis.reduce((s,x,k)=>s|(BigInt(par(v&x))<<BigInt(k)),0n)}));
let V=R(18).map(i=>[[2*i,3],[2*i+1,1]]).concat(R(18).map(i=>[[2*i,2],[2*i+1,1]]),R(20).map(i=>[[36+i,1]]));
let form=(i,j,k)=>{let z=0;for(let [a,x] of V[i])for(let [b,y] of V[j])for(let [c,w] of V[k])if(bit(C[a][b],c))z^=mul(mul(x,y),w);return z},type=i=>i<18?1:i<36?2:0,bar=i=>i<18?i+18:i<36?i-18:i;
let census={},coefficients=[],conj=0;for(let i of R(n))for(let j of R(i))for(let k of R(j)){let z=form(i,j,k),ty=[type(i),type(j),type(k)].sort().join("");if(!census[ty])census[ty]=[0,0,0,0];census[ty][z]++;ck(form(bar(i),bar(j),bar(k))===sq(z),"conjugacy");conj++;if(z)coefficients.push([i,j,k,z])}
let M=R(20).map(k=>R(18).map(i=>R(18).map(j=>form(i,18+j,36+k))));for(let H of M)for(let i of R(18))for(let j of R(18))ck(H[i][j]===sq(H[j][i]),"Hermitian");
function rank4(A){let B=A.map(r=>r.slice()),r=0;for(let j of R(B[0].length)){let i=B.findIndex((v,i)=>i>=r&&v[j]);if(i<0)continue;[B[i],B[r]]=[B[r],B[i]];let f=sq(B[r][j]);B[r]=B[r].map(x=>mul(x,f));for(let k=r+1;k<B.length;k++)if(B[k][j]){let c=B[k][j];B[k]=B[k].map((x,l)=>x^mul(c,B[r][l]))}r++}return r}
let Hrank=M.map(rank4),Hp=new Map();for(let H of M){let x=H.flat().reduce((s,v,i)=>s|(BigInt(v)<<BigInt(2*i)),0n);ins(Hp,x)}
let cubic=R(18).map(i=>R(18).flatMap(j=>R(j).map(k=>form(i,j,k))));let cubicContractionRank=rank4(cubic);
let coord=new Map();realBasis.forEach((x,i)=>ck(ins(coord,x,1n<<BigInt(i)),"coord"));let coords=x=>{let y=0n;while(x){let k=x.toString(2).length-1,[a,b]=coord.get(k);x^=a;y^=b}return y},edges=JSON.parse(d[2]).edgeToConjugatePair,projections=new Set(edges.map(e=>Number(coords(BigInt("0x"+e.vector))>>36n))),rHist={};
for(let z of projections){let H=R(18).map(i=>R(18).map(j=>R(20).reduce((s,k)=>z>>k&1?s^M[k][i][j]:s,0))),r=rank4(H);rHist[r]=(rHist[r]||0)+1}
return {basisF4:pair.map(p=>p.map(x=>col(B,x).toString(16))),conjugacyChecks:conj,census,hermitianMapRankF2:Hp.size,hermitianBasisRanks:Hrank,edgeProjectionCount:projections.size,edgeProjectionHermitianRanks:rHist,pureF4CubicContractionRank:cubicContractionRank,nonzeroCoefficients:coefficients};
}
const root=path.resolve(__dirname,'../..');
console.log(JSON.stringify(verify(paths.map(p=>fs.readFileSync(path.join(root,p),'utf8'))),null,2));
