// node fcc_recoil_tidal_pole.js
const c2=.64, kg=1, eta=[-1,1,1,1];
const M=f=>eta.map((v,i)=>eta.map((w,j)=>f(i,j)));
const mt=(i,j)=>i===j?eta[i]:0;
const om=x=>Math.sqrt(c2)*x;
function curv(h,q){
 const dd=(a,b,i,j)=>-q[i]*q[j]*h[a][b];
 const R=(a,b,c,d)=>(dd(a,d,b,c)+dd(b,c,a,d)-dd(a,c,b,d)-dd(b,d,a,c))/2;
 const Ric=M((b,d)=>eta.reduce((s,e,a)=>s+e*R(a,b,a,d),0));
 const scalar=eta.reduce((s,e,i)=>s+e*Ric[i][i],0);
 const C=(a,b,c,d)=>R(a,b,c,d)-(mt(a,c)*Ric[b][d]-mt(a,d)*Ric[b][c]-mt(b,c)*Ric[a][d]+mt(b,d)*Ric[a][c])/2+scalar*(mt(a,c)*mt(b,d)-mt(a,d)*mt(b,c))/6;
 return {R:R(0,1,0,3),W:C(0,1,0,3),RicXZ:Ric[1][3]};
}
function caseAt(k,w,dx=0){
 const s=2*Math.sin(k/2), q=[-w,0,0,s], w2=w*w, elasticDen=w2-c2*s*s, metricDen=s*s-w2;
 const P=-c2*s*s/elasticDen;
 const src=M((i,j)=>0);src[0][1]=src[1][0]=-P;src[3][1]=src[1][3]=w/s*P;
 const h=src.map(row=>row.map(x=>kg*x/metricDen)), g=curv(h,q);
 const xi=[.41,-.7,.25,.9], hp=M((i,j)=>h[i][j]+q[i]*xi[j]+q[j]*xi[i]), gp=curv(hp,q);
 const analytic=kg*w*c2*s/(2*elasticDen), Rnorm=Math.max(1,Math.abs(analytic));
 const stressWard=Math.max(...eta.map((_,j)=>Math.abs(eta.reduce((t,e,i)=>t+e*q[i]*src[i][j],0))));
 const metricWard=Math.max(...eta.map((_,j)=>Math.abs(eta.reduce((t,e,i)=>t+e*q[i]*h[i][j],0))));
 const TT=Math.hypot((src[1][1]-src[2][2])/2,src[1][2]);
 return {k,w,s,stressWard,metricWard,TT,...g,analytic,
  formulaError:Math.abs(g.R-analytic)/Rnorm,weylError:Math.abs(g.W-analytic/2)/Rnorm,
  gaugeError:Math.max(Math.abs(g.R-gp.R),Math.abs(g.W-gp.W))/Rnorm,
  estimateR:dx*g.R,estimateW:dx*g.W,exactR:kg*c2*s/4,exactW:kg*c2*s/8};
}
const out=[];
for(const k of [.003,.03,.2,.6,1.3]){
 const s=2*Math.sin(k/2), a=om(s);
 for(const f of [.31,.53,1.07,1.2,1.7])out.push(caseAt(k,f*a));
}
const res=[.003,.03,.2,.6,1.3].map(k=>{const a=om(2*Math.sin(k/2));return caseAt(k,a*(1+1e-7),a*1e-7);});
const max=(arr,key)=>Math.max(...arr.map(x=>x[key]));
console.log(JSON.stringify({offPoleCases:out.length,
 directVsAnalytic:max(out,"formulaError"), WeylHalfResidual:max(out,"weylError"),
 gaugeChange:max(out,"gaugeError"), TT:max(out,"TT"), stressWard:max(out,"stressWard"),
 residue:res.map(r=>[r.k,r.exactR,r.estimateR,r.exactW,r.estimateW])
},null,2));
const diff=[.005,.02,.1].map(k=>{
 const nu=.2,tau=.5;
 const y=(1-Math.sqrt(1-4*tau*nu*k*k))/(2*tau); // w_soft=-iy
 const residueW=-kg*nu*k*y/(4*(1-2*tau*y));
 return {k,poleMinusIm:y,residueW,ratioToHydro:residueW/(-kg*nu*nu*k*k*k/4)};
});
console.log(JSON.stringify({diffusive:diff},null,2));


