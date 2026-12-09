function exactGadgets(){
const assert=(x,m)=>{if(!x)throw Error(m||"assert")},J=Math.sqrt(455)/24,D=10/3,g=1.5,T=Math.PI,rows=[];
let thetaMinus=-11*Math.PI/12,thetaPlus=Math.PI-29*Math.PI/12,theta0=(thetaPlus+thetaMinus)/2,theta1=(thetaPlus-thetaMinus)/2,chi=theta1/2;
for(let a of [-1,1])for(let b of [-1,1])for(let c of [-1,1]){let d=D+g*c,j=J*(a+b),w=Math.hypot(j,d/2),leak=(j/w*Math.sin(w*T))**2,re=Math.cos(w*T),im=d/(2*w)*Math.sin(w*T),ang=-d*T/2-(theta0*a*b+theta1*c)/2-theta0/2,rr=re*Math.cos(ang)-im*Math.sin(ang),ii=re*Math.sin(ang)+im*Math.cos(ang),target=chi*a*b*c,err=Math.hypot(rr-Math.cos(target),ii-Math.sin(target));assert(err<1e-12&&leak<1e-25,"triple");rows.push({a,b,c,w,leak,err})}
let chir=[];for(let s of [-1,1])for(let t of [.1,Math.PI/8,Math.PI/4]){
let U=[[Math.cos(t),-s*Math.sin(t)],[s*Math.sin(t),Math.cos(t)]],err=0;
for(let d of [0,1]){let psi=[[+(d===0)/Math.sqrt(2),0],[+(d===1)/Math.sqrt(2),0],[0,s*+(d===0)/Math.sqrt(2)],[0,s*+(d===1)/Math.sqrt(2)]],hp=[psi[3].map(x=>-x),psi[2],psi[1],psi[0].map(x=>-x)],v=psi.map(([a,b],i)=>[Math.cos(t)*a+Math.sin(t)*hp[i][1],Math.cos(t)*b-Math.sin(t)*hp[i][0]]);for(let i=0;i<4;i++){let x=U[i%2][d]/Math.sqrt(2),q=i<2?[x,0]:[0,s*x];err=Math.max(err,Math.hypot(v[i][0]-q[0],v[i][1]-q[1]))}}assert(err<1e-12,"chir");chir.push({s,t,U,err})}
return {J,D,g,T,theta0,theta1,chi,rows,chir,scope:"exact calibrated two-local Pauli phase gadget for one commuting triple; orientation ancilla complex eigenstate supplied; no full static universal program or native exchange-only implementation"}
}
console.log(JSON.stringify(exactGadgets(),null,2));
