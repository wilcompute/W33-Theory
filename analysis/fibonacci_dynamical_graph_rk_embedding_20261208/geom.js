// node geom.js > geom_results.json
function geom(){
const R=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),assert=(x,m)=>{if(!x)throw Error(m||"assert")};
let rows=[];for(let n of [16,32,64,128,256]){let h=2*Math.PI/n,x=R(n).map(i=>i*h),f=x.map(x=>1+.2*Math.sin(x)),g=x.map(x=>.6+.3*Math.cos(2*x)),phi=x.map(x=>Math.cos(2*x)+.3*Math.sin(x)),pi=x.map(x=>h*(.4+Math.sin(x))),Xp=x.map(x=>.2*Math.sin(x)),Xm=x.map(x=>.15*Math.cos(2*x)),Pp=x.map(x=>h*(.7+.3*Math.sin(x))),Pm=x.map(x=>h*(.1+.4*Math.cos(x))),D=a=>a.map((v,i)=>(a[(i+1)%n]-a[(i+n-1)%n])/(2*h)),A=D(Xp).map(x=>1+x),B=D(Xm).map(x=>-1+x),q=A.map((a,i)=>-a*B[i]),j1=D(phi).map((a,i)=>pi[i]/h+a),j2=D(phi).map((a,i)=>pi[i]/h-a),cp=A.map((a,i)=>Pp[i]*a+h*j1[i]**2/4),cm=B.map((b,i)=>Pm[i]*b-h*j2[i]**2/4);
function grad(f,kind){let u=[],v=[],m=[],p=[],xx=[],yy=[];for(let i of R(n)){let c=kind==="H"?f[i]/Math.sqrt(q[i]):f[i],s=kind==="H"?-1:1,t=kind==="H"?(cp[i]-cm[i])/2:0;u.push(c*(Pp[i]-t/A[i]));v.push(c*(s*Pm[i]-t/B[i]));m.push(c*A[i]);p.push(c*s*B[i]);xx.push(c*h*(j1[i]+s*j2[i])/2);yy.push(c*(j1[i]-s*j2[i])/2)}return [D(u).map(x=>-x),m,D(v).map(x=>-x),p,D(xx).map(x=>-x),yy]}
function br(a,b){return sum([0,2,4].map(i=>dot(a[i],b[i+1])-dot(a[i+1],b[i])))}
let w=f.map((v,i)=>v*D(g)[i]-g[i]*D(f)[i]),target=dot(cp.map((v,i)=>v+cm[i]),w.map((v,i)=>v/q[i])),actual=br(grad(f,"H"),grad(g,"H")),targetD=dot(cp.map((v,i)=>v+cm[i]),w),actualD=br(grad(f,"D"),grad(g,"D")),dq=A.map((a,i)=>-D(f.map((v,k)=>v*A[k]))[i]*B[i]-a*D(f.map((v,k)=>v*B[k]))[i]),pred=q.map((v,i)=>f[i]*D(q)[i]+2*D(f)[i]*v),errQ=Math.max(...dq.map((v,i)=>Math.abs(v-pred[i])));rows.push({n,HH:actual,HHtarget:target,HHerror:Math.abs(actual-target),DD:actualD,DDtarget:targetD,DDerror:Math.abs(actualD-targetD),metricCovarianceError:errQ,metricMotionMax:Math.max(...dq.map(Math.abs))})}
assert(rows.at(-1).HHerror<rows[0].HHerror/100&&rows.at(-1).metricCovarianceError<rows[0].metricCovarianceError/100);
return rows
}
console.log(JSON.stringify(geom(),null,2));
