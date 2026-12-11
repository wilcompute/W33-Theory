const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-10_toe_hidden_graph_recoupling/projective_graph_results.json","analysis/2026-12-10_toe_hidden_graph_recoupling/quadratic_pencil_results.json","analysis/2026-12-10_toe_projective_vacuum_defects/projective_lift_results.json","analysis/2026-12-10_toe_intrinsic_interactions/eleven_linear_stabilizer.js"];
function verify(d){
 const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},par=x=>{let s=0;while(x){x&=x-1n;s^=1}return s},bit=(x,i)=>Number(x>>BigInt(i)&1n),P=JSON.parse(d[0]).edgeToConjugatePair,F=JSON.parse(d[1]),g=JSON.parse(d[2]).outerPermutation,B=F.basis36.concat(F.basis20).map(x=>BigInt("0x"+x)),J=F.Jrows.map(x=>BigInt("0x"+x)),T=JSON.parse(d[3].split("const t=")[1].split(",g=")[0]).find(x=>x.label==="57").cup.encodedTensor.map(x=>BigInt("0x"+x)),n=56;
 function rank(A){let piv=new Map();for(let x of A)while(x){let k=x.toString(2).length-1;if(piv.has(k))x^=piv.get(k);else{piv.set(k,x);break}}return piv.size}
 const col=(A,x)=>A.reduce((s,v,i)=>bit(x,i)?s^v:s,0n),row=(A,x)=>A.reduce((s,v,i)=>s|(BigInt(par(v&x))<<BigInt(i)),0n);
 const stars=R(57).map(i=>R(171).filter(j=>P[j].edge.split(",").includes(String(i)))),opp=stars.map(a=>a.map(i=>g[i])),inc=stars.map(a=>opp.map(b=>a.filter(i=>b.includes(i)).length));ck(inc.every(a=>a.every(v=>v<=1)&&a.reduce((s,v)=>s+v,0)===12),"incidence");
 const edges=[],ix=new Map();for(let i of R(57))for(let j of R(57))if(inc[i][j]){ix.set(i+","+j,edges.length);edges.push([i,57+j])}
 const rectangle=(a,b,c,e)=>[a+","+c,a+","+e,b+","+c,b+","+e].reduce((s,x)=>s|1n<<BigInt(ix.get(x)),0n);
 const carriers=R(171).map(k=>{let a=R(57).filter(i=>stars[i].includes(k)),b=R(57).filter(i=>opp[i].includes(k));return rectangle(...a,...b)});
 const all=[];for(let i of R(57))for(let j of R(i)){let L=R(57).filter(k=>inc[i][k]&&inc[j][k]);for(let a of R(L.length))for(let b of R(a))all.push(rectangle(i,j,L[a],L[b]))}
 const r1=rank(R(114).map(i=>edges.reduce((s,e,j)=>e.includes(i)?s|1n<<BigInt(j):s,0n))),r2=rank(carriers),rAll=rank(all),counts=R(edges.length).map(i=>carriers.filter(v=>bit(v,i)).length);ck(counts.every(x=>x===1),"free edges");
 let homology={vertices:114,edges:edges.length,nativeFaces:carriers.length,allFaces:all.length,boundaryRank1:r1,nativeRank2:r2,allRank2:rAll,nativeBetti:[114-r1,edges.length-r1-r2,carriers.length-r2],allBettiF2:[114-r1,edges.length-r1-rAll,all.length-rAll],nativeEdgeFree:true};
 let sup=B.map(x=>R(n).filter(i=>bit(x,i))),C=R(n).map(i=>R(n).map(j=>{let v=0n;for(let a of sup[i])for(let b of sup[j])v^=T[a*n+b];return B.reduce((s,x,k)=>s|(BigInt(par(v&x))<<BigInt(k)),0n)}));
 let sector={},mismatch={},witness=null,avg={},non={};
 let Jcols=R(n).map(i=>i<36?row(J,1n<<BigInt(i)):1n<<BigInt(i)),Js=Jcols.map(x=>R(n).filter(i=>bit(x,i))),J2cols=Jcols.map(x=>col(Jcols,x)),J2s=J2cols.map(x=>R(n).filter(i=>bit(x,i)));
 for(let i of R(n))for(let j of R(i)){let v=0n,w=0n;for(let a of Js[i])for(let b of Js[j])v^=C[a][b];for(let a of J2s[i])for(let b of J2s[j])w^=C[a][b];for(let k of R(j)){let c=Number(i<36)+Number(j<36)+Number(k<36),x=bit(C[i][j],k),z=par(v&Jcols[k]),y=x^z^par(w&J2cols[k]);sector[c]=(sector[c]||0)+x;if(x!==z){mismatch[c]=(mismatch[c]||0)+1;if(!witness)witness=[i,j,k,x,z]}avg[c]=(avg[c]||0)+y;non[c]=(non[c]||0)+(x^y)}}
 return {homology,cubicSectorNonzero:sector,Jmismatch:mismatch,Jwitness:witness,cyclicAverageNonzero:avg,cyclicNonInvariantNonzero:non};
}
const root=path.resolve(__dirname,'../..');
console.log(JSON.stringify(verify(paths.map(p=>fs.readFileSync(path.join(root,p),'utf8'))),null,2));
