
const assert=require("node:assert/strict"),mod=(x,n)=>(x%n+n)%n,pi=Math.PI;
function route(n,edges,K){let M=n*K,ad=Array.from({length:n},()=>[]);edges.forEach(([u,v],i)=>{ad[u].push([v,i]);ad[v].push([u,i]);});
 let q=Array(n).fill(0),b=Array(edges.length).fill(0),moves=0,maxBad=0,maxGrad=0,maxE=0;
 function g(){let v=q.map(x=>-x);edges.forEach(([u,w],i)=>{v[u]-=b[i];v[w]+=b[i]});return v.map(x=>mod(x,M));}
 function check(){let bad=g().filter(x=>x!==0).length,grad=edges.reduce((s,[u,v])=>s+(q[u]-q[v])**2/K**2,0);maxBad=Math.max(maxBad,bad);maxGrad=Math.max(maxGrad,grad);maxE=Math.max(maxE,bad+grad);assert(bad<=1&&grad<=edges.length/K**2+1e-12);}
 function inc(v){q[v]++;moves++;check();}
 function swap(i){let [u,v]=edges[i],a=g(),old=b[i];b[i]=mod(b[i]+a[u]-a[v],M);let w=g();assert.equal(w[u],a[v]);assert.equal(w[v],a[u]);assert(w.every((x,j)=>j===u||j===v||x===a[j]));assert.equal(mod(b[i]+w[u]-w[v],M),old);moves++;check();}
 for(let k=0;k<K;k++){let seen=new Set([0]);inc(0);function dfs(u){for(let [v,i] of ad[u])if(!seen.has(v)){seen.add(v);swap(i);inc(v);dfs(v);swap(i);}}dfs(0);assert.equal(seen.size,n);assert(q.every(x=>x===k+1));}
 assert(g().every(x=>x===0));assert.equal(moves,K*(3*n-2));return {n,K,M,edges:edges.length,moves,maxBad,maxGrad,maxE,bound:1+edges.length/K**2};
}
let paths=[];for(let n=3;n<=9;n++){let edges=Array.from({length:n-1},(_,i)=>[i,i+1]);if(n%2)edges.push([0,n-1]);for(let K of [1,2,4,8,16])paths.push(route(n,edges,K));}
function theta3(beta,kappa,eta,K,y=0){let u=[[1/Math.sqrt(2),0,-1/Math.sqrt(2)],[1/Math.sqrt(6),-2/Math.sqrt(6),1/Math.sqrt(6)]],lam=[1,3];let M=lam.map(l=>4*beta+kappa*l),Q=lam.map((l,i)=>eta*l+4*pi*pi*beta*kappa*l/M[i]);let A=u.map((v,i)=>8*pi*beta*v[y]/M[i]),V=4*u.reduce((s,v,i)=>s+v[y]**2/M[i],0),G=u.reduce((s,v,i)=>s+v[y]**2/lam[i],0),aq=A.reduce((s,t,i)=>s+t*t/Q[i],0);
 let z0=0,c=0,R=40*K;
 for(let a=-R;a<=R;a++)for(let b=-R;b<=R;b++){let x0=(2*a+b)/(K*Math.sqrt(2)),x1=3*b/(K*Math.sqrt(6))*-1; // u3=(1,-2,1), z=(a,b,-a-b)
  let w=Math.exp(-.5*(Q[0]*x0*x0+Q[1]*x1*x1));z0+=w;c+=w*Math.cos(A[0]*x0+A[1]*x1);
 }
 let W=Math.exp(-V/2)*c/z0,limit=Math.exp(-(V+aq)/2),lower=Math.exp(-4*G/(2*kappa));assert(W>=limit-1e-10&&limit>=lower-1e-10);
 if(eta===0)assert(Math.abs(limit-lower)<1e-12);
 return {beta,kappa,eta,K,W,limit,lower,error:Math.abs(W-limit),zeroRelativeProbability:1/z0};
}
let theta=[];for(let b of [.05,.2,1])for(let e of [0,.5])for(let K of [1,2,4,8,16])theta.push(theta3(b,1,e,K));
const N=27360,E=85050,K=Math.ceil(Math.sqrt(E)),c=102686,history=K*(3*N-2),M=Math.sqrt(Math.floor((history+1)/2)*Math.ceil((history+1)/2)),native={N,E,K,modulus:N*K,gradientBarrierUpper:E/K**2,gradientLower:.15*N/(4*K**2),dfsSteps:history,separateUnitOrder:K*(N+c),combinedUnitOrder:K*c,perfectTransferTimeIn1OverH:pi*M/2};
// Exhaust exact inequality behind gauge-invariant integer monopole TV bound
let gaugeCases=0;for(let i=-3;i<=3;i++)for(let j=-3;j<=3;j++)for(let k=-3;k<=3;k++)for(let l=-3;l<=3;l++)for(let m=-3;m<=3;m++)for(let n=-3;n<=3;n++){let a=[i,j,k,l,m,n];assert(a.reduce((s,x)=>s+x*x,0)>=Math.abs(i+j+k-l-m-n));gaugeCases++;}
console.log(JSON.stringify({paths,theta,native,gaugeCases},null,2));
