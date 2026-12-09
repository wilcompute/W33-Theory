function selection(){
const R=n=>Array.from({length:n},(_,i)=>i),rows=[],T=4,energy=(a,b,c,d,phi)=>-Math.sqrt(T+2*Math.hypot(a*c-b*d*Math.cos(phi),b*d*Math.sin(phi))),err=[],opt=[];let equal=0,total=0,minGap=Infinity;
for(let a0 of R(6).map(x=>x+1))for(let b0 of R(6).map(x=>x+1))for(let c0 of R(6).map(x=>x+1))for(let d0 of R(6).map(x=>x+1)){let f=2/Math.hypot(a0,b0,c0,d0),[a,b,c,d]=[a0,b0,c0,d0].map(x=>x*f);for(let phi of [0,Math.PI/2,Math.PI,3*Math.PI/2]){let E=energy(a,b,c,d,phi),gap=E+Math.sqrt(2*T),eq=a0===c0&&b0===d0&&phi===Math.PI;total++;if(gap<-1e-12||eq&&Math.abs(gap)>1e-12||!eq&&gap<1e-12)throw Error("selection");if(eq){equal++;let v=a*b/(2*Math.hypot(a,b));opt.push({a,b,v})}else minGap=Math.min(minGap,gap)}}
for(let d of [.01,.05,.1,.2])rows.push({delta:d,gap:energy(1,1,1,1,Math.PI+d)+2*Math.SQRT2,pred:Math.SQRT2*d*d/16});
return {T,total,equal,minGap,vmin:Math.min(...opt.map(x=>x.v)),vmax:Math.max(...opt.map(x=>x.v)),rows,scope:"half-filled free-fermion square with annealed positive hopping magnitudes constrained by fixed sum of squares; exact energy selection of pi flux and opposite equality, speed ratio not fixed; no dynamical relaxation or W33 many-deficit realization"}
}
console.log(JSON.stringify(selection(),null,2));
