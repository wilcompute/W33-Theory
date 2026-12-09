function parity(){
 const ck=(x,m)=>{if(!x)throw Error(m)},mod=x=>(x%3+3)%3,key=a=>a.join(""),V=Array.from({length:81},(_,i)=>Array.from({length:4},(_,j)=>Math.floor(i/3**j)%3)),idx=new Map(V.map((x,i)=>[key(x),i])),neg=a=>a.map(x=>mod(-x)),dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0)),sym=(a,b)=>mod(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1]),planes=new Map();
 for(let a of V)for(let b of V)if(!sym(a,b)){let s=new Set();for(let i=0;i<3;i++)for(let j=0;j<3;j++)s.add(idx.get(key(a.map((x,k)=>mod(i*x+j*b[k])))));if(s.size===9)planes.set([...s].sort((a,b)=>a-b).join(","),[a,b]);}
 const keys=V.filter(a=>a.every(x=>!x)||a.find(x=>x)===1),coarse=[],fine=[];for(let [a,b] of planes.values()){for(let i=0;i<3;i++)for(let j=0;j<3;j++)fine.push(V.map(v=>Number(dot(a,v)===i&&dot(b,v)===j)));for(let [i,j] of [[0,0],[0,1],[1,0],[1,1],[1,2]])coarse.push(V.map(v=>Number(dot(a,v)===i&&dot(b,v)===j||dot(a,v)===mod(-i)&&dot(b,v)===mod(-j))));}
 const rank=(M,p=101)=>{let A=M.map(r=>r.map(x=>(x%p+p)%p)),n=0;for(let j=0;j<A[0].length;j++){let i=n;while(i<A.length&&!A[i][j])i++;if(i===A.length)continue;[A[i],A[n]]=[A[n],A[i]];let z=1;while(z*A[n][j]%p!==1)z++;for(let k=j;k<A[n].length;k++)A[n][k]=A[n][k]*z%p;for(let i=n+1;i<A.length;i++){let z=A[i][j];if(z)for(let k=j;k<A[i].length;k++)A[i][k]=(A[i][k]-z*A[n][k]+p*p)%p;}n++;}return n;};
 let r=rank(coarse);ck(r===41&&keys.length===41,"coarse rank");let odd=0;for(let a of keys.slice(1)){let i=idx.get(key(a)),j=idx.get(key(neg(a)));ck(coarse.every(row=>row[i]===row[j]),"odd null");odd++;}
 let G=Array.from({length:81},(_,i)=>Array.from({length:81},(_,j)=>coarse.reduce((s,r)=>s+r[i]*r[j],0)));
 // weighted coarse outcomes recover fine Gram on even subspace: weight1 for zero, 1/2 for pair.
 let checks=0;for(let i=0;i<81;i++)for(let j=0;j<81;j++){let q=coarse.reduce((s,r,k)=>s+(k%5===0?2:1)*r[i]*r[j],0),negj=idx.get(key(neg(V[j])));ck(q===36*(Number(i===j)+Number(i===negj))+8,"weighted frame");checks++;}
 // normalized Choi transpose and depolarizing mixture, min CP eigenvalue for noisy transpose.
 const d=9,rows=[0,.05,.1,.15,1].map(t=>({transposeWeight:t,symmetricEigenvalue:(1-t)/d**2+t/d,antisymmetricEigenvalue:(1-t)/d**2-t/d,pureStateFidelity:t+(1-t)/d}));
 const p=25/41,ea=-p*Math.log2(p)-(1-p)*Math.log2(1-p)+2*(p*Math.log2(5)+(1-p)*Math.log2(4));
 ck(Math.abs(ea-Math.log2(41))<1e-12,"capacity");
 return {contexts:planes.size,fineOutcomes:fine.length,coarseOutcomes:coarse.length,fineRank:rank(fine),coarseRank:r,oddNullDirections:odd,weightedGramChecks:checks,parityOperatorAlgebraDimension:25+16,hiddenCrossBlockDimension:40,capacityBits:{classical:Math.log2(9),quantum:Math.log2(5),entanglementAssisted:ea},optimalEAParityProbability:p,transposeCPThreshold:1/(d+1),universalTransposeFidelity:2/(d+1),transposeChoiMultiplicities:[45,36],rows,ChoiIdentityParityOverlap:1/9,equalPriorMaxEntangledDiscrimination:(1+Math.sqrt(1-1/81))/2,balancedParityDiscrimination:1};
}
console.log(JSON.stringify(parity(),null,2));
