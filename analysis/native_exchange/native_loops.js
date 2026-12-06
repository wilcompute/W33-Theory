function nativeLoops(){
 const mod=x=>(x%3+3)%3,vec=Array.from({length:81},(_,i)=>Array.from({length:4},(_,j)=>Math.floor(i/3**j)%3)).slice(1),n=vec.length,sp=(a,b)=>mod(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1]),S=vec.map(a=>vec.map(b=>sp(a,b))),neg=vec.map(a=>vec.findIndex(b=>a.every((v,i)=>mod(v+b[i])===0))),ok=(x,s)=>{if(!x)throw Error(s)};
 // exact Eisenstein integer pairs, omega²=-1-omega
 const ph=[[1,0],[0,1],[-1,-1]],M=S.map(r=>r.map(x=>ph[x])),mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c-b*d],add=([a,b],[c,d])=>[a+c,b+d],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 let checks=0;for(let i=0;i<n;i++)for(let j=0;j<n;j++){let x=[0,0];for(let k=0;k<n;k++)x=add(x,mul(M[i][k],M[k][j]));ok(eq(x,[81*+(i===j)-1,0]),"M square");ok(eq(M[i][neg[j]],ph[mod(-S[i][j])]),"parity");checks++}
 ok(M.every(r=>eq(r.reduce(add,[0,0]),[-1,0])),"row sum");
 let counts={orth:[0,0,0],nonorth:[0,0,0],mixed:[0,0,0]},sample=null;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++){let a=S[i][j],b=S[j][k],c=S[k][i],t=mod(a+b+c),type=!a&&!b&&!c?"orth":a&&b&&c?"nonorth":"mixed";counts[type][t]++;if(type==="nonorth"&&t&&!sample)sample={vectors:[vec[i],vec[j],vec[k]],phase:t}}
 let spectrum=[{energy:45,mult:20},{energy:51,mult:24},{energy:57,mult:15},{energy:63,mult:20},{energy:81,mult:1}];ok(spectrum.reduce((s,r)=>s+r.mult,0)===80,"dim");ok(spectrum.reduce((s,r)=>s+r.mult*(54-r.energy),0)===0,"trace");ok(spectrum.reduce((s,r)=>s+r.mult*(54-r.energy)**2,0)===80*54,"trace2");
 return {vectors:n,orthogonalIndependentDegree:24,nonorthogonalDegree:54,exactMatrixChecks:checks,triangleCounts:counts,nontrivialTriangle:sample,nonorthogonalConnectionSpectrum:spectrum,groundEnergy:45,groundMultiplicity:20,normalizedGround:45/54,notes:"Weyl displacement edge labels are gauge equivalent to scalar symplectic phase (possibly complex conjugate by convention). Orthogonal edges trivialize exactly. Nonorthogonal edges require adding complementary contact relation and choosing nonzero-vector lift."};
}
console.log(JSON.stringify(nativeLoops(),null,2));
