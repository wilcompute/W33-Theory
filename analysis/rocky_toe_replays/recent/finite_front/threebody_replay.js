function run(N, inSigned, outSigned) {
const mod=i=>((i%N)+N)%N;
const es=Array.from({length:N},(_,i)=>3-Math.cos(2*Math.PI*i/N));
const qs=es.map((x,i)=>x*Math.sin(2*Math.PI*i/N));
const E=a=>a.reduce((x,i)=>x+es[i],0), Q=a=>a.reduce((x,i)=>x+qs[i],0);
const I=inSigned.map(mod), F=outSigned.map(mod), z=E(I);
const states=Array.from({length:N*N},(_,k)=>[Math.floor(k/N),k%N,mod(-Math.floor(k/N)-k%N)]);
const V=(a,b,p)=>a[2-2*p]===b[2-2*p] ? (E(a)-E(b))**2/N : 0;
const wedges=[];
for(const a of states)for(const p of [0,1])for(const r of [0,1])if(p!==r){
 const w=V(F,a,p)*V(a,I,r); if(w>1e-25)wedges.push([a,w]);
}
let bornMax=0, shellPairs=0;
for(const a of states)for(const b of states)if(Math.abs(E(a)-E(b))<1e-12) {
 shellPairs++; for(const p of [0,1])bornMax=Math.max(bornMax,V(a,b,p));
}
const gauged=[.37,.1,1e-5].map(omega=>{
 const terms=[0,0,0]; let rhs=0;
 for(const [a,w] of wedges) {
 const x=w/(z-E(a)), y=w/(z+omega-E(a));
 terms[0]+=(Q(F)-Q(a))*x;
 terms[1]+=omega*Q(a)*x/(z+omega-E(a));
 terms[2]+=(Q(a)-Q(I))*y; rhs+=Q(F)*x-y*Q(I);
 }
 return {omega,terms,rhs,error:terms.reduce((a,b)=>a+b,0)-rhs};
});
const T=wedges.reduce((v,[a,w])=>v+w/(z-E(a)),0);
return {N, T, residual:(Q(F)-Q(I))*T, shellPairs, bornMax, wedges, gauged};
}
console.log(JSON.stringify([run(8,[1,2,-3],[-1,-2,3]),run(12,[1,2,-3],[-1,-2,3])],null,2));
