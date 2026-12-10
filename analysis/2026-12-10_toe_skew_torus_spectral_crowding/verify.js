"use strict";
function verify(){
const ck=(x,m)=>{if(!x)throw Error(m)},sum=a=>a.reduce((s,x)=>s+x,0);
function theta(t,s=0){let z=0;for(let i=-12;i<=12;i++)z+=Math.exp(-Math.PI*t*(i+s)**2);return z}
function th(kind,t){if(kind==="SC")return theta(t)**3;if(kind==="FCC"){let a=t*2**(-2/3),x=theta(a),y=0;for(let i=-12;i<=12;i++)y+=(-1)**i*Math.exp(-Math.PI*a*i*i);return (x**3+y**3)/2}if(kind==="BCC"){let a=t*2**(2/3);return theta(a)**3+theta(a,.5)**3}if(kind==="shear"||kind==="dualShear"){let v=0;for(let j=-9;j<=9;j++)v+=Math.exp(-Math.PI*t*j*j)*theta(t,j/2);return v*theta(t)}throw Error(kind)}
function epstein(kind,dt=.002){let dual=kind==="FCC"?"BCC":kind==="BCC"?"FCC":kind==="shear"?"dualShear":kind==="dualShear"?"shear":kind;
let lo=0,hi=0,steps=Math.round(11/dt);function f(t){return t*(th(kind,t)-1)+t**(-1.5)*(th(dual,t)-1)}let prev=f(1);for(let i=1;i<=steps;i++){let t=1+i*dt,v=f(t);ck(v<=prev+1e-12,"monotonic");hi+=prev*dt;lo+=v*dt;prev=v}
let tail=2*Math.exp(-Math.PI*11)*(12/Math.PI+1/Math.PI**2)+2*Math.exp(-Math.PI*11)/Math.PI; // theta(1)-1 <2, shortest squared >=1
return {kind,estimate:Math.PI**2*(1.5+(lo+hi)/2),lower:Math.PI**2*(1.5+lo),upper:Math.PI**2*(1.5+hi+tail)}
}
let shapes=["SC","shear","FCC","BCC"].map(x=>epstein(x));ck(shapes[1].upper<shapes[0].lower&&shapes[2].upper<shapes[0].lower&&shapes[3].upper<shapes[0].lower,"nonrectangular improvement");
let lattice=[];for(let L of [8,12,16,24,32,48,64]){let cos=Array.from({length:L},(_,i)=>2*Math.cos(2*Math.PI*i/L)),d=0,cu=0;for(let i=0;i<L;i++)for(let j=0;j<L;j++){let b=2*Math.cos(2*Math.PI*(j-i/2)/L);for(let k=0;k<L;k++){let x=Math.sqrt(Math.max(0,6-cos[i]-cos[j]-cos[k])),y=Math.sqrt(Math.max(0,6-cos[i]-b-cos[k]));d+=y-x;cu+=x}}let density=-34*d/L**3;ck(density<0,"shear wins");lattice.push({L,energyDensityDifference:density,scaled:L**4*density})}
let continuumScaled=34/Math.PI**2*(shapes[1].estimate-shapes[0].estimate);
const T=4096,crowd=[];for(let e of [1e-2,1e-3,1e-4,1e-6])crowd.push({infidelity:e,upperGapOverWidth:T*e/(T-1),upper2048thEnergyOverWidth:T*e/(T-2048+1)});
return {shapes,lattice,continuumScaled,crowd};
}
console.log(JSON.stringify(verify(),null,2));
