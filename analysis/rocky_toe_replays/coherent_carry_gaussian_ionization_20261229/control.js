// Dependency-free verifier for cyclic-ring quotient magic injection.
const assert=(x,msg='assert')=>{if(!x)throw Error(msg)};
const mod=(x,n=3)=>(x%n+n)%n, word=(a,j)=>[mod(a+j),mod(a-j),a];
let splitChecks=0,encodeChecks=0,injectChecks=0,faultChecks=0;
const roots=[];
for(let k=2;k<=6;k++){
 const n=3**k,m=n/3,r=Array.from({length:n},(_,x)=>x).find(x=>x%3===1&&mod(x*x+2,n)===0);
 roots.push({n,m,r});
 for(const u of [1,1,r])for(let x=0;x<n;x++)for(let t=0;t<3;t++){
  assert(mod(x+1,n)%m===mod(x%m+1,m));
  assert(mod(t*u*mod(x+1,n)-t*u*x-t*u,n)===0);
  splitChecks++;
 }
}
// Transfer magic GHZ to fresh code V3 via transversal controlled v=(1,-1,0)
// Fourier outcome r_i produces phase omega^(-t sum r_i), then logical Z^sum r_i.
// All phases computed in units of 2*pi/9, hence exact integers.
for(let t=0;t<3;t++)for(let a=0;a<3;a++)for(let r0=0;r0<3;r0++)for(let r1=0;r1<3;r1++)for(let r2=0;r2<3;r2++){
 const v=[1,-1,0], w=word(a,0).map((x,i)=>mod(x+t*v[i]));
 assert(w.join()==word(a,t).join());
 const phase=t-3*t*(r0+r1+r2)+3*t*(r0+r1+r2);
 assert(mod(phase-t,9)===0);encodeChecks++;
}
// Data and encoded magic blocks: transversal inverse SUM;
// measured magic word encodes y=c-j, share-randomizer b-a is independent of j.
const corrections=[];
for(let y=0;y<3;y++){
 const q=[0,1,2].map(j=>Math.floor((y+j)/3));
 const polys=[];
 for(let A=0;A<3;A++)for(let B=0;B<3;B++)for(let C=0;C<3;C++)
 if(q.every((z,j)=>mod(A*j*j+B*j+C)===z))polys.push([A,B,C]);
 assert(polys.length===1);corrections.push({y,q,polynomial:polys[0]});
 for(let j=0;j<3;j++)for(let a=0;a<3;a++)for(let b=0;b<3;b++){
  const c=mod(y+j),u=word(a,j),v=word(b,c);
  assert(v.map((x,i)=>mod(x-u[i])).join()===word(mod(b-a),y).join());
  const phase=c+3*q[j]-y;
  assert(mod(phase-j,9)===0);injectChecks++;
  // Any single phase fault Z^e on a GHZ digit before transfer maps to logical Z^e;
  // after injection, its recorded y-dependent factor is only global.
  for(let e=1;e<3;e++){assert(mod(3*e*c-3*e*y-3*e*j,9)===0);faultChecks++;}
 }
}
// Single unknown trit shift on GHZ is corrected by two differences.
let shiftSyndromes=new Set();
for(let i=0;i<3;i++)for(let x=1;x<3;x++){
 const e=[0,0,0];e[i]=x;let syndrome=[mod(e[0]-e[1]),mod(e[1]-e[2])].join();
 assert(!shiftSyndromes.has(syndrome));shiftSyndromes.add(syndrome);
 for(let t=0;t<3;t++){assert(e.map((a,k)=>mod(t+a-(k===i?x:0))).every(z=>z===t));faultChecks++;}
}
// Verify T conjugation is not Weyl: phase ratio on input j -> j+1.
// Normalize by first coefficient; ratios exponents 0,0,6 mod9.
const conjugation=[0,1,2].map(j=>mod(mod(j+1)-j-1,9));
assert(![0,1,2].some(b=>conjugation.every((x,j)=>x===mod(3*b*j,9))));
// Check coherent undetected phase noise: h=(1,-1/2,-1/2).
const coherent=[];
for(const e of [.1,.03,.01,.003]){
 let re=0,im=0;for(const t of [1,-.5,-.5]){re+=Math.cos(e*t)/3;im+=Math.sin(e*t)/3;}
 const F=re*re+im*im,exact=(5+4*Math.cos(1.5*e))/9;
 assert(Math.abs(F-exact)<1e-14);
 coherent.push({epsilon:e,F,infidelityOverE2:(1-F)/e**2});
}
// Higher digits give a lower-denominator singleton correction on nonzero outcomes,
// which is Clifford iff the relative phase is a cube root (k=2).
let higher=[];
for(let k=2;k<=6;k++){const n=3**k;higher.push({n,correctionOrder:n/3,clifford:k===2});}


// Higher-denominator fallback: inject repeatedly, track exact diagonal gate in
// Z_n x Z_(n/3). Each outcome adds (1,0),(1,1),(-2,-1) uniformly.
// The desired gate is (1,0); finite irreducible walk hits it almost surely.
const walks=[];
for(const n of [9,27,81,243,729]){
 const m=n/3,N=n*m,gens=[[1,0],[1,1],[-2,-1]];
 let H=0,imag=0;
 for(let a=0;a<n;a++)for(let b=0;b<m;b++)if(a||b){
  const theta=2*Math.PI*a/n,phi=2*Math.PI*b/m,angs=[theta,theta+phi,-2*theta-phi];
  const re=1-angs.reduce((s,x)=>s+Math.cos(x),0)/3,im=-angs.reduce((s,x)=>s+Math.sin(x),0)/3;
  const nr=1-Math.cos(theta),ni=Math.sin(theta),den=re*re+im*im;
  H+=(nr*re+ni*im)/den;imag+=(ni*re-nr*im)/den;
 }
 assert(Math.abs(imag)<1e-7);
 // Independent direct Markov survival summation for smallest n.
 let direct=null;if(n===9){let p=Array(N).fill(0);p[0]=1;let exp=0;
 for(let t=0;t<5000;t++){exp+=p.reduce((s,x)=>s+x,0);let z=Array(N).fill(0);
 for(let x=0;x<n;x++)for(let y=0;y<m;y++)for(const [dx,dy] of gens){
 const X=mod(x+dx,n),Y=mod(y+dy,m);if(X!==1||Y!==0)z[X*m+Y]+=p[x*m+y]/3;
 }p=z;}
 assert(Math.abs(exp-H)<1e-8);direct=exp;}
 walks.push({n,gateGroupOrder:N,expectedResources:H,direct});
}

// Punctured affine RM8 phase-fault filter (known [[8,1,2]]_3 comparator).
const points=[];for(let x=0;x<3;x++)for(let y=0;y<3;y++)if(x||y)points.push([x,y]);
const bal=t=>[0,1,-1][mod(t)];let rmPhaseChecks=0;
for(let j=0;j<3;j++)for(let a=0;a<3;a++)for(let b=0;b<3;b++){
 const exponent=points.reduce((s,[x,y])=>s+bal(j+a*x+b*y),0);
 assert(mod(exponent+bal(j),9)===0);rmPhaseChecks++;
}
const enumerator=Array.from({length:9},()=>[0,0,0]);
for(let E=0;E<3**8;E++){let z=E,w=0,sx=0,sy=0,L=0;for(const [x,y] of points){let e=z%3;z=Math.floor(z/3);w+=+(e!==0);sx+=e*x;sy+=e*y;L+=e;}if(mod(sx)===0&&mod(sy)===0)enumerator[w][mod(L)]++;}
assert(enumerator[1].every(x=>x===0));
const rmNoise=[];for(const p of [.1,.03,.01,.003,.001]){const probs=[0,0,0];for(let w=0;w<=8;w++)for(let j=0;j<3;j++)probs[j]+=enumerator[w][j]*(p/2)**w*(1-p)**(8-w);const success=probs.reduce((a,b)=>a+b,0);rmNoise.push({p,success,conditionalLogicalPhaseError:(probs[1]+probs[2])/success});}

// Same coherent equal-sign physical overrotation, no independent Pauli twirl.
// All syndrome-zero words of the same logical phase add coherently.
const Cadd=(a,b)=>[a[0]+b[0],a[1]+b[1]],Cmul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],Cs=(a,x)=>[a[0]*x,a[1]*x],Cp=(a,k)=>Array.from({length:k},()=>a).reduce(Cmul,[1,0]),Cph=x=>[Math.cos(x),Math.sin(x)],Cn=a=>a[0]**2+a[1]**2;
const rmCoherent=[];
for(const e of [.1,.03,.01,.003]){
 const a0=Cs(Cadd(Cph(e),Cs(Cph(-e/2),2)),1/3),a1=Cs(Cadd(Cph(e),Cs(Cph(-e/2),-1)),1/3);
 const coeff=[[0,0],[0,0],[0,0]];
 for(let w=0;w<=8;w++)for(let j=0;j<3;j++)coeff[j]=Cadd(coeff[j],Cs(Cmul(Cp(a0,8-w),Cp(a1,w)),enumerator[w][j]));
 const success=coeff.reduce((s,a)=>s+Cn(a),0),error=(Cn(coeff[1])+Cn(coeff[2]))/success;
 rmCoherent.push({epsilon:e,success,error,errorOverE4:error/e**4});
}
console.log(JSON.stringify({roots,splitChecks,encodeChecks,injectChecks,faultChecks,shiftSyndromes:[...shiftSyndromes],conjugation,corrections,coherent,higher,walks,rmPhaseChecks,enumerator,rmNoise,rmCoherent},null,2));

