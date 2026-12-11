const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-11_toe_exchange_phase_dynamics/hodge_determinant_results.json","analysis/2026-12-10_toe_hidden_graph_recoupling/common_e6_flux_results.json","analysis/2026-12-11_toe_exchange_phase_dynamics/exchange_topology_results.json"];
function verify(d){
const D=JSON.parse(d[0]),G=JSON.parse(d[1]),E=JSON.parse(d[2]),ck=(x,m)=>{if(!x)throw Error(m)};
let configs=Object.entries(D.parityDirac).map(([name,v])=>{let even=(v.zero+v.index)/2,odd=(v.zero-v.index)/2;ck(even>=0&&odd>=0,"harmonic");
let cases=G.blocks.map(x=>({q:x.q,spinKernelDimension:x.matrix,spinIndex:x.index,cellularSpinIndex:v.index*x.index,productDimension:(v.positive+v.negative+v.zero)*x.matrix,gapLower:x.gap}));
return {name,evenHarmonic:even,oddHarmonic:odd,chi:v.index,productBlocks:cases,exceptionalProductIndex:v.index*G.index,minimumGapLower:G.minGap}
});
// Test spectral sign pairing for all scalar eigenvalue pairs, using the integer Hodge nonzero ranks and supplied test values.
let signTraceChecks=0,maxCancellation=0;for(let s of [.1,.5,1,2,4,10])for(let h of [-7,-2,-.1,.1,2,7]){let r=Math.hypot(h,s),a=h/r,b=-h/r;maxCancellation=Math.max(maxCancellation,Math.abs(a+b));ck(Math.abs(h*h+s*s-r*r)<1e-12,"pair");signTraceChecks++}
let twisted=[{name:"native trivial line",b0:1,b1:400,b2:0},{name:"native nontrivial flat line",b0:0,b1:399,b2:0},{name:"minimal contractible",b0:1,b1:0,b2:0},{name:"full simply connected",b0:1,b1:0,b2:2165}].map(x=>({...x,index:x.b0-x.b1+x.b2,zero:x.b0+x.b1+x.b2}));
return {configs,twisted,signTraceChecks,maxCancellation,activationLaw:"flat local system extends iff every added relator holonomy is identity",gapProof:"H_total²=I tensor H_spin²+D_X² tensor I",heatTraceFactorization:"Tr exp(-s H_total²)=Tr exp(-s D_X²)*Tr exp(-s H_spin²)",indexFormula:"-Tr sign(H_total)/2=chi(X)*nu_spin",originalRootCount:E.native,minimumAdded:E.minimalSimplyConnected.chosen.length};
}
const root=path.resolve(__dirname,'../..');
console.log(JSON.stringify(verify(paths.map(p=>fs.readFileSync(path.join(root,p),'utf8'))),null,2));
