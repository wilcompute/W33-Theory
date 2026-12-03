// node fcc_recoil_scattering.js
const kap=.25,m2=1,M=5,C=M*kap,L=4,N=L**3/2,a=Math.PI/2;
const bs=[[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1]];
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0), add=(a,b)=>a.map((x,i)=>x+b[i]), sub=(a,b)=>a.map((x,i)=>x-b[i]);
const scale=(a,f)=>a.map(x=>x*f), lap=p=>2*bs.reduce((t,b)=>t+1-Math.cos(dot(p,b)),0);
const E=p=>Math.sqrt(m2+kap*lap(p)), O=p=>Math.sqrt(C/M*lap(p));
const Q=p=>[0,1,2].map(i=>kap*bs.reduce((t,b)=>t+b[i]*Math.sin(dot(p,b)),0));
const v=p=>scale(Q(p),1/E(p));
const hard=[[a,0,a],[0,a,0],[0,a,a],[a,0,0]], qs=hard.map(Q), es=hard.map(E);
const signs=[1,1,-1,-1];
const assert=(x,m)=>{if(!x)throw Error(m);}, near=(a,b,e=1e-12)=>Math.abs(a-b)<e;
const factor=(i,j)=>add(scale(qs[i],es[j]),scale(qs[j],es[i]));
const channels=[[0,1,2,3],[0,2,1,3],[0,3,1,2]].map(([i,j,k,l],idx)=>{
 const momentum=add(scale(hard[i],signs[i]),scale(hard[j],signs[j]));
 const w=signs[i]*es[i]+signs[j]*es[j], omega=O(momentum), omega2=omega*omega;
 const weight=dot(factor(i,j),factor(k,l));
 const Pprop=omega2/(w*w-omega2), direct=w*w/(w*w-omega2);
 assert(near(1+Pprop,direct),"canonical seagull plus exchange vs velocity-kernel Ward");
 return {channel:["s","t","u"][idx],momentum,w,omega2,contact:weight,exchange:weight*Pprop,total:weight*direct};
});
const W=channels.reduce((s,c)=>s+c.total,0), norm=1/(4*M*N*Math.sqrt(es.reduce((a,b)=>a*b,1)));
const contact=channels.reduce((s,c)=>s+c.contact,0)*norm,recoilTree=W*norm;
const base=1/(8*N*Math.sqrt(3)), qIn=add(qs[0],qs[1]),qOut=add(qs[2],qs[3]),dq=sub(qOut,qIn);
assert(near(contact,(1+Math.sqrt(3)/8)/(2*M*N))&&recoilTree>0&&channels[1].total===0,"exact channel certificates");
const canon=p=>{const c=r=>r.map(x=>(x+L)%L).join(",");return c(p)<c(p.map(x=>x+L/2))?c(p):c(p.map(x=>x+L/2));};
const modes=new Map;
for(let i=0;i<L;i++)for(let j=0;j<L;j++)for(let k=0;k<L;k++){
 const p=[i,j,k];modes.set(canon(p),scale(p,2*Math.PI/L));
}
let minDecayMargin=Infinity,minPairMargin=Infinity;
for(const [i,p] of modes)for(const [j,r] of modes)if(i!==j){
 minDecayMargin=Math.min(minDecayMargin,O(sub(p,r))-Math.abs(E(p)-E(r)));
 minPairMargin=Math.min(minPairMargin,E(p)+E(r)-O(add(p,r)));
}
assert(modes.size===32&&minDecayMargin>0&&minPairMargin>0,"stability witnesses");
const unit=1/Math.sqrt(2),eps=[unit,-unit,0], asym=2/(3*Math.sqrt(2));
function soft(h){
 const q=[0,0,h], w=O(q), Psub=sub(add(hard[0],hard[1]),q), target=es[0]+es[1]-w;
 let kx=0;
 for(let i=0;i<12;i++){
  const fout=[kx,a,a],gout=sub(Psub,fout);
  kx-=(E(fout)+E(gout)-target)/(v(fout)[0]-v(gout)[0]);
 }
 const fout=[kx,a,a],gout=sub(Psub,fout), ext=[hard[0],hard[1],fout,gout];
 let amp=0;
 for(let i=0;i<4;i++){
  const p=ext[i], en=E(p), s=i<2?-1:1, l=add(p,scale(q,s)), el=en+s*w;
  const J=add(scale(Q(l),en),scale(Q(p),el));
  amp+=w*dot(eps,J)/(el*el-E(l)**2);
 }
 return {h,w,kx,shellError:E(fout)+E(gout)+w-es[0]-es[1],strippedSoftAmplitude:amp,asymptoticError:amp-asym};
}
const softs=[.03,.01,.003,.001,.0001,.00001].map(soft);
assert(softs.every(x=>Math.abs(x.shellError)<1e-14)&&Math.abs(softs.at(-1).asymptoticError)<1e-5,"real soft emission control");
console.log(JSON.stringify({N,M,C,es,qs,qIn,qOut,dq,deltaR:scale(dq,-1),equalUniformKinetic:near(dot(qIn,qIn),dot(qOut,qOut)),
  exactHamiltonian:{onsitePerLambda:base,mandatoryContact:contact,QcommAtLambda1:-dq[0]*(base+contact),RcommAtLambda1:dq[0]*(base+contact)},
  channels,recoilTree,treeAtLambda1:base+recoilTree,minDecayMargin,minPairMargin,asym,softs},null,2));

