function matterClockConstants(){
 const ok=(v,s)=>{if(!v)throw Error(s)},gcd=(a,b)=>b?gcd(b,a%b):a,fr=(a,b)=>{let g=gcd(a,b);return [a/g,b/g]},add=([a,b],[c,d])=>fr(a*d+b*c,b*d),mul=([a,b],[c,d])=>fr(a*c,b*d),bin=(n,k)=>{let a=1n;for(let j=1;j<=k;j++)a=a*BigInt(n-j+1)/BigInt(j);return a};
 let moments=[[1n,1n]];for(let r=1;r<=4;r++)moments.push(mul(moments[r-1],[BigInt(2*r-1),BigInt(2*r+8)]));
 let weights=Array.from({length:17},()=>[0n,1n]);for(let r=0;r<=8;r+=2)for(let k=0;k<=8-r;k++){let a=bin(8,r)*bin(8-r,k)*2n**BigInt(r);weights[r+2*k]=add(weights[r+2*k],mul([a,65536n],moments[r/2]))}
 let lambda=weights.reduce(add,[0n,1n]);ok(lambda[0]===7429n&&lambda[1]===327680n,"norm");
 let probs=weights.map(w=>mul(w,[lambda[1],lambda[0]])),mean=probs.reduce((s,[a,b],i)=>s+2*i*Number(a)/Number(b),0),variance=probs.reduce((s,[a,b],i)=>s+(2*i-mean)**2*Number(a)/Number(b),0);
 ok(Math.abs(mean-16)<1e-12&&probs.every(([a],i)=>i%2===0||a===0n),"number symmetry");
 let hopping={modes:32,groundHoppingNormSquared:16,secondOrderCoefficient:-8,finiteTwoSiteGap:9/17,strictGapIfAbsHoppingBelow:9/(17*64),numberDistribution:probs.map(([a,b],i)=>({N:2*i,p:[a.toString(),b.toString()],value:Number(a)/Number(b)})),mean,variance};
 let clocks=[];for(let L of [16,32,64,80,128]){let p=Array.from({length:3*L},(_,i)=>{let a=Math.floor(i/L),j=i%L;return j===L-1?((a+1)%3)*L:i+1}),seen=new Set(),i=0;while(!seen.has(i)){seen.add(i);i=p[i]}ok(seen.size===3*L&&i===0,"clock orbit");let spectra=Array.from({length:3},(_,q)=>Array.from({length:L},(_,k)=>-2*Math.cos(2*Math.PI*(k+q/3)/L)));let minima=spectra.map(a=>Math.min(...a)),splitting=minima[1]-minima[0];clocks.push({L,permutationOrder:seen.size,stationaryDimension:1,sectorMinima:minima,sectorSplit:splitting,scaledSplit:splitting*L*L})}
 function rotor(g,M){let n=2*M+1,A=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?g*g*(i-M)**2/2+1/(g*g):Math.abs(i-j)===1?-1/(2*g*g):0)),V=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
 for(let iter=0;iter<100*n*n;iter++){let a=0,b=1,v=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(A[i][j])>v){v=Math.abs(A[i][j]);a=i;b=j}if(v<1e-12)break;let t=.5*Math.atan2(2*A[a][b],A[b][b]-A[a][a]),c=Math.cos(t),s=Math.sin(t),aa=A[a][a],bb=A[b][b],ab=A[a][b];A[a][a]=c*c*aa-2*c*s*ab+s*s*bb;A[b][b]=s*s*aa+2*c*s*ab+c*c*bb;A[a][b]=A[b][a]=0;for(let k=0;k<n;k++){if(k!==a&&k!==b){let x=A[k][a],y=A[k][b];A[k][a]=A[a][k]=c*x-s*y;A[k][b]=A[b][k]=s*x+c*y}let x=V[k][a],y=V[k][b];V[k][a]=c*x-s*y;V[k][b]=s*x+c*y}}
 let order=Array.from({length:n},(_,i)=>i).sort((a,b)=>A[a][a]-A[b][b]),v=V.map(r=>r[order[0]]),e2=v.reduce((s,x,i)=>s+x*x*(i-M)**2,0),cos=v.slice(1).reduce((s,x,i)=>s+x*v[i],0);
 return {g,M,ground:A[order[0]][order[0]],gap:A[order[1]][order[1]]-A[order[0]][order[0]],electricVariance:e2,wilsonExpectation:cos,boundaryProbability:v[0]**2+v.at(-1)**2}}
 let rotors=[];for(let g of [.4,.6,1,1.5,2,3]){let a=rotor(g,14),b=rotor(g,20);ok(Math.abs(a.gap-b.gap)<1e-7,"cutoff");rotors.push({...b,cutoffGapDifference:Math.abs(a.gap-b.gap)})}
 return {hopping,clocks,rotors};
}
console.log(JSON.stringify(matterClockConstants(),null,2));
