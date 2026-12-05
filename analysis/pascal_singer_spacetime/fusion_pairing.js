function additional(){
 const phi=(1+Math.sqrt(5))/2,l=3/8,lf=1/(phi*phi),theta=Math.acos(-1/3),tf=3*Math.PI/5,projDiff=Math.abs(Math.sin(Math.acos(Math.sqrt(l))-Math.acos(Math.sqrt(lf))));
 // Numerically compare the two exact unitary 2x2 representations.
 const C=(a,b=0)=>[a,b],add=([a,b],[c,d])=>[a+c,b+d],mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],sub=([a,b],[c,d])=>[a-c,b-d],conj=([a,b])=>[a,-b],mag=([a,b])=>Math.hypot(a,b);
 const matmul=(A,B)=>A.map((r,i)=>B[0].map((_,j)=>r.reduce((s,v,k)=>add(s,mul(v,B[k][j])),C(0))));
 const adj=A=>A[0].map((_,j)=>A.map(r=>conj(r[j]))),I=[[C(1),C(0)],[C(0),C(1)]],P=[[1,0],[0,0]];
 const Q=l=>[[l,Math.sqrt(l*(1-l))],[Math.sqrt(l*(1-l)),1-l]];
 const R=(P,t)=>P.map((r,i)=>r.map((x,j)=>add(C(i===j?1:0),mul(C(x),C(Math.cos(t)-1,Math.sin(t))))));
 const error=(A,B)=>Math.max(...A.flatMap((r,i)=>r.map((v,j)=>mag(sub(v,B[i][j])))));
 const opnorm=A=>{let B=matmul(adj(A),A),s=B[0][0][0]+B[1][1][0],d=B[0][0][0]*B[1][1][0]-mag(B[0][1])**2;return Math.sqrt((s+Math.sqrt(Math.max(0,s*s-4*d)))/2)};
 const Rw=R(P,theta),Sw=R(Q(l),theta),Rf=R(P,tf),Sf=R(Q(lf),tf);
 let braidError=error(matmul(matmul(Rf,Sf),Rf),matmul(matmul(Sf,Rf),Sf));
 // Reuse exact projective ternary orbit, calculate supported X/Z pairing.
 const mod=x=>(x%3+3)%3,coord=x=>Array.from({length:4},(_,i)=>Math.floor(x/3**i)%3),enc=v=>v.reduce((s,x,i)=>s+mod(x)*3**i,0),scale=(x,a)=>enc(coord(x).map(t=>a*t)),sum=(x,y)=>enc(coord(x).map((t,i)=>t+coord(y)[i])),canon=x=>scale(x,coord(x).find(Boolean));
 let pts=[...new Set(Array.from({length:80},(_,i)=>canon(i+1)))],L=new Map();for(let i=0;i<pts.length;i++)for(let j=i+1;j<pts.length;j++){let a=pts[i],b=pts[j],u=[a,b,canon(sum(a,b)),canon(sum(a,scale(b,2)))].sort((a,b)=>a-b);L.set(u.join(","),u)}
 const step=x=>{let t=Math.floor(x/27),y=x%27;return enc([-2*t,y%3-t,Math.floor(y/3)%3,Math.floor(y/9)%3])};
 let U=[1,3,canon(sum(1,3)),canon(sum(1,scale(3,2)))].sort((a,b)=>a-b),T=[];for(let i=0;i<40;i++){T.push(U);U=U.map(x=>canon(step(x))).sort((a,b)=>a-b)}
 const A=pts.map(p=>T.map(u=>+u.includes(p))),G=pts.map(p=>T.map(u=>+u.every(x=>mod(coord(p).reduce((s,t,i)=>s+t*coord(x)[i],0))===0)));
 function rr(a){a=a.map(v=>v.slice());let piv=[],r=0;for(let j=0;j<a[0].length&&r<a.length;j++){let i=a.findIndex((v,k)=>k>=r&&v[j]);if(i<0)continue;[a[i],a[r]]=[a[r],a[i]];for(let k=0;k<a.length;k++)if(k!==r&&a[k][j])a[k]=a[k].map((v,i)=>v^a[r][i]);piv.push(j);r++}return [a.slice(0,r),piv]}
 function kernel(a){let [r,p]=rr(a);return Array.from({length:a[0].length},(_,i)=>i).filter(i=>!p.includes(i)).map(i=>{let v=Array(a[0].length).fill(0);v[i]=1;p.forEach((j,k)=>v[j]=r[k][i]);return v})}
 const Z=kernel(A),X=kernel(G),pair=Z.map(z=>X.map(x=>z.reduce((s,v,i)=>s^(v&x[i]),0))),pairRank=rr(pair)[1].length;
 return {fibonacci:{lambdaW33:l,lambdaFibonacci:lf,phaseGapDegrees:(theta-tf)*180/Math.PI,projectorDistance:projDiff,Rdistance:opnorm(Rw.map((r,i)=>r.map((v,j)=>sub(v,Rf[i][j])))),Sdistance:opnorm(Sw.map((r,i)=>r.map((v,j)=>sub(v,Sf[i][j])))),braidError},orbitPairRank:pairRank,pairMatrix:pair};
}
console.log(JSON.stringify(additional(),null,2));
