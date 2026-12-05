function newPhysics(){
 const ok=(x,s)=>{if(!x)throw Error(s)};
 // Exact integer support replay using Rocky's saved minimum word.
 const word="16:2 17:1 20:2 21:1 22:1 23:2 26:1 27:2 54:1 56:1 62:2 64:2 75:1 77:1 83:2 85:2 90:2 91:1 92:2 94:2 100:1 102:1 118:2 119:1 125:2 127:2 133:1 135:1 140:1 141:2 152:1 153:2 156:1 157:2 160:1 161:2 162:2 163:1 166:2 167:1 194:2 196:2 202:1 204:1 215:2 217:2 223:1 225:1 230:1 231:2 232:1 234:1 240:2 242:2 258:1 259:2 265:1 267:1 273:2 275:2 280:2 281:1 292:2 293:1".split(" ").map(s=>s.split(":").map(Number));
 const span=gs=>{let a=[0];for(let g of gs){if(a.includes(g))return null;a=a.concat(a.map(x=>x^g))}return a.reduce((v,x)=>v|(1n<<BigInt(x)),0n)};
 const sort=s=>[...s].sort((a,b)=>a<b?-1:a>b?1:0),low=new Set(),mid=new Set();for(let a=1;a<64;a++)for(let b=a+1;b<64;b++){let v=span([a,b]);if(v)low.add(v);for(let c=b+1;c<64;c++){let w=span([a,b,c]);if(w)mid.add(w)}}
 let A=sort(low),L=sort(mid);ok(A.length===651&&L.length===1395,"enumeration");
 let cols=word.map(([i,c])=>A.flatMap((v,j)=>(v&L[i])===v?[j]:[])),s=Array(651).fill(0),trace=[];
 word.forEach(([i,c],k)=>{for(let j of cols[k])s[j]=(s[j]+c)%3;trace.push(s.filter(Boolean).length)});
 ok(trace.at(-1)===0&&word.reduce((a,[i,c])=>a+c*c,0)%3===1,"cycle and self-pair");
 // Validate upper cycle via orthogonality.
 const pop=x=>{let n=0;while(x){x&=x-1;n++}return n},vec=v=>Array.from({length:64},(_,i)=>i).filter(i=>v>>BigInt(i)&1n);
 const G=A.map(v=>span([])|Array.from({length:64},(_,i)=>i).filter(i=>vec(v).every(j=>pop(i&j)%2===0)).reduce((s,i)=>s|(1n<<BigInt(i)),0n));
 ok(G.every(v=>word.reduce((s,[i,c])=>s+((v&L[i])===L[i]?c:0),0)%3===0),"upper");
 // Spin L/2 clock with couplings J*sqrt((j+1)(L-j))/max, exact analytic binomial evolution.
 const clocks=[];for(let l of [16,32,64,80]){let max=Math.max(...Array.from({length:l},(_,j)=>Math.sqrt((j+1)*(l-j))));let T=Math.PI*max/2;
 let samples=[0,.25,.5,.75,1].map(f=>{let p=Math.sin(Math.PI*f/2)**2,prob=Array.from({length:l+1},(_,j)=>{let b=1;for(let k=1;k<=j;k++)b*= (l-k+1)/k;return b*p**j*(1-p)**(l-j)});return {fraction:f,norm:prob.reduce((s,x)=>s+x,0),endpoint:prob[l],mean:prob.reduce((s,x,i)=>s+i*x,0)}});
 ok(samples.every(s=>Math.abs(s.norm-1)<1e-12),"clock norm");clocks.push({steps:l,maxCoupling:1,time:T,samples})}
 // Spin(10)-covariant BCS projector kernel. Exact rational eigenvalues.
 const gcd=(a,b)=>b?gcd(b,a%b):a,fr=(a,b)=>{let g=gcd(a,b);return [a/g,b/g]},mul=([a,b],[c,d])=>fr(a*c,b*d);
 let base=[1n,1n];for(let i=0;i<8;i++)base=mul(base,[BigInt(9+2*i),BigInt(18+2*i)]);
 let spectrum=[],r=[1n,1n],traceSum=0;
 const bin=(n,k)=>{if(k<0||n<k)return 0;let a=1;for(let i=1;i<=k;i++)a=a*(n-i+1)/i;return Math.round(a)};
 for(let l=0;l<=8;l++){let v=mul(base,r),d=bin(l+9,9)-bin(l+7,9),val=Number(v[0])/Number(v[1]);traceSum+=d*val;spectrum.push({degree:l,multiplicity:d,eigenvalue:v.map(String),value:val});r=mul(r,[BigInt(8-l),BigInt(17+l)])}
 ok(Math.abs(traceSum-1)<1e-12,"kernel trace");
 // Mean field ring occupation, no spread. Fixed total L. Kac normalized interaction.
 let thermal=[];for(let l of [20,40,80,160]){let lnB=[0];for(let k=1;k<=l;k++)lnB.push(lnB[k-1]+Math.log((l-k+1)/k));
 let samples=[];for(let b of [0,1,2,2.25,2.5,3,4,6]){let states=[],max=-Infinity;for(let i=0;i<=l;i++)for(let j=0;j<=l-i;j++){let k=l-i-j,E=l-(i*i+j*j+k*k)/l,w=lnB[i]+lnB[j]+lnB[k]-b*E;max=Math.max(max,w);states.push([Math.max(i,j,k)/l,w])}
 let z=0,mean=0,ordered=0,pure=0;for(let [x,w] of states){let v=Math.exp(w-max);z+=v;mean+=v*x;if(x>=.8)ordered+=v;if(x===1)pure+=v}samples.push({betaJ:b,meanMax:mean/z,dominant80:ordered/z,pure:pure/z})}
 thermal.push({L:l,samples})}
 return {clock:{word,syndromeTrace:trace,logicalPair:1,clocks},spin:{spectrum,traceSum,normalizedGap:9/17},thermal};
}
console.log(JSON.stringify(newPhysics(),null,2));
