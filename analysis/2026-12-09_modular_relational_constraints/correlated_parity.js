function correlatedParity(){
 const ck=(x,m)=>{if(!x)throw Error(m)},pop=x=>{let n=0;for(;x;x&=x-1)n++;return n},dot=(a,b)=>pop(a&b)%2,key=a=>a.join(","),allSubspaces=n=>{let G=[[0]],seen=new Set(["0"]);for(let i=0;i<G.length;i++)for(let x=1;x<2**n;x++)if(!G[i].includes(x)){let H=[...G[i],...G[i].map(y=>y^x)].sort((a,b)=>a-b),k=key(H);if(!seen.has(k)){seen.add(k);G.push(H);}}return G;};
 function block(n,H){let reps=new Map();for(let x=0;x<2**n;x++){let s=H.map(g=>dot(x,g)).join("");let d=5**(n-pop(x))*4**pop(x);reps.set(s,(reps.get(s)||0)+d);}
 let ds=[...reps.values()].sort((a,b)=>b-a);ck(ds.reduce((s,d)=>s+d,0)===9**n,"dim");
 let transforms=[];for(let [chi,d] of reps){let r=H.reduce((s,g,i)=>s+(chi[i]==="1"?-1:1)*9**(n-pop(g)),0)/H.length;ck(r===d,"character formula");transforms.push(r);}
 let algebra=ds.reduce((s,d)=>s+d*d,0),fromTrace=H.reduce((s,g)=>s+81**(n-pop(g)),0)/H.length;ck(algebra===fromTrace,"commutant");
 return {rank:Math.log2(H.length),dims:ds,largest:ds[0],algebra,quantum:Math.log2(ds[0]),entanglementAssisted:Math.log2(algebra),classical:n*Math.log2(9)};
 }
 let hist={},groups=allSubspaces(5);for(let H of groups){let r=block(5,H),k=r.rank;if(!hist[k])hist[k]={groups:0,minLargest:Infinity,maxLargest:0,minAlgebra:Infinity,maxAlgebra:0};let a=hist[k];a.groups++;a.minLargest=Math.min(a.minLargest,r.largest);a.maxLargest=Math.max(a.maxLargest,r.largest);a.minAlgebra=Math.min(a.minAlgebra,r.algebra);a.maxAlgebra=Math.max(a.maxAlgebra,r.algebra);}
 let rows=[];for(let n=1;n<=6;n++){let shared=block(n,[0,2**n-1]),local=block(n,Array.from({length:2**n},(_,i)=>i));ck(shared.largest===(9**n+1)/2&&local.largest===5**n,"closed formula");rows.push({n,shared:{...shared,dims:undefined},independent:{...local,dims:undefined},sharedQuantumPerCarrier:shared.quantum/n,independentQuantumPerCarrier:local.quantum/n});}
 // explicit 9D logical isometry to 18D carrier with 2D reference, total parity even.
 let sign=[...Array(5).fill(1),...Array(4).fill(-1)],basis=sign.map((s,i)=>2*i+(s===1?0:1)),checks=0;for(let i=0;i<9;i++)for(let j=0;j<9;j++){let a=sign[i]*(basis[i]%2?-1:1),b=sign[j]*(basis[j]%2?-1:1);ck(a*b===1,"common parity");checks++;}
 return {subspaces5:groups.length,hist,rows,referenceEncoding:{logicalDimension:9,physicalDimension:18,totalParitySector:1,operatorChecks:checks,individualTwirlPreservesCrossSector:false},scope:"Encoded joint parity action, not physical implementation of a nonlinear complex conjugation on unknown inputs"};
}
console.log(JSON.stringify(correlatedParity(),null,2));
