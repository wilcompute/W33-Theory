
// Replay exact characteristic/FFT quadrature of diagonal Gaussian record replicas.
// Node, no dependencies.
const C = [[.5,-.5,-.5],[-.5,.5,-.5],[-.5,-.5,.5]];
const b=[.4,.4,1.6], mu=b.map(x=>-x/2), sig=b.map(x=>(1+x*x)/2), t=.8;
const mv=x=>C.map(row=>row.reduce((a,z,j)=>a+z*x[j],0));
const dot=(x,y)=>x.reduce((a,z,j)=>a+z*y[j],0);
const tr=C.reduce((a,row,i)=>a+row.reduce((v,z,j)=>v+sig[i]*sig[j]*z*z,0),0);
const lin=dot(mv(mu),mv(mu).map((v,i)=>v*sig[i]));
function fft(re,im,inverse){
 const N=re.length;
 for(let i=1,j=0;i<N;i++){let bit=N>>1;while(j&bit){j^=bit;bit>>=1}j^=bit;if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]]}}
 for(let len=2;len<=N;len*=2){
  const angle=(inverse?2:-2)*Math.PI/len;
  for(let i=0;i<N;i+=len)for(let j=0;j<len/2;j++){
   const a=i+j,c=a+len/2,co=Math.cos(angle*j),si=Math.sin(angle*j),r=co*re[c]-si*im[c],s=co*im[c]+si*re[c];
   re[c]=re[a]-r;im[c]=im[a]-s;re[a]+=r;im[a]+=s;
  }
 }
 if(inverse)for(let i=0;i<N;i++){re[i]/=N;im[i]/=N}
}
function prob(N,box,n,b,purity){
 const re=new Float64Array(N),im=new Float64Array(N),dx=2*box/N;
 for(let k=0;k<N;k++){
  const k0=k<=N/2?k:k-N, s=Math.PI*k0/box, v=s/Math.sqrt(n), c=Math.cosh(v), d=-b*Math.sinh(v);
  // chi(s)=E exp(-isD); centered characteristic with mean -b/2.
  const logr=-.5*Math.log(Math.hypot(c,d)), theta=-.5*Math.atan2(d,c);
  const r=Math.exp((purity?2:1)*n*logr), phase=purity?0:n*theta+s*Math.sqrt(n)*(-b/2);
  re[k]=r*Math.cos(phase);im[k]=r*Math.sin(phase);
 }
 fft(re,im,true);
 const x=[],p=[];let neg=0,raw=0,imag=0;
 for(let j=0;j<N;j++){
   const x0=(j<N/2?j:j-N)*dx, pj=re[j];
   raw+=pj;imag=Math.max(imag,Math.abs(im[j]));if(pj<0)neg-=pj;
   x.push(x0);p.push(Math.max(pj,0));
 }
 const norm=p.reduce((a,z)=>a+z,0);for(let i=0;i<N;i++)p[i]/=norm;
 return {x,p,neg,raw,imag,var:p.reduce((a,z,i)=>a+z*x[i]**2,0)};
}
function compute(M,N,box,purity){
 const n=M-1,P=b.map(z=>prob(N,box,n,z,purity)),a=t/(4*Math.sqrt(n));let out=0;
 const X=P[0],Y=P[1],Z=P[2],coor=v=>v;
 for(let i=0;i<N;i++)for(let j=0;j<N;j++)for(let k=0;k<N;k++){
   const mass=X.p[i]*Y.p[j]*Z.p[k];if(mass<1e-20)continue;
   const x=X.x[i],y=Y.x[j],z=Z.x[k];
   let f=1;for(let l=0;l<3;l++){
    const u=a*(l===0?x-y-z:l===1?y-x-z:z-x-y);
    f/=Math.sqrt(1+(1+b[l]**2)*Math.sinh(u)**2);
   }
   out+=mass*f;
 }
 return {value:out, maxNeg:Math.max(...P.map(z=>z.neg)),maxImag:Math.max(...P.map(z=>z.imag)), variances:P.map(z=>z.var)};
}
const rows=[];
for(const M of [8,16,32,64,128,256,512]){
 const F=compute(M,128,30,false),P=compute(M,128,30,true), n=M-1, bound=t*t*tr/(4*n);
 if(1-F.value>bound+1e-6)throw Error("fidelity bound");
 if(1-P.value>2*bound+1e-6)throw Error("purity bound");
 rows.push({M,F,P,scaledInfidelity:n*(1-F.value),scaledImpurity:n*(1-P.value),bound,energyDensityVariance:lin/(4*M)+tr/(8*M*n)});
}
const refinement=[...([16,512])].map(M=>({M,F:compute(M,256,40,false),P:compute(M,256,40,true)}));
const m=b.map(z=>z/4),q=mv(m),p=q.map(z=>z/q.reduce((a,v)=>a+v,0));
if(Math.abs(dot(m,mv(m)))>1e-12||Math.abs(dot(p,p)-1)>1e-12||Math.abs(p.reduce((a,z)=>a+z,0)-1)>1e-12)throw Error("Kasner");

const ruler=[];
for(const M of [2,4,8,16,32,64,128,512]){
 const n=M-1;for(const time of [.4,.8,1.0,1.1,1.12,2]){
   const entries=C.map((row,i)=>{
    const lambda=row.map(v=>time*v/n);
    if(lambda.some((v,j)=>v<=-Math.atan2(1,b[j])||v>=Math.PI-Math.atan2(1,b[j])))return {i,finite:false};
    const logRatio=-n/2*lambda.reduce((a,v,j)=>a+Math.log(Math.cos(v)+b[j]*Math.sin(v)),0)-time*dot(row,mu);
    if(logRatio < -1e-10)throw Error("Jensen");
    return {i,finite:true,ratio:Math.exp(logRatio)};
   });
   ruler.push({M,time,entries});
 }
}
console.log(JSON.stringify({b,mu,sig,t,tr,lin,limF:t*t*tr/4,limP:t*t*tr/2,rows,refinement,m,q,p,ruler},null,2));

