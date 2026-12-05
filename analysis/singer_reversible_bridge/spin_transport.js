function spinAndTransport(){
 const ok=(x,s)=>{if(!x)throw Error(s)},pop=x=>{let n=0;while(x){x&=x-1;n++}return n},I=Array.from({length:32},(_,i)=>[i,0]);
 const mul=(A,B)=>B.map(([j,p])=>[A[j][0],(A[j][1]+p)%4]),tr=A=>{let B=[];A.forEach(([j,p],i)=>B[j]=[i,p]);return B},adj=A=>tr(A).map(([j,p])=>[j,(4-p)%4]),neg=A=>A.map(([j,p])=>[j,(p+2)%4]),eq=(A,B)=>A.every(([j,p],i)=>j===B[i][0]&&p===B[i][1]);
 const gam=Array.from({length:10},(_,a)=>{let j=a>>1;return I.map(([i])=>[i^(1<<j),(2*(pop(i&((1<<j)-1))%2)+(a%2?(1+2*((i>>j)&1)):0))%4])});
 for(let a=0;a<10;a++)for(let b=0;b<10;b++)ok(eq(mul(gam[a],gam[b]),a===b?I:neg(mul(gam[b],gam[a]))),"Clifford");
 const C=[0,2,4,6,8].reduce((s,i)=>mul(s,gam[i]),I),even=I.filter(([i])=>pop(i)%2===0).map(([i])=>i),B=gam.map(g=>mul(C,g));
 for(let a=0;a<10;a++){ok(eq(B[a],tr(B[a]))&&even.every(i=>even.includes(B[a][i][0])),"symmetric chiral");for(let b=0;b<10;b++)ok(eq(mul(adj(B[a]),B[b]),a===b?I:neg(mul(adj(B[b]),B[a]))),"mass norm")}
 let tests=0;for(let i=0;i<10;i++)for(let j=i+1;j<10;j++){let T=mul(gam[i],gam[j]);for(let a=0;a<10;a++){
 let L=mul(tr(T),B[a]),R=mul(B[a],T);ok(a===i?eq(L,B[j])&&eq(R,B[j]):a===j?eq(L,neg(B[i]))&&eq(R,neg(B[i])):eq(L,neg(R)),"covariance");tests++
 }}
 const center=gam.reduce((s,g)=>mul(s,g),I);ok(even.every(i=>center[i][0]===i&&center[i][1]===center[even[0]][1]&&center[i][1]%2),"center");
 let vectors=[[1,0,0,0,0,0,0,0,0,0],Array(10).fill(1),Array.from({length:10},(_,i)=>i-4)],res=0;
 for(let v of vectors){let norm=Math.hypot(...v);v=v.map(x=>x/norm);let M=even.map(i=>even.map(j=>{let r=0,s=0;for(let a=0;a<10;a++){let [k,p]=B[a][j];if(k===i){r+=v[a]*[1,0,-1,0][p];s+=v[a]*[0,1,0,-1][p]}}return [r,s]}));for(let i=0;i<16;i++)for(let j=0;j<16;j++){let r=0,s=0;for(let k=0;k<16;k++){let [a,b]=M[k][i],[c,d]=M[k][j];r+=a*c+b*d;s+=a*d-b*c}res=Math.max(res,Math.hypot(r-(i===j?1:0),s))}}
 // Build exact Singer closed loop via local transpositions; spread edges routed through intermediate contact.
 const md=x=>(x%3+3)%3,c=x=>Array.from({length:4},(_,i)=>Math.floor(x/3**i)%3),e=v=>v.reduce((s,x,i)=>s+md(x)*3**i,0),sc=(x,a)=>e(c(x).map(v=>v*a)),su=(x,y)=>e(c(x).map((v,i)=>v+c(y)[i])),ca=x=>sc(x,c(x).find(Boolean));
 const P=[...new Set(Array.from({length:80},(_,i)=>ca(i+1)))].sort((a,b)=>a-b),lm=new Map();for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){let a=P[i],b=P[j],u=[a,b,ca(su(a,b)),ca(su(a,sc(b,2)))].sort((a,b)=>a-b);lm.set(u.join(","),u)}
 const L=[...lm.values()].sort((a,b)=>a[0]-b[0]||a[1]-b[1]||a[2]-b[2]||a[3]-b[3]),N=L.length,all=Array.from({length:N},(_,i)=>i);
 const step=x=>{let t=Math.floor(x/27),y=x%27;return e([-2*t,y%3-t,Math.floor(y/3)%3,Math.floor(y/9)%3])},p=L.map(u=>{let s=u.map(x=>ca(step(x))).sort((a,b)=>a-b).join(",");return L.findIndex(v=>v.join(",")===s)});
 const adjc=(i,j)=>i!==j&&L[i].some(x=>L[j].includes(x));let rem=new Set(all),orbs=[];while(rem.size){let i=rem.values().next().value,o=[];while(rem.has(i)){rem.delete(i);o.push(i);i=p[i]}orbs.push(o)}
 let gates=[],direct=0,routed=0;for(let o of orbs)for(let j=o.length-1;j>0;j--){let a=o[0],b=o[j];if(adjc(a,b)){gates.push([a,b]);direct++}else{let k=all.find(k=>adjc(a,k)&&adjc(k,b));ok(k!==undefined,"route");gates.push([a,k],[k,b],[a,k]);routed++}}
 // physical pullback permutation produced by swaps is p or inverse depending convention.
 let x=all.slice();for(let [a,b] of gates){ok(adjc(a,b),"contact");[x[a],x[b]]=[x[b],x[a]]}ok(x.every((v,i)=>v===p[i]),"loop permutation");
 return {spin:{gammaRelations:100,covarianceTests:tests,symmetricMassMatrices:10,spinorDimension:even.length,centerPhasePower:center[even[0]][1],fixedVectorMassResidual:res,massMatrices:B.map(b=>even.map(i=>[even.indexOf(b[i][0]),b[i][1]]))},transport:{orbits:orbs.map(x=>x.length),direct,routed,contactSteps:gates.length,gates,permutation:p}};
}
console.log(JSON.stringify(spinAndTransport(),null,2));
