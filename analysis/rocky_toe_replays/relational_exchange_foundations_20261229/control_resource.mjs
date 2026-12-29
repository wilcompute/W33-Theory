// Single-fault resource verification supplement; node control_resource.mjs.
const assert=(x,m)=>{if(!x)throw Error(m)},pi=Math.PI,eps=1e-10;
const abs=a=>Math.hypot(...a),ca=(x,y)=>[x[0]+y[0],x[1]+y[1]],cm=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]],ph=t=>[Math.cos(t),Math.sin(t)],bit=(x,i)=>(x>>i)&1,pop=x=>x.toString(2).split("1").length-1;
const basis=(d,i)=>Array.from({length:d},(_,j)=>[+(i===j),0]),pulse=(kind,a,b,t)=>({kind,a,b,t});
function apply(v,g){
 let w=v.map(x=>x.slice());
 if(g.kind==="hop")for(let i=0;i<v.length;i++){
  if(!bit(i,g.a)||bit(i,g.b))continue;
  let j=i^(1<<g.a)^(1<<g.b),c=[Math.cos(g.t),0],s=[0,-Math.sin(g.t)];
  w[i]=ca(cm(c,v[i]),cm(s,v[j]));w[j]=ca(cm(c,v[j]),cm(s,v[i]));
 }else for(let i=0;i<v.length;i++)if(bit(i,g.a)&&bit(i,g.b))w[i]=cm(ph(g.t),v[i]);
 return w
}
const run=(v,G)=>G.reduce(apply,v),inv=G=>G.slice().reverse().map(g=>({...g,t:-g.t}));
function condSwap(c,a,b){return [pulse("diag",c,a,pi),pulse("hop",a,b,-pi/4),pulse("diag",c,a,pi),pulse("hop",a,b,pi/4),pulse("diag",c,a,pi/2),pulse("diag",c,b,pi/2)]}
const count=Array.from({length:3},(_,c)=>[...condSwap(c,3,4),...condSwap(c,3,5),...condSwap(c,3,6)]).flat();
let countChecks=0,countResidual=0,controlInvariantChecks=0,controlLeak=0;
for(let c=0;c<8;c++)for(let t=0;t<4;t++){
 let v=run(basis(128,c|(1<<(t+3))),count),target=c|(1<<(3+(t+pop(c))%4));
 for(let i=0;i<128;i++)countResidual=Math.max(countResidual,abs(ca(v[i],[-+(i===target),0])));
 countChecks++;
}
assert(count.length===54&&countResidual<eps,"QND charge");
const SUM=[...condSwap(1,3,4),...condSwap(1,3,5),...condSwap(2,3,5),...condSwap(2,3,4)];
// Even leaked meter never changes clean cat labels under ideal verification gate.
for(const G of [SUM,inv(SUM),count]) {
 const d=G===count?128:64;
 for(let c=0;c<8;c++)for(let t=0;t<d/8;t++){
   const v=run(basis(d,c|(t<<3)),G);
   for(let i=0;i<d;i++)if((i&7)!==c)controlLeak=Math.max(controlLeak,abs(v[i]));
   controlInvariantChecks++;
 }
}
assert(controlLeak<eps,"verification control invariant");
const mod=x=>(x%3+3)%3,dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0)),wt=x=>x.filter(Boolean).length;
const z=Array(9).fill(0),l=[0,1,2],g=[1,1,1],kron=(a,b)=>a.flatMap(x=>b.map(y=>mod(x*y))),L=kron(l,l),G=[kron([1,0,0],g),kron([0,1,0],g),kron([0,0,1],g),kron(g,l)];
const X=[...G.map(v=>[...v,...z]),...G.map(v=>[...z,...v]),[...L,...L]];
const Z=[...G.map(v=>[...v,...z]),...G.map(v=>[...z,...v]),[...L,...L.map(x=>mod(-x))]];
let commutationChecks=0;
for(const x of X)for(const y of Z){assert(dot(x,y)===0,"CSS commute");commutationChecks++}
function rank(A){A=A.map(x=>x.slice());let r=0;for(let c=0;c<A[0].length&&r<A.length;c++){let k=A.findIndex((x,i)=>i>=r&&x[c]);if(k<0)continue;[A[r],A[k]]=[A[k],A[r]];let a=A[r][c];A[r]=A[r].map(x=>mod(a*x));for(let j=0;j<A.length;j++)if(j!==r){let a=A[j][c];A[j]=A[j].map((x,i)=>mod(x-a*A[r][i]))}r++}return r}
assert(rank(X)===9&&rank(Z)===9&&dot(L,L)===1,"CSS ranks");
function words(x,l){if(l===0)return [[x]];let out=[];for(let a=0;a<3;a++)for(let b of words(a,l-1))for(let c of words(mod(a+x),l-1))for(let d of words(mod(a+2*x),l-1))out.push([...b,...c,...d]);return out}
const W=[0,1,2].map(x=>words(x,2)),Bell=W.flatMap(ws=>ws.flatMap(a=>ws.map(b=>[...a,...b]))),set=new Set(Bell.map(w=>w.join("")));
let supportChecks=0;
for(let w of Bell){
 for(let x of X){assert(set.has(w.map((v,i)=>mod(v+x[i])).join("")),"Bell X invariance");supportChecks++}
 for(let y of Z){assert(dot(w,y)===0,"Bell Z phase");supportChecks++}
}
assert(Bell.length===3**9&&set.size===Bell.length,"Bell support");
const Xweights=X.map(wt),Zweights=Z.map(wt),Xpulses=Xweights.reduce((s,w)=>s+162*w-60,0),Zpulses=Zweights.reduce((s,w)=>s+142*w-60,0);
const result={countPulses:count.length,countChecks,countResidual,controlInvariantChecks,controlLeak,commutationChecks,resourceStabilizerRanks:[rank(X),rank(Z)],BellSupport:Bell.length,supportChecks,Xweights,Zweights,Xpulses,Zpulses,totalVerificationPulses:Xpulses+Zpulses,dataChargePulses:18*count.length,totalWithDataChargePulses:Xpulses+Zpulses+18*count.length};
if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
