function matter(){
const ck=(x,m)=>{if(!x)throw Error(m)},mod=(x,n)=>(x%n+n)%n,fields=[["Q",1,1,1,6],["u^c",-1,0,-4,3],["d^c",-1,0,2,3],["L",0,1,-3,2],["e^c",0,0,6,1],["nu^c",0,0,0,1],["H",0,1,3,2]];
let kernel=[];for(let a=0;a<3;a++)for(let b=0;b<2;b++)for(let c=0;c<6;c++)if(fields.every(([name,t,s,y])=>mod(2*a*t+3*b*s+c*y,6)===0))kernel.push([a,b,c]);ck(kernel.length===6,"kernel");
let quotient=[];for(let d of [1,2,3,6]){let reps=[];for(let t=0;t<3;t++)for(let s=0;s<2;s++)for(let y=0;y<6;y++)if(mod(2*t+3*s+y,d)===0)reps.push([t,s,y]);ck(reps.length===36/d,"count");quotient.push({quotient:d,allowedProbeResidues:reps.length,examples:reps.filter(([t,s,y])=>t===0&&s===0).map(r=>r[2]),minimalPureAbelianCharge:d});}
let W=[];for(let m=0;m<32;m++){let s=Array.from({length:5},(_,i)=>m>>i&1?1:-1);if(s.filter(x=>x===-1).length%2===0)W.push(s);}
let linear=Array.from({length:5},(_,i)=>W.reduce((s,w)=>s+w[i],0)),cubic=[];for(let i=0;i<5;i++)for(let j=i;j<5;j++)for(let k=j;k<5;k++)cubic.push(W.reduce((s,w)=>s+w[i]*w[j]*w[k],0));ck(linear.every(x=>!x)&&cubic.every(x=>!x),"spinor anomalies");
let reps={};for(let s of W){let k=s.filter(x=>x<0).length;reps[k]=(reps[k]||0)+1;}
let hyper=W.map(s=>-2*(s[0]+s[1]+s[2])+3*(s[3]+s[4])),h={};for(let y of hyper)h[y/2]=(h[y/2]||0)+1;
let sm={};for(let [name,t,s,y,n] of fields.slice(0,6))sm[y]=(sm[y]||0)+n;let conjugate=Object.keys(sm).every(y=>sm[y]===h[-Number(y)]);ck(conjugate||Object.keys(sm).every(y=>sm[y]===h[y]),"hyper");
return {fields,kernel,quotient,spinor:{weights:W,linear,cubic,occupancyMultiplicities:reps,hyperchargeHistogram:h,conjugateToConvention:conjugate},scope:"global group kernel on supplied SM matter, allowed Wilson representations differ; no inference of actual global gauge group or monopole dynamics. Spin10 spinor weight traces verify perturbative Cartan anomaly cancellation, not full cobordism or interacting mass generation."};
}
function volume(){
const ck=(x,m)=>{if(!x)throw Error(m)},rows=[];for(let gamma of [-2,-.5,0,.5,2])for(let k of [.25,1,3]){let den=k*k+gamma*gamma,r=[(k*k-gamma*gamma)/den,-2*k*gamma/den];let err=Math.hypot(-k*r[1]-gamma*(1+r[0]),k*(r[0]-1)-gamma*r[1]);ck(err<1e-12&&Math.abs(r[0]**2+r[1]**2-1)<1e-12,"Robin");rows.push({gamma,k,reflection:r,phase:Math.atan2(r[1],r[0]),boundaryResidual:err,boundStateLaplacian:gamma<0?-gamma*gamma:null});}
let frw=[];for(let lam of [0,.2,1])for(let x of [.1,1,10]){let rho=1/x,H=Math.sqrt(lam+rho),v=3*x*H,Tdot=x,dx_dT=v/Tdot;for(let C of [-5,0,5])ck(Math.abs((lam-C)+(rho+C)-(lam+rho))<1e-12,"shift");frw.push({lambda:lam,volume:x,cosmicH:H,volumeTimeDerivative:dx_dT});}
return {rows,frw,scope:"flat FLRW classical volume clock with unit comoving volume and 8piG/3=1. Gravitational minisuperspace kinetic term in four-volume lapse is negative free-particle, proportional to +d²/dx² on x>0. Robin family shown for positive Laplacian -d²/dx² (reverse sign for gravitational kinetic operator). Self-adjoint boundary conditions unitary but different reflection phases; no choice derived. Vacuum plus bare cosmological density shift leaves total exactly invariant, does not fix its value."};
}
console.log(JSON.stringify({matter:matter(),volume:volume()},null,2));
