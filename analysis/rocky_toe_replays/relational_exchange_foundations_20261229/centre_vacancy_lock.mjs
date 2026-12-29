// Numerical replay of the supplied Csaszar selector and mobile vacancy comparator.
// Reconstructs the 896-state positive ground vector via its 14 symmetry orbits.
const n=7, pop=b=>b.toString(2).split('1').length-1;
const masks=[[0,1,3],[0,2,3]].flatMap(f=>Array.from({length:7},(_,i)=>127^f.reduce((b,j)=>b|(1<<((i+j)%7)),0)));
const chi=(b,q)=>1-2*(pop(b&q)%2);
const pen=(b,r)=>masks.reduce((z,q)=>z+1-chi(b^(1<<r),q),0)/16;
const E=b=>-((7-2*pop(b))**2-7)/2+masks.reduce((z,q)=>z+chi(b,q),0);
const affine=(b,a,t)=>Array.from({length:n},(_,i)=>((b>>i)&1)<<((a*i+t)%7)).reduce((a,b)=>a+b);
const canon=(b,r)=>{let k=127;for(let a=1;a<7;a++){let t=affine(b,a,(7-(a*r)%7)%7);k=Math.min(k,t,127^t)}return k};
const sizes=new Map;
for(let b=0;b<128;b++)for(let r=0;r<7;r++){
 const k=canon(b,r);sizes.set(k,(sizes.get(k)||0)+1);
 if(pop(b)===1 && pen(b,r)!==+(b!==(1<<r)))throw Error('lock');
}
const K=[...sizes.keys()]; const m=K.length;
const low=[]; 
for(const h of [.03,.06,.12])for(const x of [0,3,4,5,10]){
const tau=h*h*3/8,D=2*tau*x;
const H=K.map((b,i)=>{
 const r=Array(m).fill(0);r[i]=E(b)+D*pen(b,0);
 for(let j=0;j<n;j++){r[K.indexOf(canon(b^(1<<j),0))]-=h;if(j)r[K.indexOf(canon(b,j))]-=tau}
 return r.map((v,j)=>v*Math.sqrt(sizes.get(b)/sizes.get(K[j])));
});
const orig=H.map(row=>row.slice()); if(H.some((row,i)=>row.some((v,j)=>Math.abs(v-H[j][i])>1e-12)))throw Error('asymmetry');
const V=K.map((b,i)=>K.map((c,j)=>+(i===j)));
for(let it=0;it<10000;it++){
 let p=0,q=1;for(let i=0;i<m;i++)for(let j=i+1;j<m;j++)if(Math.abs(H[i][j])>Math.abs(H[p][q]))[p,q]=[i,j];
 if(Math.abs(H[p][q])<1e-14)break;
 const t=.5*Math.atan2(2*H[p][q],H[q][q]-H[p][p]);const c=Math.cos(t),s=Math.sin(t);
 for(let i=0;i<m;i++){const [a,b]=[H[i][p],H[i][q]];H[i][p]=c*a-s*b;H[i][q]=s*a+c*b;const [d,e]=[V[i][p],V[i][q]];V[i][p]=c*d-s*e;V[i][q]=s*d+c*e;}
 for(let j=0;j<m;j++){const [a,b]=[H[p][j],H[q][j]];H[p][j]=c*a-s*b;H[q][j]=s*a+c*b;}
}
const u=H.reduce((k,v,i)=>v[i]<H[k][k]?i:k,0);
let res=0; for(let i=0;i<m;i++)res=Math.max(res,Math.abs(orig[i].reduce((a,v,j)=>a+v*V[j][u],0)-H[u][u]*V[i][u])); if(res>1e-11 || V.some(row=>row[u]*V[0][u]<=0))throw Error('ground verification '+res);
let rad=0,p=0;
for(let i=0;i<m;i++){
 const b=K[i],w=V[i][u]**2;
 if(b===1)p+=w;
 const s0=1-2*(b&1),sum=7-2*pop(b);rad+=w*s0*(sum-s0)*49/42;
}
low.push([h,x,p,rad,res]);
}
console.log(JSON.stringify({orbitCount:m,columns:['h','Delta/(tau_a+tau_b)','matchedOneMinorityWeight','radialQuadraticCoefficient','groundResidualInf'],results:low},null,2));
