function ward(){
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),norm=a=>Math.sqrt(dot(a,a)),unit=a=>a.map(x=>x/norm(a)),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],wrap=x=>Math.atan2(Math.sin(x),Math.cos(x)),rows=[];
 for(let [N,axes] of [[40,[1,4,13]],[364,[1,6,237]],[3280,[1,1096,2647]]]){
 const p=Array.from({length:N},(_,k)=>axes.map(a=>wrap(2*Math.PI*k*a/N))),h=p.map(a=>[...a.map(Math.sin),1+a.reduce((s,x)=>s+1-Math.cos(x),0)]),E=h.map(norm),u=h.map(unit);
 let modes=p.map((a,k)=>({k,lambda:a.reduce((s,x)=>s+4*Math.sin(x/2)**2,0)})).slice(1).filter(x=>2*x.k!==N).sort((a,b)=>a.lambda-b.lambda);
 let {k,lambda}=modes[0],q=p[k],d=q.map(x=>2*Math.sin(x/2)),n=unit(d),t=unit(cross(n,Math.abs(n[0])<.8?[1,0,0]:[0,1,0])),s=cross(n,t);
 let dia=[0,0,0];for(let i=0;i<N;i++)for(let j=0;j<3;j++)dia[j]+=u[i][j]*Math.sin(p[i][j])-u[i][3]*Math.cos(p[i][j]);
 let terms=[];for(let i=0;i<N;i++){let j=(i+k)%N,D=E[i]+E[j],v=Array.from({length:3},(_,r)=>Array.from({length:4},(_,l)=>l===r?Math.cos(p[i][r]+q[r]/2):l===3?Math.sin(p[i][r]+q[r]/2):0)),a=u[i],b=u[j],M=v.map(x=>v.map(y=>dot(x,y)*(1+dot(a,b))-dot(a,x)*dot(b,y)-dot(b,x)*dot(a,y)));terms.push({D,M})}
 function matrix(w){let A=dia.map((x,i)=>dia.map((_,j)=>i===j?x/N:0));for(let {D,M} of terms)for(let i=0;i<3;i++)for(let j=0;j<3;j++)A[i][j]-=M[i][j]*D/(D*D-w*w)/N;return A}
 let A=matrix(0),mv=(A,v)=>A.map(x=>dot(x,v)),wardResidual=norm(mv(A,n)),wardRelative=wardResidual/Math.max(...A.flat().map(Math.abs)),trans=w=>{let B=matrix(w),a=dot(t,mv(B,t)),b=dot(t,mv(B,s)),c=dot(s,mv(B,s)),r=Math.hypot((a-c)/2,b);return [(a+c)/2-r,(a+c)/2+r]},pol=trans(0),g=.3,threshold=Math.min(...terms.map(x=>x.D)),poles=[];
 for(let i=0;i<2;i++){let f=w=>w*w-lambda-2*g*g*trans(w)[i],lo=0,hi=Math.min(threshold*.999,Math.sqrt(lambda)*1.5);if(f(lo)*f(hi)>0){poles.push(null);continue}for(let j=0;j<60;j++){let m=(lo+hi)/2;if(f(m)>0)hi=m;else lo=m}poles.push((hi+lo)/2)}
 let uniform=[0,0,0];for(let i=0;i<N;i++)for(let j=0;j<3;j++){let v=Array.from({length:4},(_,l)=>l===j?Math.cos(p[i][j]):l===3?Math.sin(p[i][j]):0);uniform[j]+=2*(u[i][j]*Math.sin(p[i][j])-u[i][3]*Math.cos(p[i][j]))-2*(dot(v,v)-dot(u[i],v)**2)/E[i]}
 rows.push({N,k,q,lambda,freeFrequency:Math.sqrt(lambda),wardResidual,wardRelative,staticMatrix:A,transverseStatic:pol,staticOverLambda:pol.map(x=>x/lambda),threshold,poles,uniformTwistHessian:uniform.map(x=>x/N),coupling:g});
 if(wardResidual>1e-10)throw Error("Ward");
 }
 return {mass:1,WilsonR:1,rows,note:"Filled negative-energy 4-component Wilson Dirac band, static gauge Hessian and free-fermion frequency-dependent bubble, transverse one-loop poles, not interacting many-body exact spectrum."};
}
console.log(JSON.stringify(ward(),null,2));
