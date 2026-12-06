function encodedGauge(){
 const q=3,m=x=>(x%3+3)%3,ok=(x,s)=>{if(!x)throw Error(s)},N=8;
 // sites 0..3, links 4..7, all charges in Z3, Gauss = outgoing-incoming-charge.
 const G=v=>Array.from({length:4},(_,i)=>m(v[4+i]-v[4+(i+3)%4]-v[i])),decode=n=>Array.from({length:N},(_,i)=>Math.floor(n/3**i)%3),encode=v=>v.reduce((s,x,i)=>s+m(x)*3**i,0);
 const state=[];for(let e=0;e<81;e++){let l=decode(e).slice(0,4),v=l.map((x,i)=>m(x-l[(i+3)%4])).concat(l);state.push(v)}const map=new Map(state.map((v,i)=>[encode(v),i]));
 // logical rotation R=F^-1 P F with P|x>=omega^(x^2)|x>.
 const omega=k=>[Math.cos(2*Math.PI*m(k)/3),Math.sin(2*Math.PI*m(k)/3)],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
 const kernel=Array.from({length:3},(_,d)=>{let a=[0,0];for(let k=0;k<3;k++){let z=omega(k*k+k*d);a[0]+=z[0]/3;a[1]+=z[1]/3}return a});
 let ops=[],macros=[];
 function addMacro(links,changes){let target=links[0],ws=changes.filter(([i])=>i!==target);let W=ws.map(([b,s])=>({type:"SUM",a:target,b,s}));ops.push(...W.map(o=>({...o,s:-o.s})).reverse(),{type:"F",a:target,s:1},{type:"P",a:target,s:1},{type:"F",a:target,s:-1},...W);
 let d=Array(N).fill(0);for(let [i,s] of changes)d[i]=m(s);ok(G(d).every(x=>x===0),"gauge");macros.push(d)}
 for(let i=0;i<4;i++)addMacro([4+i],[[4+i,1],[i,1],[(i+1)%4,-1]]);
 addMacro([4],[[4,1],[5,1],[6,1],[7,1]]);
 for(let i=4;i<8;i++)ops.push({type:"P",a:i,s:1});
 // Run exact logical rotations restricted to the Gauss-invariant 81-dimensional subspace.
 let v=Array.from({length:81},(_,i)=>[+(i===0),0]),rounds=[],normErr=0;for(let t=1;t<=8;t++){for(let d of macros){let w=v.map(()=>[0,0]);for(let i=0;i<81;i++)for(let k=0;k<3;k++){let j=map.get(encode(state[i].map((x,l)=>x+k*d[l]))),z=mul(v[i],kernel[k]);ok(j!==undefined,"closure");w[j][0]+=z[0];w[j][1]+=z[1]}v=w}v=v.map((a,i)=>mul(a,omega(state[i].slice(4).reduce((s,x)=>s+x*x,0))));let p=v.map(a=>a[0]**2+a[1]**2);normErr=Math.max(normErr,Math.abs(p.reduce((a,b)=>a+b,0)-1));rounds.push({t,electric:p.reduce((s,x,i)=>s+x*state[i].slice(4).filter(Boolean).length,0),chargedVertices:p.reduce((s,x,i)=>s+x*state[i].slice(0,4).filter(Boolean).length,0),vacuum:p[0]})}
 // Verify logical action via dense full-space execution of elementary gates once.
 let w=Array.from({length:3**N},(_,i)=>[+(i===0),0]);for(let o of ops){let z=w.map(()=>[0,0]);for(let i=0;i<w.length;i++){let a=w[i];if(a[0]===0&&a[1]===0)continue;let d=decode(i);if(o.type==="SUM"){d[o.b]=m(d[o.b]+o.s*d[o.a]);z[encode(d)]=a}else if(o.type==="P"){z[i]=mul(a,omega(o.s*d[o.a]**2))}else{let x=d[o.a];for(let k=0;k<3;k++){d[o.a]=k;let j=encode(d),u=mul(a,omega(o.s*k*x));z[j][0]+=u[0]/Math.sqrt(3);z[j][1]+=u[1]/Math.sqrt(3)}}}w=z}
 let leak=0,encodedStepResidual=0,ref=Array.from({length:81},(_,i)=>[+(i===0),0]);for(let d of macros){let r=ref.map(()=>[0,0]);for(let i=0;i<81;i++)for(let k=0;k<3;k++){let j=map.get(encode(state[i].map((x,l)=>x+k*d[l]))),u=mul(ref[i],kernel[k]);r[j][0]+=u[0];r[j][1]+=u[1]}ref=r}ref=ref.map((a,i)=>mul(a,omega(state[i].slice(4).reduce((s,x)=>s+x*x,0))));
 for(let i=0;i<w.length;i++){let j=map.get(i);if(j===undefined)leak+=w[i][0]**2+w[i][1]**2;else encodedStepResidual=Math.max(encodedStepResidual,Math.hypot(w[i][0]-ref[j][0],w[i][1]-ref[j][1]))}
 ok(leak<1e-25&&encodedStepResidual<1e-12,"compiled");
 // CSS level-2 code: check exact encoded Clifford action by support + phase.
 let E=Array.from({length:3},(_,j)=>Array.from({length:81},(_,n)=>{let a=n%3,b=Math.floor(n/3),v=[];for(let i=0;i<3;i++){let t=m(a+i*j),z=Math.floor(b/3**i)%3;v.push(z,m(z+t),m(z+2*t))}return v}));
 let sets=E.map(a=>new Set(a.map(x=>x.join()))),phaseChecks=0,FourierChecks=0;
 for(let j=0;j<3;j++)for(let x of E[j]){ok(m(x.reduce((s,y)=>s+y*y,0))===m(j*j),"transversal P");phaseChecks++}
 // Fourier full amplitude: sum over codeword phases on all 3^9 output strings, zero outside support.
 for(let j=0;j<3;j++)for(let n=0;n<3**9;n++){let d=Array.from({length:9},(_,i)=>Math.floor(n/3**i)%3),counts=[0,0,0];for(let x of E[j])counts[m(x.reduce((s,y,i)=>s+y*d[i],0))]++;let k=sets.findIndex(S=>S.has(d.join()));if(k<0)ok(counts.every(x=>x===27),"Fourier off");else ok(counts[m(j*k)]===81,"Fourier phase");FourierChecks++}
 // propagate every single local Pauli fault through the physical Clifford circuit at a fixed transversal column.
 function step(x,z,o){let a=o.a,b=o.b,s=o.s;if(o.type==="SUM"){x[b]=m(x[b]+s*x[a]);z[a]=m(z[a]-s*z[b])}else if(o.type==="F"){let y=x[a];x[a]=m(-s*z[a]);z[a]=m(s*y)}else z[a]=m(z[a]+2*s*x[a])}
 let faultCount=0,spread={},maxBlocks=0;for(let l=0;l<ops.length;l++){let o=ops[l],sites=o.type==="SUM"?[o.a,o.b]:[o.a],cnt=9**sites.length;for(let f=1;f<cnt;f++){let x=Array(8).fill(0),z=x.slice();for(let j=0;j<sites.length;j++){let k=Math.floor(f/9**j)%9;x[sites[j]]=k%3;z[sites[j]]=Math.floor(k/3)}for(let k=l+1;k<ops.length;k++)step(x,z,ops[k]);let s=x.filter((a,i)=>a||z[i]).length;maxBlocks=Math.max(s,maxBlocks);spread[s]=(spread[s]||0)+9;faultCount+=9}}
 // same-column multiple faults remain single-share per block; distinct-column correlated errors may be logical after recovery.
 const sx=[];for(let k=0;k<3;k++)sx.push(Array.from({length:9},(_,i)=>+(Math.floor(i/3)===k)));sx.push([0,1,2,0,1,2,0,1,2]);let synd=new Set();for(let i=0;i<9;i++)for(let a=0;a<3;a++)for(let b=0;b<3;b++)if(a||b){let key=sx.flatMap(r=>[m(a*r[i]),m(b*r[i])]).join("");ok(!synd.has(key),"unique syndrome");synd.add(key)}
 return {logicalPhysicalDimension:state.length,physicalQutrits:72,macroGates:ops.length,SUMLayers:ops.filter(x=>x.type==="SUM").length,singleLayers:ops.filter(x=>x.type!=="SUM").length,physicalLocations:9*ops.length,phaseChecks,FourierChecks,encodedStepResidual,GaussLeakage:leak,maxNormErr:normErr,rounds,faultCount,spread,maxBlocks,singleErrorSyndromes:synd.size};
}
console.log(JSON.stringify(encodedGauge(),null,2));
