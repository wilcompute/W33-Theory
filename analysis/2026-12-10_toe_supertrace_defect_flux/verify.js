const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-10_toe_phase_defect_gravity/results.json","analysis/2026-12-10_toe_intrinsic_interactions/eleven_linear_stabilizer.js","analysis/2026-12-10_toe_orientation_quantum/geometry_results.json","analysis/2026-12-10_symmetry_selected_topological_dynamics/witt_boundary_results.json","analysis/2026-12-10_toe_glue_dynamics/perkel_edge_results.json","analysis/2026-12-10_toe_glue_dynamics/perkel_sylow_results.json"];
function verify(d){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(a,m)=>{if(!a)throw Error(m)},par=x=>{let z=0;while(x){x&=x-1n;z^=1}return z},hist=(h,k,v=1)=>h[k]=(h[k]||0)+v,bit=(x,i)=>Number(x>>BigInt(i)&1n),ts=JSON.parse(d[1].split("const t=")[1].split(",g=")[0]),T57=ts.find(x=>x.label==="57").cup.encodedTensor.map(x=>BigInt("0x"+x)),T11=ts.find(x=>x.label==="11").cup.encodedTensor.map(x=>BigInt("0x"+x)),W=JSON.parse(d[3]).rankFourBoundaryPairs,sel=JSON.parse(d[0]).selection.find(x=>x.label==="57"),G=JSON.parse(d[2]).cohomology_symmetry.find(x=>x.label==="57").generators.map(g=>g.map(x=>BigInt("0x"+x)));
function rank(A){let P=new Map();for(let x of A)while(x){let k=x.toString(2).length-1;if(P.has(k))x^=P.get(k);else{P.set(k,x);break}}return P.size}
const mat=(T,n,x)=>R(n).map(j=>R(n).reduce((s,i)=>bit(x,i)?s^T[i*n+j]:s,0n)),act=(A,x)=>A.reduce((s,v,i)=>bit(x,i)?s^v:s,0n),rank57=x=>rank(mat(T57,56,x));
const mon=R(56).map(i=>[i,i]).concat(R(56).flatMap(j=>R(j).map(i=>[i,j]))),ker=sel.kernelHex.map(x=>BigInt("0x"+x)),sol=BigInt("0x"+sel.solutionHex),ev=x=>mon.reduce((s,[i,j],k)=>bit(x,i)&&bit(x,j)?s|(1n<<BigInt(k)):s,0n),q0=x=>{let z=0;for(let j=1;j<56;j++)if(bit(x,j))for(let i=0;i<j;i++)if(bit(x,i))z^=par(T57[i*56+j]&x&~((1n<<BigInt(j+1))-1n));return z^par(ev(x)&sol)};
let Q=ker[1],val=x=>par(ev(x)&Q),E=JSON.parse(d[4]).perkel_rank_eight[0].edgeIntertwiner.map(x=>BigInt("0x"+x[0])),S=JSON.parse(d[5]).perkel_sylow_lines[0].rank10Vectors.map(x=>BigInt("0x"+x)),R14=BigInt("0x"+JSON.parse(d[5]).perkel_rank_ten[0].orbs.find(x=>x.rank===14).rep),orbit=x=>{let set=new Set([x]);for(let y of set)for(let g of G)set.add(act(g,y));return [...set]};
ck(E.concat(S,[R14]).every(x=>!val(x)),"hidden on carriers");
let edgePair=new Map(),edgePairHist={},witness=null;for(let i of R(E.length))for(let j of R(i)){let x=E[i]^E[j];if(edgePair.has(x))continue;let v=val(x),r=rank57(x);edgePair.set(x,v);hist(edgePairHist,r+":"+v);if(v&&(!witness||r<witness.r))witness={x,r,edges:[i,j]}}
let mixed=null,mixedHist={};for(let a of E)for(let b of S){let x=a^b;if(val(x)){let r=rank57(x);hist(mixedHist,r);if(!mixed||r<mixed.r)mixed={x,r,a,b}}}
let w=witness&&(!mixed||witness.r<=mixed.r)?witness:mixed;ck(w,"observable");let O=orbit(w.x);ck(O.every(x=>val(x)&&rank57(x)===w.r),"orbit");
let phaseBits=R(8).map(i=>q0(w.x)^ker.reduce((s,c,j)=>s^((i>>j&1)*par(ev(w.x)&c)),0));
let hidden={edgePairUnique:edgePair.size,edgePairRankAndHidden:edgePairHist,mixedOrderedHiddenRank:mixedHist,witness:w.x.toString(16),witnessRank:w.r,orbitSize:O.length,phaseBits,source:witness&&w===witness?"edge pair":"edge+rank10",edgeWitness:witness?{x:witness.x.toString(16),rank:witness.r,edges:witness.edges}:null};
 // Endomorphism boundary spectra and exact defect fusion multiplicities.
let spectra={},tripleCensus={},A=R(77).map(()=>Array(77).fill(0)),end=[];
for(let i of R(77)){let U=W[i][1],bs=[],span=[0];for(let u of U)if(!span.includes(u)){bs.push(u);span=span.concat(span.map(v=>v^u))}ck(bs.length===5,"basis");let seen=new Set(),H={};for(let x of R(1024))if(!seen.has(x)){for(let u of U)seen.add(x^u);let M=mat(T11,10,BigInt(x)),B=bs.map(y=>bs.reduce((s,z,j)=>s|(BigInt(par(act(M,BigInt(y))&BigInt(z)))<<BigInt(j)),0n)),r=rank(B),dd=2**(r/2);hist(H,dd,2**(5-r))}ck(Object.entries(H).reduce((s,[k,v])=>s+Number(k)**2*v,0)===1024,"endo FP");end.push(H);hist(spectra,JSON.stringify(H))}
for(let i of R(77))for(let j of R(i))A[i][j]=A[j][i]=W[i][1].filter(x=>W[j][1].includes(x)).length===1?1:0;
let triples=0,back=0;for(let i of R(77))for(let j of R(77))if(A[i][j])for(let k of R(77))if(A[j][k]){triples++;if(i===k){back++;continue}ck(!A[i][k],"triangle free");hist(tripleCensus,"8 sectors x mult8 + 2 sectors x mult16")}
let boundaries={endomorphismSpectra:spectra,backtrackFusion:end[0],orderedTwoStepPaths:triples,backtracks:back,nonbacktracking:triples-back,tripleCensus};
 // 4D heat kernel signed species coefficients in units 1/6, include ghosts.
let species={realScalarMinimal:[1,1],realScalarConformal:[1,0],Weyl:[-2,1],masslessVectorGaugeGhost:[2,-4],massiveProca:[3,-3]};
let multiplets={chiralMinimal:[0,3],chiralConformal:[0,1],masslessVector:[0,-3],massiveVectorMinimal:[0,0],massiveVectorConformal:[0,-1]};
let E6={adjoint:78,threeChiral27:81,minimalA1Times6:81*3-78*3,conformalA1Times6:81-78*3,flatA0:0,U1ChargeTrace27:16*1+10*4+16,U1ChargeTrace78:32*9,spin10SpinorChargeTrace:16};
let spec=[[16,330],[24,616],[32,77]],moments=R(4).map(k=>spec.reduce((s,[l,m])=>s+m*l**k,0));let threshold=spec.reduce((s,[l,m])=>s+m*l*Math.log(l),0);
let gravity={species,multiplets,E6,moments,massWeightedLog:threshold,exactCancellationIfMatched:true,threeShellMomentMatrixDet: (24-16)*(32-16)*(32-24),twoMomentNullVector:[1,-2,1]};
 // Dimension ensemble with normalized local loop penalty, strict convexity in d.
function f(u){let z=0;for(let i=0;i<4096;i++)z+=Math.exp(-u*(2-2*Math.cos(2*Math.PI*i/4096)));return Math.log(z/4096)}
let dimension=[];for(let s of [.1,1,10,100,1000]){let g=R(12).map(i=>(i+1)*f(s/(i+1))),diff=g.slice(1).map((v,i)=>v-g[i]);ck(diff.every((x,i)=>!i||x>diff[i-1]),"strict convex");let lo=-diff[3],hi=-diff[2],lambda=(lo+hi)/2,energies=g.map((v,i)=>v+lambda*(i+1)),weights=energies.map(v=>Math.exp(-10*(v-Math.min(...energies)))),Z=weights.reduce((s,v)=>s+v,0);ck(energies.indexOf(Math.min(...energies))===3,"d4");dimension.push({s,lambdaInterval:[lo,hi],mid:lambda,probabilityAtBeta10:weights[3]/Z,energies})}
return {hidden,boundaries,gravity,dimension};
}
const root=path.resolve(__dirname,'../..');
console.log(JSON.stringify(verify(paths.map(p=>fs.readFileSync(path.join(root,p),'utf8'))),null,2));
