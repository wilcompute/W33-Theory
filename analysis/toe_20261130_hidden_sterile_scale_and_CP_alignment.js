"use strict";
function run(data){
const A=(x,s)=>{if(!x)throw Error(s)},f=1e16,M=data.sterile.M,y=data.sterile.y,vev=174,aa=y*2/Math.sqrt(10),bb=y/Math.sqrt(10),log=Math.log(f/M),a2=aa*aa,b2=bb*bb,scale=(b,L)=>Math.sqrt(8*Math.PI**2/(b*Math.log(f/L))),rows=[];
for(let Nc of [2,3,4])for(let Nf of [1,2,3]){let b=(11*Nc-2*Nf)/3,L=Math.cbrt(M*f*f),g=scale(b,L),gPeV=scale(b,M);rows.push({Nc,Nf,b,condensateScale:L,UVcoupling:g,UVcoupling_if_direct_PeV:gPeV,PeV_condensate_GUT_suppressed_mass:M**3/f**2,mediator_over_Lambda_for_PeV_condensate:Math.sqrt(M**3/M)/M})}
let phases=[];
for(let phi of [0,Math.PI/6,Math.PI/4,Math.PI/3,Math.PI/2]){let h=aa*bb*Math.cos(phi),k=aa*bb*Math.sin(phi),split=Math.hypot(a2-b2,2*h)*log/(8*Math.PI**2),bareCP=2*h*k/(a2*b2),angle=.5*Math.atan2(2*h,a2-b2),c=Math.cos(angle),s=Math.sin(angle),off=(b2-a2)*s*c+h*(c*c-s*s),diag1=a2*c*c+b2*s*s+2*h*c*s,diag2=a2*s*s+b2*c*c-2*h*c*s,aligned=2*off*k/(diag1*diag2);
A(Math.abs(aligned)<1e-13,"aligned CP");let width=M*Math.max(diag1,diag2)/(8*Math.PI),mnu=M?vev**2/M*Math.hypot(a2+b2*Math.cos(2*phi),b2*Math.sin(2*phi)):0;
let extra=[];for(let d of [0,.1,1,10]){let delta=d*width/M,theta=.5*Math.atan2(-2*h*log/(8*Math.PI**2),-(a2-b2)*log/(8*Math.PI**2)+delta),cc=Math.cos(theta),ss=Math.sin(theta),off=(b2-a2)*ss*cc+h*(cc*cc-ss*ss),h11=a2*cc*cc+b2*ss*ss+2*h*cc*ss,h22=a2*ss*ss+b2*cc*cc-2*h*cc*ss;extra.push({independentSplittingInWidths:d,normalizedCP:2*off*k/(h11*h22),fractionalMassSplit:Math.hypot(-(a2-b2)*log/(8*Math.PI**2)+delta,2*h*log/(8*Math.PI**2))})}
phases.push({phi,bareCP,alignedCP:aligned,fractionalRGSplitting:split,widthOverM:width/M,splitToWidth:M*split/width,mnu_eV:mnu*1e9,extra})}
return {status:"PASS",hidden:rows,sterile:{M,y,log,phases},scope:"one-loop running leading log, illustrative condensate NDA coefficient1; no physical resonance transport or density-matrix calculation"}
}
console.log(JSON.stringify(run(require("../data/toe_20261130_rank10_two_scale_sterile.json")),null,2));
