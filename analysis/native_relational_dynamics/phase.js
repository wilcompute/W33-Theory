function phase(){
 const ok=(x,s)=>{if(!x)throw Error(s)},pop=x=>{let k=0;while(x){x&=x-1;k++}return k};
 function J(v,i){let w=Array(v.length).fill(0);for(let x=0;x<v.length;x++)w[x^(1<<i)]+=((x>>i)&1?-1:1)*v[x];return w}
 let results=[];for(let n=2;n<=12;n++){let N=2**n,v=Array(N).fill(0);v[0]=1;for(let i=1;i<n;i++){let w=J(J(v,0),i);v=v.map((x,j)=>x-w[j])}
 let u=J(v,0),norm=v.reduce((s,x)=>s+x*x,0),orth=v.reduce((s,x,i)=>s+x*u[i],0),tests=0;ok(norm===N/2&&orth===0,"plane");for(let i=0;i<n;i++){ok(J(v,i).every((x,j)=>x===u[j])&&J(u,i).every((x,j)=>x===-v[j]),"aligned");tests+=2}
 let multiplicities={};for(let s=0;s<N;s++){let w=0;for(let i=1;i<n;i++)w+=((s>>i)^(s>>(i-1)))&1;multiplicities[w]=(multiplicities[w]||0)+1}
 ok(Object.values(multiplicities).reduce((s,x)=>s+x,0)===N&&multiplicities[0]===2,"spectrum");
 results.push({n,phaseDimension:N,alignedDimension:2,alignmentTests:tests,integerBasisNorm:norm,fullRealDimension:2**(n+1),gap:1,chainEnergyMultiplicity:multiplicities})}
 let therm=[];for(let n of [8,32,128,512])for(let b of [1,2,4,6])therm.push({n,betaGap:b,perfect:Math.exp(-(n-1)*Math.log1p(Math.exp(-b))),endCorrelation:Math.tanh(b/2)**(n-1)});
 // exact intertwining on two local realified complex scalar maps, arbitrary integer real/imaginary components.
 let v=[1,0,0,1].map((x,i)=>i===3?-x:x),u=J(v,0),tests=0;for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++)for(let c=-3;c<=3;c++)for(let d=-3;d<=3;d++){let apply=(v,i,a,b)=>{let w=J(v,i);return v.map((x,j)=>a*x+b*w[j])};let r=apply(apply(v,0,a,b),1,c,d),s=v.map((x,i)=>(a*c-b*d)*x+(a*d+b*c)*u[i]);ok(r.every((x,i)=>x===s[i]),"composition");tests++}
 return {results,thermal:therm,compositionTests:tests};
}
console.log(JSON.stringify(phase(),null,2));
