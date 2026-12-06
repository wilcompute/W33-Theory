function shortcut(){
 const ok=(x,s)=>{if(!x)throw Error(s)},canonical=x=>Math.min(x,x^15),n=16,phase=(a,b,t)=>[a*Math.cos(t)-b*Math.sin(t),a*Math.sin(t)+b*Math.cos(t)];
 function run(theta,init){let v=Array.from({length:n},(_,i)=>[+(i===init),0]),trace=[],record=(name)=>trace.push({name,leakage:1-v[0].reduce((s,x)=>s+x*x,0)-v[15].reduce((s,x)=>s+x*x,0),norm:v.reduce((s,[a,b])=>s+a*a+b*b,0)});
 function pulse(bit,syndrome,t,name){let w=v.map(a=>a.slice());for(let i=0;i<n;i++)if(canonical(i)===syndrome||canonical(i^bit)===syndrome){let [a,b]=v[i],[c,d]=v[i^bit];w[i]=[Math.cos(t)*a+Math.sin(t)*d,Math.cos(t)*b-Math.sin(t)*c]}v=w;record(name)}
 function diag(s,t,name){v=v.map(([a,b],i)=>canonical(i)===s?phase(a,b,t):[a,b]);record(name)}
 pulse(8,0,Math.PI/4,"split");diag(7,Math.PI/2,"phase");pulse(1,0,Math.PI/2,"route1");pulse(2,1,Math.PI/2,"route2");pulse(4,3,-theta,"rotate");pulse(2,1,-Math.PI/2,"unroute2");pulse(1,0,-Math.PI/2,"unroute1");diag(7,-Math.PI/2,"unphase");pulse(8,0,-Math.PI/4,"recombine");
 // direct result exp(-i theta L)
 let err=0;for(let i=0;i<n;i++){let [a,b]=v[i];err=Math.max(err,Math.abs(a-(i===init?Math.cos(theta):0)),Math.abs(b-(i===(init^15)?-Math.sin(theta):0)))}ok(err<1e-12,"gate");return {theta,init,error:err,trace,contactPulseArea:2*Math.PI+Math.PI/2+Math.abs(theta),phasePulseArea:Math.PI}}
 let runs=[.1,Math.PI/4,Math.PI/2].flatMap(t=>[0,15].map(i=>run(t,i)));
 return {syndromeVertices:8,physicalMasks:16,runs,remark:"All contact hops conditioned on specific pair of syndrome sectors; projectors commute with corresponding contact. Interaction-picture exact, assumes supplied selective controls and compensated stabilizer phases."}
}
console.log(JSON.stringify(shortcut(),null,2));
