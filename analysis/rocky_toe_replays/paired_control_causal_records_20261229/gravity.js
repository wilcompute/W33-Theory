// node replay.js. Modular lower certificate for rational Lie closure; smooth numerical continuum check.
const P=101,mod=x=>((x%P)+P)%P;
function inv(x){for(let a=1;a<P;a++)if(mod(a*x)===1)return a;throw Error("noninvertible")}
function closure(n){
 const g=[];
 for(let i=0;i<n;i++){
  let j=(i+1)%n,M=new Int32Array(n*n);
  for(let r of [i,j]){M[r*n+i]=P-1;M[r*n+j]=1}g.push(M)
 }
 function bracket(A,B){let C=new Int32Array(n*n);for(let i=0;i<n;i++)for(let j=0;j<n;j++)for(let k=0;k<n;k++)C[i*n+j]=mod(C[i*n+j]+A[i*n+k]*B[k*n+j]-B[i*n+k]*A[k*n+j]);return C}
 const bin=Array(n*n).fill(null),basis=[];
 function ins(M){const x=M.slice();for(let k=0;k<n*n;k++){if(!x[k])continue;if(bin[k]){let a=x[k];for(let j=k;j<n*n;j++)x[j]=mod(x[j]-a*bin[k][j]);continue}
  let a=inv(x[k]);for(let j=k;j<n*n;j++)x[j]=mod(a*x[j]);bin[k]=x;basis.push(x);return true}return false}
 for(let A of g)ins(A);
 for(let i=0;i<basis.length;i++)for(let A of g)ins(bracket(basis[i],A));
 let answer=n*(n+1)/2-1;if(basis.length!==answer)throw Error("closure");
 const witness=bracket(g[0],g[1])[2];if(witness!==1)throw Error('witness');
 return{n,edgeGenerators:n,LieRank:answer,nonlocal02Coefficient:witness}
}
const v=x=>Math.sin(x)+.3*Math.cos(2*x),w=x=>Math.cos(x)+.2*Math.sin(3*x),vp=x=>Math.cos(x)-.6*Math.sin(2*x),wp=x=>-Math.sin(x)+.6*Math.cos(3*x),q=x=>Math.sin(2*x)+.1*Math.cos(3*x),qp=x=>2*Math.cos(2*x)-.3*Math.sin(3*x);
function smooth(n){let a=2*Math.PI/n,ix=Array.from({length:n},(_,i)=>i),y=ix.map(i=>q(i*a));
 let A=(f,y)=>ix.map(i=>(f((i+.5)*a)*(y[(i+1)%n]-y[i])+f((i-.5)*a)*(y[i]-y[(i+n-1)%n]))/(2*a));
 let avw=A(v,A(w,y)),awv=A(w,A(v,y)),ref=ix.map(i=>(v(i*a)*wp(i*a)-w(i*a)*vp(i*a))*qp(i*a)),num=ref.reduce((s,x,i)=>s+(avw[i]-awv[i]-x)**2,0),den=ref.reduce((s,x)=>s+x*x,0);
 return{n,relativeError:Math.sqrt(num/den)}}
let out={exactOddRingClosure:[3,5,7,9,11].map(closure),smoothShiftBracket:[16,32,64,128,256].map(smooth)};
console.log(JSON.stringify(out,null,2));

