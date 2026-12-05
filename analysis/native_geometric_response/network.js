function network(){
 const m=x=>(x%3+3)%3,ok=(x,s)=>{if(!x)throw Error(s)},omega=[ [1,0],[-.5,Math.sqrt(3)/2],[-.5,-Math.sqrt(3)/2]],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],conj=a=>[a[0],-a[1]],abs=a=>Math.hypot(...a),scale=(a,b)=>a.map(x=>x*b);
 // On shares 2,3, both logical X and Z have weight 2. Check all encoded basis terms.
 let logical=0;for(let j=0;j<3;j++)for(let a=0;a<3;a++)for(let u=0;u<3;u++)for(let v=0;v<3;v++){let x=[a,m(a+j),m(a+2*j)],y=[x[0],m(x[1]+u),m(x[2]-u)],p=m(v*(x[2]-x[1]));ok(y[1]===m(a+j+u)&&y[2]===m(a+2*(j+u))&&p===m(v*j),"logical");logical++}
 // Weyl SWAP identity using exact phase sums with integer counts.
 let swapTests=0;for(let i=0;i<3;i++)for(let j=0;j<3;j++){let output=Array.from({length:9},()=>[0,0,0]);for(let u=0;u<3;u++)for(let v=0;v<3;v++){let k=m(i+u),l=m(j-u),p=m(v*(i-j+u));output[3*k+l][p]++}for(let k=0;k<9;k++){let [a,b,c]=output[k];ok(k===3*j+i?a-b===3&&b===c:a===b&&b===c,"swap");swapTests++}}
 // Ring frustration in X-basis: twist around ring, count defect histogram exactly by enumeration.
 let rings=[];for(let L of [3,4,5,6,7,8])for(let flux of [0,1,2]){let hist=Array(L+1).fill(0);for(let s=0;s<3**L;s++){let a=Array.from({length:L},(_,i)=>Math.floor(s/3**i)%3),k=0;for(let j=0;j<L;j++)k+=+(m(a[(j+1)%L]-a[j]-(j===L-1?flux:0))!==0);hist[k]++}let min=hist.findIndex(Boolean);ok(min===(flux===0?0:1)&&hist[min]===(flux===0?3:3*L),"holonomy");rings.push({L,flux,minDefects:min,groundDegeneracy:hist[min],hist})}
 // Protected logical partial-SWAP brickwork in one-excitation sector. Compare strict cone and ballistic spreading.
 const N=129,mid=64;let runs=[];for(let theta of [.2,.5,1,Math.PI/2]){let v=Array.from({length:N},(_,i)=>[+(i===mid),0]),c=Math.cos(theta),s=Math.sin(theta),samples=[],maxNorm=0;for(let t=1;t<=24;t++){for(let parity=0;parity<2;parity++){let w=v.map(a=>a.slice());for(let i=parity;i<N-1;i+=2){w[i]=add(scale(v[i],c),mul([0,-s],v[i+1]));w[i+1]=add(scale(v[i+1],c),mul([0,-s],v[i]))} // unpaired endpoints not reached
 v=w}
 let p=v.map(a=>abs(a)**2),norm=p.reduce((a,b)=>a+b,0);maxNorm=Math.max(maxNorm,Math.abs(norm-1));ok(p.every((x,i)=>Math.abs(i-mid)<=2*t||x===0),"causal");if([4,8,16,24].includes(t))samples.push({t,variance:p.reduce((s,x,i)=>s+x*(i-mid)**2,0),return:p[mid],support:p.filter(x=>x>1e-15).length})}runs.push({theta,maxNorm,samples})}
 return {logicalTests:logical,swapTests,rings,runs};
}
console.log(JSON.stringify(network(),null,2));
