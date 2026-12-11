function orientationCP(){
const d=4,b=5/4,R=n=>Array.from({length:n},(_,i)=>i),N=d**3,idx=(a,l,r)=>(a*d+l)*d+r;
let P=R(N).map(i=>R(N).map(j=>{let a=Math.floor(i/16),l=Math.floor(i/4)%4,r=i%4,A=Math.floor(j/16),L=Math.floor(j/4)%4,q=j%4;return +(a===l&&A===L&&r===q)})),B=R(N).map(i=>R(N).map(j=>{let a=Math.floor(i/16),l=Math.floor(i/4)%4,r=i%4,A=Math.floor(j/16),L=Math.floor(j/4)%4,q=j%4;return +(i===j)-4*(a===q&&r===A&&l===L)}));
let mul=(a,b)=>a.map(r=>R(b[0].length).map(j=>r.reduce((s,x,k)=>s+x*b[k][j],0)));
if(!mul(mul(P,B),P).every(a=>a.every(x=>x===0)))throw Error("compression");if(!mul(P,P).every((a,i)=>a.every((x,j)=>x===4*P[i][j])))throw Error("projector");
let out=[1,.5,.25,.2,.1,.01,.001].map(p=>{let eps=p/10,delta=2*eps*eps*b*b,exp=delta-eps*p*(d-1/d);if(!(eps*b<=.5&&exp<0))throw Error("witness");return {p,epsilon:eps,delta,negativeExpectation:exp}});
return {d,ancillaDimension:d,witnessInputDimension:N,exactIntegerCompressionChecks:N*N,schurBound:"delta >= 2 epsilon^2 ||B||^2",out}
}
console.log(JSON.stringify(orientationCP(),null,2));
