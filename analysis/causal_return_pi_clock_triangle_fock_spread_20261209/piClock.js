function piClock(){
const R=n=>Array.from({length:n},(_,i)=>i),cs=(x,y)=>[x,y],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],sc=(a,s)=>a.map(x=>x*s),conj=a=>[a[0],-a[1]],exp=x=>[Math.cos(x),Math.sin(x)],dot=(a,b)=>a.reduce((z,x,i)=>add(z,mul(conj(x),b[i])),[0,0]);
let rows=[];for(let theta of [0,.01,.1,.5,1.2])for(let sign of [-1,1]){let phase=Math.PI+sign*theta,vals=[],res=0;for(let j of R(4)){let k=(phase+2*Math.PI*j)/4,E=2*Math.cos(k),v=R(4).map(l=>sc(exp(k*l),.5)),hv=v.map((x,l)=>add(mul(l===3?exp(phase):[1,0],v[(l+1)%4]),mul(l===0?exp(-phase):[1,0],v[(l+3)%4]))); // gauge convention: plane wave boundary needs opposite phases
hv=v.map((x,l)=>add(mul(l===3?exp(-phase):[1,0],v[(l+1)%4]),mul(l===0?exp(phase):[1,0],v[(l+3)%4])));
// v_l=e^{ikl}, boundary at l=3 requires exp(+iphase)*v0, at l=0 exp(-iphase)*v3
hv=v.map((x,l)=>add(mul(l===3?exp(phase):[1,0],v[(l+1)%4]),mul(l===0?exp(-phase):[1,0],v[(l+3)%4])));
res=Math.max(res,...hv.map((x,l)=>Math.hypot(...add(x,sc(v[l],-E)))));vals.push(E)}if(res>1e-12)throw Error("eigenvector");rows.push({theta,sign,vals,res})}
let lengths=R(11).slice(3).map(L=>{let best={spread:Infinity};for(let i of R(1441)){let phi=Math.PI*i/720,slopes=R(L).map(j=>2*Math.abs(Math.sin((phi+2*Math.PI*j)/L))/L),spread=Math.max(...slopes)-Math.min(...slopes);if(spread<best.spread)best={phi,spread,slopes}}return {L,...best}});
let fluxPerturb=[0,.01,.1,.4].map(d=>({delta:d,slopes:R(4).map(j=>.5*Math.abs(Math.sin((Math.PI+d+2*Math.PI*j)/4)))}));
return {rows,lengths,fluxPerturb,slope:Math.SQRT2/4,scope:"static four-step ring with equal edge hopping and pi holonomy; distinct clock band centers, common absolute slopes near identity data holonomy. No physical spacetime or generic velocity RG claim."}}
console.log(JSON.stringify(piClock(),null,2));
