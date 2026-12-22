console.log(JSON.stringify((()=>{
// Analytic bracket checked by numerical directional differentiation of deformation vector fields.
const M=(u,v)=>-u[0]*v[0]+u[1]*v[1], ext=(a,b)=>a.map((x,i)=>x+b[i]), scale=(a,s)=>a.map(x=>x*s);
const D=(X,i)=>scale(ext(X[i+1],scale(X[i-1],-1)),.5);
function frames(X,i){let v=D(X,i),l=Math.sqrt(M(v,v)),t=scale(v,1/l);return {v,t,l,n:[t[1],t[0]]};}
const zeros=[0,0],N=[0,0,1,0,0],L=[0,1,0,0,0],R=[0,0,0,1,0];
function vec(X,A,kind){return X.map((_,i)=>i===0||i===4?zeros:scale(frames(X,i)[kind],A[i]));}
function bracket(X,A,B,kind){
 let V=vec(X,A,kind),W=vec(X,B,kind),h=1e-5;
 function derivative(V,B){let P=X.map((x,i)=>ext(x,scale(V[i],h))),Q=X.map((x,i)=>ext(x,scale(V[i],-h)));
 return scale(ext(vec(P,B,kind)[2],scale(vec(Q,B,kind)[2],-1)),1/(2*h));}
 return ext(derivative(V,B),scale(derivative(W,A),-1));
}
const X=[[0,0],[0,1],[0,2],[0,3],[1.5,4.5]];
const suite=[[N,L,'n',[0,.5]],[N,R,'n',[0,-.625]],[N,R,'v',[-.375,-.625]]];let max=0;
for(const [A,B,k,w] of suite)max=Math.max(max,...bracket(X,A,B,k).map((x,i)=>Math.abs(x-w[i])));
if(max>1e-9)throw Error('frame discrepancy');
return {cases:suite.length,max,normalTangentRatios:[1,1.25],spatialNormalLeakage:-.375};
})(),null,2));
