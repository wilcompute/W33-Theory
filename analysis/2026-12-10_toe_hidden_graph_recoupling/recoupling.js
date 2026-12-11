const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-10_toe_intrinsic_interactions/eleven_linear_stabilizer.js","analysis/2026-12-10_symmetry_selected_topological_dynamics/witt_boundary_results.json","analysis/2026-12-10_toe_phase_defect_gravity/results.json"];
function verify(d){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},bit=(x,i)=>x>>i&1,mod=x=>(x%4+4)%4,T=JSON.parse(d[0].split("const t=")[1].split(",g=")[0]).find(x=>x.label==="11").cup.encodedTensor.map(x=>parseInt(x,16)),W=JSON.parse(d[1]).rankFourBoundaryPairs,mon=R(10).map(i=>[i,i]).concat(R(10).flatMap(j=>R(j).map(i=>[i,j]))),sol=BigInt("0x"+JSON.parse(d[2]).selection.find(x=>x.label==="11").solutionHex),cubic=[];
for(let i of R(10))for(let j of R(10))for(let k of R(10))if(i<j&&j<k&&bit(T[i*10+j],k))cubic.push([i,j,k]);for(let [l,[i,j]] of mon.entries())if(sol>>BigInt(l)&1n)cubic.push([i,j,j]);
// h(a,b,c) = sum a_i b_j c_k; cache contraction in 10-bit masks.
let H=R(1024).map(a=>R(10).map(j=>cubic.reduce((s,[i,b,k])=>b===j&&bit(a,i)?s^(1<<k):s,0))),p=R(1024).map(a=>a.toString(2).split("1").length%2^1),h=(a,b,c)=>{let z=0;for(let j of R(10))if(bit(b,j))z^=H[a][j];return p[z&c]};
let boundary=[],checks=0,phaseCensus={};for(let [label,U] of W){
let basis=[],span=[0];for(let a of U)if(!span.includes(a)){basis.push(a);span=span.concat(span.map(x=>x^a))}ck(basis.length===5,"basis");
let terms=[],sorted=new Map();
for(let i of R(5))for(let j of R(5))for(let k of R(5))if(h(basis[i],basis[j],basis[k])){
 let a=[i,j,k];if(a[0]>a[1]){terms.push([2,"L",a[0],a[1],a[2]]);[a[0],a[1]]=[a[1],a[0]]}if(a[1]>a[2]){terms.push([2,"R",a[0],a[1],a[2]]);[a[1],a[2]]=[a[2],a[1]]}if(a[0]>a[1]){terms.push([2,"L",a[0],a[1],a[2]]);[a[0],a[1]]=[a[1],a[0]]}
 let k0=a.join();sorted.set(k0,(sorted.get(k0)||0)^1);
}
for(let i of R(5)){ck(!sorted.get([i,i,i].join()),"diag");for(let j of R(5))if(i<j){let u=sorted.get([i,i,j].join())||0,v=sorted.get([i,j,j].join())||0;ck(u===v,"pair diag");if(u)terms.push([1,"B",i,j,0]);for(let k of R(5))if(j<k)ck(!sorted.get([i,j,k].join()),"cubic restriction")}}
let psi=R(32).map(a=>R(32).map(b=>mod(terms.reduce((s,[c,t,i,j,k])=>s+c*(t==="L"?bit(a,i)*bit(a,j)*bit(b,k):t==="R"?bit(a,i)*bit(b,j)*bit(b,k):bit(a,i)*bit(b,j)),0))));
for(let a of R(32))for(let b of R(32))for(let c of R(32)){ck(mod(psi[b][c]-psi[a^b][c]+psi[a][b^c]-psi[a][b])===2*h(span[a],span[b],span[c]),"trivialization");checks++}
let ix=new Map(span.map((x,i)=>[x,i]));for(let row of psi)for(let v of row)phaseCensus[v]=(phaseCensus[v]||0)+1;boundary.push({label,basis,span,psi,ix});
}
let chain=[0];for(let k=0;k<3;k++){let a=boundary[chain.at(-1)].span,idx=boundary.findIndex((b,i)=>!chain.includes(i)&&b.span.filter(x=>a.includes(x)).length===1);ck(idx>=0,"chain");chain.push(idx)}
const B=chain.map(i=>boundary[i]),ph=(b,x,y)=>b.psi[b.ix.get(x)][b.ix.get(y)],sum=a=>a.reduce((s,x)=>s^x,0),L=(b,a,u,w)=>mod(ph(b,a,u)-2*h(a,u,w)),RR=(b,u,w,a)=>mod(ph(b,w,a)+2*h(u,w,a));let rng=123456789,rand=n=>{rng=(Math.imul(rng,1664525)+1013904223)>>>0;return (rng>>>8)%n},choose=b=>b.span[rand(32)],actChecks=0,balanceChecks=0,recChecks=0,pent=0,recPhase={};
function join(a,b,mid){let t=0;function flatten(x,y){if(x.length<=1)return 0;return 2*h(x[0],sum(x.slice(1)),sum(y))+flatten(x.slice(1),y)}
t+=flatten(a,b);let x=a.at(-1),y=b[0],tail=b.slice(1);t-=2*h(x,y,sum(tail));t+=ph(mid,x,y);return {word:a.slice(0,-1).concat([x^y],tail),phase:mod(t)}}
for(let i=0;i<100000;i++){
let u=choose(B[0]),a=choose(B[0]),b=choose(B[0]),w=choose(B[1]),c=choose(B[1]),e=choose(B[1]),w2=choose(B[1]),z=choose(B[2]),z2=choose(B[2]),v=choose(B[3]);
ck(mod(ph(B[0],a,b)+L(B[0],a^b,u,w))===mod(2*h(a,b,u^w)+L(B[0],b,u,w)+L(B[0],a,b^u,w)),"left");ck(mod(RR(B[1],u,w,c)+RR(B[1],u,w^c,e))===mod(2*h(u^w,c,e)+ph(B[1],c,e)+RR(B[1],u,w,c^e)),"right");ck(mod(L(B[0],a,u,w)+RR(B[1],a^u,w,c))===mod(2*h(a,u^w,c)+RR(B[1],u,w,c)+L(B[0],a,u,w^c)),"mixed");actChecks+=3;
let j1=join([u,w^c],[w2,z],B[1]),j2=join([u,w],[c^w2,z],B[1]);ck(j1.word.join()===j2.word.join()&&mod(RR(B[1],u,w,c)+j1.phase)===mod(2*h(u^w,c,w2^z)+L(B[1],c,w2,z)+j2.phase),"balance");balanceChecks++;
let X=[u,w],Y=[w2,z],Z=[z2,v],xy=join(X,Y,B[1]),yz=join(Y,Z,B[2]),l=join(xy.word,Z,B[2]),r=join(X,yz.word,B[1]);ck(l.word.join()===r.word.join()&&mod(xy.phase+l.phase)===mod(2*h(sum(X),sum(Y),sum(Z))+yz.phase+r.phase),"recoupling");recChecks++;let a0=sum(X),a1=sum(Y),a2=sum(Z),a3=rand(1024);ck(mod(2*(h(a0,a1,a2)+h(a0,a1^a2,a3)+h(a1,a2,a3)))===mod(2*(h(a0^a1,a2,a3)+h(a0,a1,a2^a3))),"pentagon");pent++;let t=2*h(a0,a1,a2);recPhase[t]=(recPhase[t]||0)+1;
}
return {cocycleTerms:cubic,subgroups:boundary.map(({label,basis,psi})=>({label,basis,psi})),trivializationChecks:checks,phaseCensus,chain:chain.map(i=>boundary[i].label),moduleAxiomChecks:actChecks,balancedChecks:balanceChecks,recouplingChecks:recChecks,pentagonChecks:pent,recouplingPhaseCensus:recPhase,normalFormDimensions:{elementary:1024,two:32768,three:1048576}};
}
const root=path.resolve(__dirname,'../..');
console.log(JSON.stringify(verify(paths.map(p=>fs.readFileSync(path.join(root,p),'utf8'))),null,2));
