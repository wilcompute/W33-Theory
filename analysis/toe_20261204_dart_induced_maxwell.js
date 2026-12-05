// Node standalone
function run(){
 const R=n=>Array.from({length:n},(_,i)=>i),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),tr=A=>A[0].map((_,i)=>A.map(a=>a[i])),mm=(A,B)=>A.map(a=>tr(B).map(b=>dot(a,b))),S=[[4,2,2],[2,4,2],[2,2,4]],M=[[1.5,-.5,-.5],[-.5,1.5,-.5],[-.5,-.5,1.5]],Sinv=M.map(r=>r.map(x=>x/4)),Lambda=[[-2,-4,15],[1,0,0],[0,1,0]],Q=mm(mm(tr(Lambda),Sinv),Lambda);
 if(JSON.stringify(mm(S,M))!==JSON.stringify([[4,0,0],[0,4,0],[0,0,4]]))throw Error("metric");
 const U=1.3,Delta=1;
 function curv(h){
  let v=0;for(let k=0;k<3;k++){let t=2*Math.PI*k/3,a=Delta**2+2*h*h+2*h*h*Math.cos(t),ap=-2*h*h*Math.sin(t)/3,app=-2*h*h*Math.cos(t)/9;v+=ap*ap/(4*a**1.5)-app/(2*Math.sqrt(a))}return v
 }
 let rows=[];for(let h of [.05,.1,.2,.5,1,2,5]){let K=curv(h);if(K<=0)throw Error("stiffness");rows.push({h,K,weak_ratio:K/h**6,metric_speed:Math.sqrt(U*K/8),nominal_ratio_U_to_K:Math.sqrt(U/K),harmonic_electric_unit_w3_m1:U*Q[2][2]/30,harmonic_magnetic_unit_w3_m1:8*Math.PI**2*K*Q[2][2]/15})}
 let winding=[];for(let m of [1,2,4,8,16,32,64]){let h=.5,K=curv(h),best=Infinity,witness;
 for(let a=-12;a<=12;a++)for(let b=-12;b<=12;b++)for(let c=-12;c<=12;c++){if(!a&&!b&&!c)continue;let v=[a,b,c],q=dot(v,Q.map(x=>dot(x,v)));if(q<best){best=q;witness=v}}
 winding.push({m,witness,minimum_quadratic_norm:best,energy_electric:U*best/(30*m),energy_magnetic:8*Math.PI**2*K*best/(15*m),photon_frequency_asymptotic:Math.sqrt(U*K/8)*Math.sqrt(dot([1,2,4],S.map(a=>dot(a,[1,2,4]))))*2*Math.PI/(15*m)})
 }
 return {S,M,period_basis:Lambda,period_gram:Q,stiffness:rows,winding,scope:"Static triangle-dart mediator with separate supplied electric kinetic U. Quadratic weak-field Maxwell theory; winding costs from compact harmonic rotor and uniform background magnetic sector. No compact Coulomb-phase proof, finite-size min norm witness search not proof unless bounded analytically."}
}
console.log(JSON.stringify(run(),null,2));
