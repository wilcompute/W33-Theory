function floquetWall(){
 const ok=(x,s)=>{if(!x)throw Error(s)},theta=.025,c=Math.cos(theta/2),s=Math.sin(theta/2),rL=Math.tan(theta*.5/2)/Math.tan(theta/2),rR=Math.tan(theta*1.5/2)/Math.tan(theta/2);
 const zero=N=>[new Float64Array(4*N),new Float64Array(4*N)],inner=(a,b)=>{let x=0,y=0;for(let i=0;i<a[0].length;i++){x+=a[0][i]*b[0][i]+a[1][i]*b[1][i];y+=a[0][i]*b[1][i]-a[1][i]*b[0][i]}return [x,y]},norm=a=>Math.sqrt(inner(a,a)[0]),combine=(a,b,x,y)=>a.map((v,i)=>Float64Array.from(v,(z,j)=>x*z+y*b[i][j])),mulI=(a,k)=>[Float64Array.from(a[1],x=>-k*x),Float64Array.from(a[0],x=>k*x)];
 function beta(v){let w=zero(v[0].length/4);for(let i=0;i<v[0].length;i++){w[0][i]=v[0][i^2];w[1][i]=v[1][i^2]}return w}
 function alpha(v,j){let w=zero(v[0].length/4);for(let i=0;i<v[0].length;i++){let q=i&3,t=q>>1,b=q&1,z=t?-1:1;if(j===0){w[0][i^1]=z*v[0][i];w[1][i^1]=z*v[1][i]}else if(j===1){let k=z*(b?-1:1);w[0][i^1]=-k*v[1][i];w[1][i^1]=k*v[0][i]}else{let k=z*(b?-1:1);w[0][i]=k*v[0][i];w[1][i]=k*v[1][i]}}return w}
 function S4(v,dir){let N=v[0].length/4,w=zero(N);for(let i=0;i<4*N;i++){let q=i&3,z=i>>2,k=q>=2?4*((z+dir+N)%N)+q:i;w[0][k]=v[0][i];w[1][k]=v[1][i]}return w}
 function B(v,j,p){return j===3?S4(beta(S4(v,-1)),1):combine(beta(v),alpha(v,j),Math.cos(p),-Math.sin(p))}
 function R(v,sign){let N=v[0].length/4,w=zero(N),bv=beta(v);for(let i=0;i<4*N;i++){let mu=(i>>2)<N/2?3.5:4.5,k=sign*theta*mu/2;w[0][i]=Math.cos(k)*v[0][i]-Math.sin(k)*bv[1][i];w[1][i]=Math.cos(k)*v[1][i]+Math.sin(k)*bv[0][i]}return w}
 function U(v,p,sign=1){v=R(v,-sign);for(let j of [0,1,2,3,3,2,1,0])v=combine(v,mulI(B(v,j,p[j]||0),sign),c,s);return R(v,-sign)}
 let rows=[];for(let N of [24,40,64,96]){let basis=[0,1].map(q=>{let v=zero(N);for(let z=0;z<N;z++){let k=z<N/2?rL**(N/2-1-z):rR**(-(z-N/2+1)),mu=z<N/2?.5:1.5;v[0][4*z+q]=k/(2*Math.cos(theta*mu/2))}return combine(v,v,1/norm(v),0)}),res=Math.max(...basis.map(v=>norm(combine(U(v,[0,0,0]),v,1,-1)))),unit=Math.max(...basis.map(v=>norm(combine(U(U(v,[.001,.002,.003]),[.001,.002,.003],-1),v,1,-1)))),vel=[];
 for(let j=0;j<3;j++){let p=[0,0,0],eps=.00001;p[j]=eps;let P=basis.map(a=>basis.map(b=>{let K=mulI(combine(U(b,p,-1),U(b,p,1),1,-1),-1/(2*theta));return inner(a,K).map(x=>x/eps)}));vel.push(P)}
 ok(unit<1e-12,"unit");rows.push({N,zeroQuasiphaseResidual:res,unitaryInverseResidual:unit,projectedGenerators:vel})}
 let bound=[];for(let m of [-1,1]){let B=Math.abs(m+4)+4,err=theta*B*B*Math.exp(theta*B)/2;bound.push({m,B,generatorErrorBound:err,minimumBulkHGap:1,certifiedGap:1-err,piExcluded:theta*B<2})}
 // choose smaller theta for global m=1 gap certificate if .025 insufficient.
 let th=.01,cert=[-1,1].map(m=>{let B=Math.abs(m+4)+4;return {m,theta:th,error:th*B*B*Math.exp(th*B)/2,minH:1}})
 return {theta,rL,rR,rows,bulkBoundsAtTestTheta:bound,bulkCertificate:cert};
}
console.log(JSON.stringify(floquetWall(),null,2));
