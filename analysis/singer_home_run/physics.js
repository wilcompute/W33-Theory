function physics(){
 const ok=(x,s)=>{if(!x)throw Error(s)},mod=(x,p)=>((x%p)+p)%p;
 // Exact orbit logical coefficient from point syndromes of the selected period-four mask.
 const coord=x=>Array.from({length:4},(_,i)=>Math.floor(x/3**i)%3),enc=v=>v.reduce((s,x,i)=>s+mod(x,3)*3**i,0),sc=(x,a)=>enc(coord(x).map(v=>v*a)),sum=(x,y)=>enc(coord(x).map((v,i)=>v+coord(y)[i])),canon=x=>sc(x,coord(x).find(Boolean));
 const P=[...new Set(Array.from({length:80},(_,i)=>canon(i+1)))].sort((a,b)=>a-b);
 const step=x=>{let t=Math.floor(x/27),y=x%27;return enc([-2*t,y%3-t,Math.floor(y/3)%3,Math.floor(y/9)%3])};
 let u=[1,3,canon(sum(1,3)),canon(sum(1,sc(3,2)))],T=[];for(let i=0;i<40;i++){T.push(u.slice().sort((a,b)=>a-b));u=u.map(x=>canon(step(x)))}
 const mask=u=>u.reduce((s,x)=>s|(1n<<BigInt(P.indexOf(x))),0n),pop=x=>{let n=0;while(x){x&=x-1n;n++}return n};
 const indices=Array.from({length:10},(_,i)=>4*i+3),columns=indices.map(i=>mask(T[i])),N=1<<10,synd=[0n],energy=[0];for(let m=1;m<N;m++){let b=m&-m;synd[m]=synd[m^b]^columns[Math.log2(b)];energy[m]=pop(synd[m])}
 ok(energy[N-1]===0&&energy.slice(1,N-1).every(Boolean),"proper subset cycle");
 const gcd=(a,b)=>b?gcd(b,a%b):a,frac=(a,b)=>{let g=gcd(a,b);return [a/g,b/g]},add=([a,b],[c,d])=>frac(a*d+b*c,b*d);
 let C=[[1n,1n]];for(let m=1;m<N;m++){let z=[0n,1n];for(let i=0;i<10;i++)if(m>>i&1)z=add(z,C[m^(1<<i)]);C[m]=m===N-1?z:frac(z[0],z[1]*BigInt(energy[m]))}
 let coeff=C[N-1];let energies={};for(let e of energy)energies[e]=(energies[e]||0)+1;
 let minBarrier=[0];for(let m=1;m<N;m++){let best=99;for(let i=0;i<10;i++)if(m>>i&1)best=Math.min(best,Math.max(energy[m],minBarrier[m^(1<<i)]));minBarrier[m]=best}
 // All nonzero Fourier modes and nearest approach to each Weyl corner.
 const cases=[[40,[1,4,13]],[364,[1,6,237]],[3280,[1,1096,2647]]];
 let dirac=[];for(let [n,a] of cases){let exact=[],nearest=Array.from({length:8},()=>({dist:Infinity})),wilsonMin=Infinity,naiveMin=Infinity;
  for(let k=0;k<n;k++){let theta=a.map(b=>2*Math.PI*mod(k*b,n)/n),s=theta.reduce((t,x)=>t+Math.sin(x)**2,0),w=theta.reduce((t,x)=>t+1-Math.cos(x),0),d=Math.sqrt(s+w*w);
   if(s<1e-20)exact.push({k,corner:theta.reduce((t,x,i)=>t+(Math.cos(x)<0?1<<i:0),0),chirality:Math.sign(theta.reduce((t,x)=>t*Math.cos(x),1)),wilsonEnergy:d});else naiveMin=Math.min(naiveMin,Math.sqrt(s));
   if(k)wilsonMin=Math.min(wilsonMin,d);
   for(let c=0;c<8;c++){let dis=Math.sqrt(theta.reduce((t,x,i)=>{let y=x-((c>>i&1)*Math.PI);y=Math.atan2(Math.sin(y),Math.cos(y));return t+y*y},0));if(dis<nearest[c].dist)nearest[c]={k,dist:dis,naive:Math.sqrt(s),wilson:d,chirality:(pop(BigInt(c))%2?-1:1)}}
  }
  dirac.push({N:n,axes:a,exact,nearest,naiveMin,wilsonMin})
 }
 // Compare code-rate per root contact neighbor, with fixed binary carriers.
 let rate=[];for(let q of [2,3,4,5,7,8,9,11,13,16,17,19]){let R=1;for(let j=1;j<100;j++)R*=(1-q**(-j))*(1-q**(-(2*j-1)));rate.push({q,R,degree:q*(q+1),perContact:R/(q*(q+1)),binaryAdmissible:q%2===1})}
 ok(rate.filter(x=>x.binaryAdmissible).sort((a,b)=>b.perContact-a.perContact)[0].q===3,"selection");
 // Enumerate all 130 lines and all Singer orbits, conditional topology selection at fixed 40 occupied vertices.
 let lm=new Map();for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){let a=P[i],b=P[j],l=[a,b,canon(sum(a,b)),canon(sum(a,sc(b,2)))].sort((a,b)=>a-b);lm.set(l.join(","),l)}
 let L=[...lm.values()],remaining=new Set(lm.keys()),orbits=[];
 while(remaining.size){let key=remaining.values().next().value,l=lm.get(key),O=[];while(remaining.has(l.join(","))){remaining.delete(l.join(","));O.push(l);l=l.map(x=>canon(step(x))).sort((a,b)=>a-b)}
  let n=O.length,offset=O.flatMap((u,i)=>i&&u.some(x=>O[0].includes(x))?[i]:[]),gap=null,treeEntropy=null;
  if(offset.length){let spec=Array.from({length:n-1},(_,k)=>offset.reduce((s,d)=>s+1-Math.cos(2*Math.PI*(k+1)*d/n),0));gap=Math.min(...spec);treeEntropy=spec.reduce((s,x)=>s+Math.log(x),0)/n}
  orbits.push({size:n,degree:offset.length,offset,gap,logDetPerVertex:treeEntropy})
 }
 ok(orbits.map(x=>x.size).sort((a,b)=>a-b).join(",")==="10,40,40,40","orbits");
 // Enumerate all nondegenerate alternating forms up to scalar, W33 overlap with selected orbit.
 const dot=(a,b,c)=>{let x=coord(a),y=coord(b),k=0,s=0;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)s+=c[k++]*(x[i]*y[j]-x[j]*y[i]);return mod(s,3)};
 let overlap={},max=0,forms=0;
 for(let i=1;i<729;i++){let c=Array.from({length:6},(_,j)=>Math.floor(i/3**j)%3);if(c.find(Boolean)!==1)continue;let pf=mod(c[0]*c[5]-c[1]*c[4]+c[2]*c[3],3);if(!pf)continue;forms++;let n=T.filter(u=>dot(u[0],u[1],c)===0).length;overlap[n]=(overlap[n]||0)+1;max=Math.max(max,n)}
 ok(forms===234,"forms");
 return {virtual:{indices,syndromeEnergyHistogram:energies,coefficientNumerator:coeff[0].toString(),coefficientDenominator:coeff[1].toString(),coefficient:Number(coeff[0])/Number(coeff[1]),monotoneBarrier:minBarrier[N-1]},dirac,rate,orbits,W33Overlap:{forms,histogram:overlap,max}};
}
console.log(JSON.stringify(physics(),null,2));
