function magic(){
 const mod=(x,n=3)=>(x%n+n)%n,ok=(x,s)=>{if(!x)throw Error(s)},f=[0,1,-1],corrections=[];
 for(let m=0;m<3;m++){let d=f.map((x,i)=>mod(x-f[mod(i+m)],9)),a=-d[0];let matches=[];for(let b=0;b<3;b++)for(let c=0;c<3;c++)if(d.every((x,i)=>mod(x+a-3*(b*i+c*i*i),9)===0))matches.push([b,c]);ok(matches.length===1,"Clifford correction");corrections.push({m,globalPhaseExponent:d[0],Zpower:matches[0][0],Ppower:matches[0][1]})}
 // Gauge rotation T in Fourier basis along a divergence-free vector on the previous 8 logical qutrit ring.
 let ds=[];for(let j=0;j<4;j++){let d=Array(8).fill(0);d[j]=1;d[(j+1)%4]=2;d[4+j]=1;ds.push(d)}ds.push([0,0,0,0,1,1,1,1]);const G=d=>Array.from({length:4},(_,i)=>mod(d[4+i]-d[4+(i+3)%4]-d[i]));ok(ds.every(d=>G(d).every(x=>x===0)),"Gauss");
 const kernel=Array.from({length:3},(_,k)=>{let r=0,i=0;for(let j=0;j<3;j++){let p=2*Math.PI*(f[j]+3*j*k)/9;r+=Math.cos(p)/3;i+=Math.sin(p)/3}return [r,i]});
 let states=Array.from({length:81},(_,n)=>Array.from({length:4},(_,i)=>Math.floor(n/3**i)%3)),enc=v=>v.reduce((s,x,i)=>s+mod(x)*3**i,0),v=states.map((_,i)=>[+(i===0),0]),rows=[],normError=0;
 for(let t=1;t<=12;t++){for(let d of ds){let w=states.map(()=>[0,0]);for(let i=0;i<81;i++)for(let k=0;k<3;k++){let j=enc(states[i].map((x,l)=>x+k*d[4+l])),[a,b]=kernel[k],[r,s]=v[i];w[j][0]+=a*r-b*s;w[j][1]+=a*s+b*r}v=w}let p=v.map(([r,i])=>r*r+i*i);normError=Math.max(normError,Math.abs(p.reduce((s,x)=>s+x,0)-1));rows.push({t,returnProbability:p[0],electric:p.reduce((s,x,i)=>s+x*states[i].filter(Boolean).length,0)})}
 // Resource dephasing Z^z yields exactly Z^z on injected output up to scalar; shift X^a changes correction by Clifford.
 let noise=[];for(let a=0;a<3;a++)for(let z=0;z<3;z++)for(let m=0;m<3;m++){let d=Array.from({length:3},(_,x)=>mod(f[mod(x+m-a)]-f[mod(x+m)]+3*z*mod(x+m-a),9)),found=[];for(let b=0;b<3;b++)for(let c=0;c<3;c++)if(d.every((x,i)=>mod(x-d[0]-3*(b*i+c*i*i),9)===0))found.push([b,c]);ok(found.length===1,"resource error Clifford");noise.push({a,z,m,residualZ:found[0][0],residualP:found[0][1]})}
 return {corrections,resourceFaultCases:noise.length,noise,kernel,nonCliffordGaugeRows:rows,normError};
}
console.log(JSON.stringify(magic(),null,2));
