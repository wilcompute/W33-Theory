function tensorHP(){
const R=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),assert=(x,m)=>{if(!x)throw Error(m||"assert")};
let B=[[[1,0,0],[0,0,0],[0,0,0]],[[0,0,0],[0,1,0],[0,0,0]],[[0,0,0],[0,0,0],[0,0,1]],...[[0,1],[0,2],[1,2]].map(([a,b])=>R(3).map(i=>R(3).map(j=>((i===a&&j===b)||(i===b&&j===a))?1/Math.sqrt(2):0)))],modes=[];
for(let q0 of [[1,0,0],[1,1,0],[1,1,1],[1,2,3]]){let q=q0.map(x=>x/Math.sqrt(dot(q0,q0))),c=B.map(b=>dot(q,b.map(r=>dot(r,q)))-sum(b.map((r,i)=>r[i]))),m=R(3).map(i=>B.map(b=>dot(b[i],q))),res=Math.max(...m.map(a=>Math.abs(dot(a,c))));assert(res<1e-12);
let results=[];for(let S of [2,4,10,40,100]){let err=0;for(let n=0;n<=2*S;n++){let up=n<2*S?Math.sqrt((2*S-n)*(n+1)/(2*S)):0,down=n>0?Math.sqrt((2*S-n+1)*n/(2*S)):0;err=Math.max(err,Math.abs(up*up-down*down-(1-n/S)))}assert(err<1e-12);
let nMax=Math.min(2,2*S),bound=m.map(a=>nMax/S*Math.max(...a.map((x,i)=>Math.abs(x*c[i])))),actual=R(3).map(j=>{let best=0;for(let k=0;k<6;k++)best=Math.max(best,Math.abs(nMax*c[k]*m[j][k]/S));return best});assert(bound.every((x,i)=>Math.abs(x-actual[i])<1e-12));results.push({S,nMax,commutatorResidual:err,anomalyNorm:actual})}
modes.push({q,c,m,canonicalResidual:res,results})}
return {modes,traceNoGo:"finite-dimensional [h,pi]=iI impossible",interpretation:"six collective spins per cell; fixed canonical Fourier comparator, no microscopic spatial Hamiltonian"}
}
console.log(JSON.stringify(tensorHP(),null,2));
