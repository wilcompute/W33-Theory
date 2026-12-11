const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-10_toe_hidden_graph_recoupling/projective_graph_results.json","analysis/2026-12-10_toe_hidden_graph_recoupling/quadratic_pencil_results.json","analysis/2026-12-10_toe_phase_defect_gravity/results.json","analysis/2026-12-10_toe_intrinsic_interactions/eleven_linear_stabilizer.js"];
function verify(d){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},par=x=>{let s=0;while(x){x&=x-1n;s^=1}return s},bit=(x,i)=>Number(x>>BigInt(i)&1n),P=JSON.parse(d[0]).edgeToConjugatePair,F=JSON.parse(d[1]),S=JSON.parse(d[2]).selection.find(x=>x.label==="57"),K=S.kernelHex.map(x=>BigInt("0x"+x)),E=P.map(x=>BigInt("0x"+x.vector)),n=56,B=F.basis36.concat(F.basis20).map(x=>BigInt("0x"+x)),J=F.Jrows.map(x=>BigInt("0x"+x)),mon=R(n).map(i=>[i,i]).concat(R(n).flatMap(j=>R(j).map(i=>[i,j]))),q=(x,k)=>par(mon.reduce((s,[i,j],l)=>bit(x,i)&&bit(x,j)?s|1n<<BigInt(l):s,0n)&k),T=JSON.parse(d[3].split("const t=")[1].split(",g=")[0]).find(x=>x.label==="57").cup.encodedTensor.map(x=>BigInt("0x"+x));
const col=(A,x)=>A.reduce((s,v,i)=>bit(x,i)?s^v:s,0n),row=(A,x)=>A.reduce((s,v,i)=>s|(BigInt(par(v&x))<<BigInt(i)),0n);
function linear(X,Y){let A=new Map(),bad=0;for(let i of R(X.length)){let x=X[i],y=Y[i];while(x){let k=x.toString(2).length-1;if(A.has(k)){let [a,b]=A.get(k);x^=a;y^=b}else{A.set(k,[x,y]);break}}if(!x&&y)bad++}return {rank:A.size,bad,act:x=>{let y=0n;while(x){let k=x.toString(2).length-1;if(!A.has(k))throw Error("span");let [a,b]=A.get(k);x^=a;y^=b}return y}}}
let coords=linear(B,R(n).map(i=>1n<<BigInt(i))).act,mask=(1n<<36n)-1n,X=E.map(x=>coords(x)&mask),Y=E.map(x=>coords(x)>>36n),m=x=>(x%19+19)%19,ix=new Map(P.map((p,i)=>[p.a+","+p.b,i])),perm=P.map(p=>ix.get(m(2*p.a)+","+Math.min(m(2*p.b),19-m(2*p.b))));ck(new Set(perm).size===171,"outer");
const L=linear(X,perm.map(i=>X[i])),L20=linear(Y,perm.map(i=>Y[i])),L56=linear(E,perm.map(i=>E[i]));ck(!L.bad&&!L20.bad&&!L56.bad&&L.rank===36&&L20.rank===20&&L56.rank===56,"lift");
let commute=R(36).every(i=>L.act(row(J,1n<<BigInt(i)))===row(J,L.act(1n<<BigInt(i)))),quad=K.map(k=>R(n).every(i=>R(i+1).every(j=>{let x=1n<<BigInt(i)^(i===j?0n:1n<<BigInt(j));return q(x,k)===q(L56.act(x),k)})));
let cols=R(n).map(i=>L56.act(1n<<BigInt(i))),sup=cols.map(x=>R(n).filter(i=>bit(x,i))),cubicMismatch=0,cubicChecks=0,witness=null;
for(let i of R(n))for(let j of R(i)){let v=0n;for(let a of sup[i])for(let b of sup[j])v^=T[a*n+b];for(let k of R(j)){let x=bit(T[i*n+j],k),y=par(v&cols[k]);cubicChecks++;if(x!==y){cubicMismatch++;if(!witness)witness=[i,j,k,x,y]}}}
let line=(i,j)=>i!==j&&P[i].edge.split(",").some(x=>P[j].edge.split(",").includes(x)),intersection=0,changed=0;
let A=R(171).map(i=>R(171).map(j=>line(i,j)?1:0)),A2=R(171).map(i=>R(171).map(j=>A[perm[i]][perm[j]]));for(let i of R(171))for(let j of R(i))if(A[i][j]){if(A2[i][j])intersection++;else changed++}
let twice=R(171).map(i=>perm[perm[i]]);ck(A.every((r,i)=>r.every((x,j)=>x===A[twice[i]][twice[j]])),"orientation two");
let cliques=[];for(let a of R(57)){let C=R(171).filter(i=>P[i].edge.split(",").includes(String(a)));ck(C.length===6&&C.every(i=>C.every(j=>i===j||A[i][j])),"star");cliques.push(C)}
let opposite=cliques.map(C=>C.map(i=>perm[i]).sort((a,b)=>a-b)),incidence=R(57).map(i=>R(57).map(j=>cliques[i].filter(x=>opposite[j].includes(x)).length)),hist={};for(let r of incidence)for(let v of r)hist[v]=(hist[v]||0)+1;
return {rank36:L.rank,rank20:L20.rank,fullRank:L56.rank,inconsistentRelations:[L.bad,L20.bad,L56.bad],outerPermutation:perm,outerOn56:cols.map(x=>x.toString(16)),outerOn36:R(36).map(i=>L.act(1n<<BigInt(i)).toString(16)),commutesWithJ:commute,allQuadraticsPreserved:quad,cubicChecks,cubicMismatch,witness,linePairsPreserved:intersection,linePairsChanged:changed,oppositeStarsIntersection:hist};
}
const root=path.resolve(__dirname,'../..');
console.log(JSON.stringify(verify(paths.map(p=>fs.readFileSync(path.join(root,p),'utf8'))),null,2));
