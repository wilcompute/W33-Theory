function entropy(){
 const ok=(x,s)=>{if(!x)throw Error(s)},S=r=>r===1?0:-((1+r)/2)*Math.log((1+r)/2)-((1-r)/2)*Math.log((1-r)/2);
 let rows=[];for(let z of [0,.3,.7])for(let t of [.1,.05,.025,.0125])for(let dir of ["parallel","transverse"]){let zz=z+(dir==="parallel"?t:0),xx=dir==="transverse"?t:0,r=Math.hypot(zz,xx),ds=S(r)-S(z),dk=-Math.atanh(z)*(zz-z),D=dk-ds,limit=dir==="parallel"?1/(2*(1-z*z)):z?Math.atanh(z)/(2*z):.5;ok(D>=-1e-14,"relative entropy");rows.push({z,t,dir,deltaS:ds,deltaK:dk,D,scaled:D/t**2,hessianHalf:limit})}
 // Constant curvature optical bundle: radius cos(sqrt(Rkk/2)*lambda), area ratio cos^2.
 let focusing=[];for(let x of [.4,.2,.1,.05,.025]){let loss=Math.sin(Math.sqrt(x/2))**2,lin=x/2;focusing.push({RkkTimesL2:x,areaLoss:loss,linear:lin,residualOverX2:(loss-lin)/x**2})}
 // Fixed-volume round 3-sphere/hyperbolic ball, sectional curvature K, scalar R=6K.
 const target=4*Math.PI/3;let balls=[];for(let K of [-.1,-.05,-.025,-.0125,.0125,.025,.05,.1]){const rfun=r=>K>0?Math.sin(Math.sqrt(K)*r)/Math.sqrt(K):Math.sinh(Math.sqrt(-K)*r)/Math.sqrt(-K),vol=r=>K>0?2*Math.PI/K*(r-Math.sin(2*Math.sqrt(K)*r)/(2*Math.sqrt(K))):2*Math.PI/(-K)*(Math.sinh(2*Math.sqrt(-K)*r)/(2*Math.sqrt(-K))-r);
 let l=.5,h=1.5;for(let i=0;i<65;i++){let m=(l+h)/2;if(vol(m)<target)l=m;else h=m}let r=(l+h)/2,A=4*Math.PI*rfun(r)**2,delta=A-4*Math.PI,leading=-4*Math.PI*6*K/30;balls.push({K,r,volumeResidual:vol(r)-target,deltaArea:delta,leading,ratio:delta/leading})}
 return {relativeEntropy:rows,constantNullFocusing:focusing,fixedVolumeBalls:balls};
}
console.log(JSON.stringify(entropy(),null,2));
