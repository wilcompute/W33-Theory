function recursion(){
 const mod=x=>(x%3+3)%3,ok=(x,s)=>{if(!x)throw Error(s)};
 // Construct concatenated self-dual CSS checks and logical representative.
 let H=[],l=[1],levels=[];
 function rank(M){let B=[];for(let v of M){v=v.slice();for(let [p,b] of B){let t=v[p];if(t)v=v.map((x,i)=>mod(x-t*b[i]))}let p=v.findIndex(Boolean);if(p>=0){let t=v[p];B.push([p,v.map(x=>mod(x*t))])}}return B.length}
 for(let m=1;m<=4;m++){let n=l.length,N=3*n,old=H,newH=[];for(let b=0;b<3;b++)for(let r of old)newH.push(Array.from({length:N},(_,i)=>Math.floor(i/n)===b?r[i%n]:0));newH.push([...l,...l,...l]);let newL=[...l,...l.map(x=>mod(-x)),...Array(n).fill(0)];H=newH;l=newL;
 let dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0));ok(H.every(a=>dot(a,l)===0&&H.every(b=>dot(a,b)===0)),"CSS");ok(dot(l,l)===2**m%3,"logical norm");ok(rank(H)===(N-1)/2,"rank");let exact=null;
 if(m<=2){let good=Array(N+1).fill(0),min=N+1;for(let e=0;e<2**N;e++){let avail=Array.from({length:N},(_,i)=>i).filter(i=>!(e>>i&1)),E=Array.from({length:N},(_,i)=>i).filter(i=>e>>i&1),r=rank(H.map(h=>E.map(i=>h[i]))),has=rank(H.concat([l]).map(h=>E.map(i=>h[i])))===r;let rec=(mask,dep)=>dep===0?mask===0:[0,1,2].filter(b=>rec((mask>>(b*3**(dep-1)))&((1<<3**(dep-1))-1),dep-1)).length>=2;ok(has===rec(e,m),"erasure recursion");if(has)good[E.length]++;else min=Math.min(min,E.length)}exact={goodByErasedWeight:good,minErasureFailure:min}}
 let p=.5,derivative=(1.5)**m,response=[];for(let x of [.4,.45,.49,.5,.51,.55,.6]){let f=x;for(let j=0;j<m;j++)f=3*f*f-2*f*f*f;response.push([x,f])}
 levels.push({m,N,rank:rank(H),logicalWeight:l.filter(Boolean).length,minimumSupportCount:String(3n**BigInt(2**m-1)),checkCount:N-1,normalizedSyndromeMean:2/3,normalizedSyndromeVariance:2/(9*(N-1)),spectralGap:1,derivative,response,exact})}
 let widths=[];for(let m of [1,2,4,8,12,16,24]){function f(x){for(let j=0;j<m;j++)x=3*x*x-2*x*x*x;return x}let a=0,b=.5;for(let k=0;k<60;k++){let c=(a+b)/2;if(f(c)<.1)a=c;else b=c}let width=1-2*(a+b)/2;widths.push({m,width,rescaled:width*1.5**m})}
 return {levels,widths,criticalSlope:1.5,volumeScalingExponent:Math.log(1.5)/Math.log(3),distanceScalingExponent:Math.log(1.5)/Math.log(2)};
}
console.log(JSON.stringify(recursion(),null,2));
