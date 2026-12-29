// dec29b_gravity.js -- exact local Weyl constraints and finite walker/field replay.
'use strict';const assert=require('node:assert/strict');
const k=r=>r.join(','), vadd=(a,b)=>a.map((x,i)=>x+b[i]), neg=a=>a.map(x=>-x);
const P=es=>{let m=new Map();for(let [r,c] of es)m.set(k(r),(m.get(k(r))||0)+c);return [...m].filter(([_,v])=>v!==0).map(([r,c])=>[r.split(',').map(Number),c]);};
const plus=(...ps)=>P(ps.flat()),scale=(c,p)=>P(p.map(([r,v])=>[r,c*v]));
const mul=(a,b)=>P(a.flatMap(([r,v])=>b.map(([s,w])=>[vadd(r,s),v*w])));
const sq=p=>mul(p,p), delta=r=>[[r,1]], e=i=>[0,1,2].map(j=>+(i===j));
const D=[0,1,2].map(i=>plus(delta(e(i)),scale(-1,delta(neg(e(i))))));
const Lap=plus(...D.map(sq)), zero=[], origin=[0,0,0], mod=x=>((x%3)+3)%3;
const adj=p=>p.map(([r,v])=>[neg(r),v]), coeff=(p,r)=>p.find(([s])=>k(s)===k(r))?.[1]||0;
const dot=(a,b)=>plus(...a.map((x,i)=>mul(x,b[i])));
const proj=(a,b)=>coeff(dot(a.map(adj),b),origin);
const R=[...D.map(d=>plus(sq(d),scale(-1,Lap))),scale(2,mul(D[0],D[1])),scale(2,mul(D[0],D[2])),scale(2,mul(D[1],D[2]))];
// Twice momentum divergence on canonical pi=(p11,p22,p33,2p12,2p13,2p23)
const L2=[[scale(2,D[0]),zero,zero,D[1],D[2],zero],
 [zero,scale(2,D[1]),zero,D[0],zero,D[2]],
 [zero,zero,scale(2,D[2]),zero,D[0],D[1]]];
const Q=[sq(D[1]),sq(D[0]),zero,scale(-2,mul(D[0],D[1])),zero,zero];
const gauges=L2.map(l=>l.map(adj));
assert(gauges.every(g=>dot(R,g).length===0&&dot(Q,g).length===0));
// Explicit local divergence-free trace-free h displacement, not a gauge direction.
const a=[D[1],scale(-1,D[0]),zero], b=[mul(D[0],D[2]),mul(D[1],D[2]),scale(-1,plus(sq(D[0]),sq(D[1])))];
const Vat=(i,j)=>plus(mul(Lap,mul(a[i],a[j])),scale(-1,mul(b[i],b[j])));
const V=[Vat(0,0),Vat(1,1),Vat(2,2),Vat(0,1),Vat(0,2),Vat(1,2)];
assert(plus(...V.slice(0,3)).length===0);
const div=[dot([D[0],D[1],D[2]],[V[0],V[3],V[4]]),
dot([D[0],D[1],D[2]],[V[3],V[1],V[5]]),dot([D[0],D[1],D[2]],[V[4],V[5],V[2]])];
assert(div.every(p=>p.length===0)&&dot(R,V).length===0);
const QV=dot(Q,V), pairing=coeff(QV,origin);
assert(pairing===-152&&mod(pairing)===1);
const Qradius=Math.max(...Q.flat().flatMap(([r])=>r.map(Math.abs))),Vradius=Math.max(...V.flat().flatMap(([r])=>r.map(Math.abs)));
const N=31, periodic=x=>((x%N)+N)%N, repr=x=>periodic(x)>(N-1)/2?periodic(x)-N:periodic(x);
const s=x=>delta([repr(x),0,0]), h=x=>[s(x),scale(-1,s(x)),scale(-1,s(x)),zero,zero,zero];
const incoming=(x,v)=>plus(s(x),scale(-1,s(x-v)));
const mom=(x,v)=>[incoming(x,v),zero,zero,zero,zero,zero];
const rho=x=>mul(sq(D[0]),s(x)), j=(x,v)=>scale(-1,mul(D[0],incoming(x,v)));
const wrap=p=>P(p.map(([r,c])=>[[repr(r[0]),r[1],r[2]],c]));
const eq=(a,b)=>wrap(plus(a,scale(-1,b))).length===0;
const qTable=Array.from({length:N},(_,x)=>mod(coeff(wrap(dot(Q,h(x))),origin))),pTable=Array.from({length:N},(_,x)=>[1,-1].map(v=>mod(proj(mom(x,v),V))));
const qsource=x=>qTable[periodic(x)],pV=(x,v)=>pTable[periodic(x)][v===1?0:1];
let checks=0;
for(let x=0;x<N;x++)for(let v of [-1,1]){
 assert(eq(dot(R,h(x)),scale(2,rho(x))));
 assert(eq(dot(L2[0],mom(x,v)),scale(-2,j(x,v))));
 assert(dot(L2[1],mom(x,v)).length===0&&dot(L2[2],mom(x,v)).length===0);
 for(let out of [-1,1]){
   const y=periodic(x+out);
   assert(eq(plus(rho(y),scale(-1,rho(x))),scale(-1,mul(D[0],j(y,out)))));
   const stress=plus(incoming(y,out),scale(-1,incoming(x,v)));
   assert(eq(plus(j(y,out),scale(-1,j(x,v))),scale(-1,mul(D[0],stress))));
   checks++;
 }
}
const C=(a=0,b=0)=>[a,b], A=(a,b)=>[a[0]+b[0],a[1]+b[1]], M=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],
 S=(c,a)=>[c*a[0],c*a[1]], conj=a=>[a[0],-a[1]], abs2=a=>a[0]**2+a[1]**2, phase=t=>[Math.cos(t),Math.sin(t)];
const size=N*2*3, idx=(x,v,n)=>((periodic(x)*2+(v===1?0:1))*3+n);
const vac=()=>Array.from({length:size},()=>C()), theta=2*Math.PI/3;
function freeFieldPulse(a,lam,tau){
 const b=vac();
 for(let x=0;x<N;x++)for(let v of [1,-1]){
   let d=Array.from({length:3},(_,n)=>M(a[idx(x,v,n)],phase(-lam*Math.cos(theta*mod(n+qsource(x))))));
   let p=pV(x,v);
   // physical X^V in the neutral dressed basis = omega^(-p) shift n.
   let f=Array.from({length:3},(_,k)=>d.reduce((sum,z,n)=>A(sum,S(1/Math.sqrt(3),M(z,phase(-theta*k*n)))),C()));
   f=f.map((z,k)=>M(z,phase(-2*tau*Math.cos(theta*(k+p)))));
   for(let n=0;n<3;n++)b[idx(x,v,n)]=f.reduce((sum,z,k)=>A(sum,S(1/Math.sqrt(3),M(z,phase(theta*k*n)))),C());
 }
 return b;
}
function step(a,lam,tau){
 const b=freeFieldPulse(a,lam,tau),out=vac();
 for(let x=0;x<N;x++)for(let n=0;n<3;n++){
   let forward=b[idx(x,1,n)],back=b[idx(x,-1,n)];
   out[idx(x+1,1,n)]=S(1/Math.sqrt(2),A(forward,back));
   out[idx(x-1,-1,n)]=S(1/Math.sqrt(2),A(forward,S(-1,back)));
 }return out;
}
function observables(a){
 const position=Array(N).fill(0),field=Array(3).fill(0);
 for(let x=0;x<N;x++)for(let v of [1,-1])for(let n=0;n<3;n++){
   let p=abs2(a[idx(x,v,n)]);position[x]+=p;field[n]+=p;
 }
 let purity=0;for(let n=0;n<3;n++)for(let m=0;m<3;m++){
   let z=C();for(let x=0;x<N;x++)for(let v of [1,-1])z=A(z,M(a[idx(x,v,n)],conj(a[idx(x,v,m)])));
   purity+=abs2(z);
 }
 return{position,field,purity,norm:position.reduce((x,y)=>x+y,0)};
}
function walk(lam,tau,x=0,v=1){
 let a=vac();for(let n=0;n<3;n++)a[idx(x,v,n)]=C(1/Math.sqrt(3),0);
 let obs=[observables(a)];
 for(let t=0;t<12;t++){a=step(a,lam,tau);obs.push(observables(a));}
 assert(Math.max(...obs.map(o=>Math.abs(o.norm-1)))<1e-12);
 return obs;
}
const controls=walk(0,0),mixed=walk(.7,.4),noCurrent=walk(.7,0);
assert(controls.every(o=>Math.abs(o.purity-1)<1e-12));
const tv=(a,b)=>.5*a.reduce((s,x,i)=>s+Math.abs(x-b[i]),0);
const rows=mixed.map((o,i)=>({ticks:i,purity:o.purity,TVFromFree:tv(o.position,controls[i].position),TVFromNoCurrent:tv(o.position,noCurrent[i].position),field:o.field}));
assert(rows.some(o=>o.purity<.95)&&rows.some(o=>o.TVFromFree>.03)&&rows.some(o=>o.TVFromNoCurrent>.03));
// Cross-check source-dependent phase and electric Weyl phase directly from sparse dressing.
assert(Array.from({length:N},(_,x)=>qsource(x)).some(q=>q!==0));
assert(Array.from({length:N},(_,x)=>pV(x,1)).some(p=>p!==0));
// Two independent packets: NO direct pair phase or pair coin; only the same bare neutral field pulses.
// Dress W(total) with summed h and p, which changes only source phase shifts in those pulses.
const n2=N*2, idx2=(x,v,y,w,n)=>((periodic(x)*2+(v===1?0:1))*n2+(periodic(y)*2+(w===1?0:1)))*3+n;
const zeros2=()=>Array.from({length:n2*n2*3},()=>C());
function twoStep(a,lam,tau){
 const pulse=zeros2(),out=zeros2();
 for(let x=0;x<N;x++)for(let v of [1,-1])for(let y=0;y<N;y++)for(let w of [1,-1]){
   const qt=mod(qsource(x)+qsource(y)),pt=mod(pV(x,v)+pV(y,w));
   let d=Array.from({length:3},(_,n)=>M(a[idx2(x,v,y,w,n)],phase(-lam*Math.cos(theta*mod(n+qt)))));
   let f=Array.from({length:3},(_,k)=>d.reduce((sum,z,n)=>A(sum,S(1/Math.sqrt(3),M(z,phase(-theta*k*n)))),C()));
   f=f.map((z,k)=>M(z,phase(-2*tau*Math.cos(theta*(k+pt)))));
   for(let n=0;n<3;n++)pulse[idx2(x,v,y,w,n)]=f.reduce((sum,z,k)=>A(sum,S(1/Math.sqrt(3),M(z,phase(theta*k*n)))),C());
 }
 for(let x=0;x<N;x++)for(let y=0;y<N;y++)for(let n=0;n<3;n++)for(let vo of [1,-1])for(let wo of [1,-1]){
   let z=C();for(let v of [1,-1])for(let w of [1,-1]){
     const factor=.5*(vo===-1&&v===-1?-1:1)*(wo===-1&&w===-1?-1:1);
     z=A(z,S(factor,pulse[idx2(x,v,y,w,n)]));
   }out[idx2(x+vo,vo,y+wo,wo,n)]=z;
 }return out;
}
function twoObs(a){
 const joint=Array.from({length:N},()=>Array(N).fill(0)),left=Array(N).fill(0),right=Array(N).fill(0);
 for(let x=0;x<N;x++)for(let v of [1,-1])for(let y=0;y<N;y++)for(let w of [1,-1])for(let n=0;n<3;n++)joint[x][y]+=abs2(a[idx2(x,v,y,w,n)]);
 for(let x=0;x<N;x++)for(let y=0;y<N;y++){left[x]+=joint[x][y];right[y]+=joint[x][y];}
 let I=0;for(let x=0;x<N;x++)for(let y=0;y<N;y++)if(joint[x][y]>1e-20)I+=joint[x][y]*Math.log2(joint[x][y]/left[x]/right[y]);
 return {left,right,I,norm:left.reduce((s,x)=>s+x,0)};
}
function twoWalk(lam,tau){
 let a=zeros2();for(let n=0;n<3;n++)a[idx2(0,1,2,-1,n)]=C(1/Math.sqrt(3),0);
 let obs=[twoObs(a)];for(let t=0;t<12;t++){a=twoStep(a,lam,tau);obs.push(twoObs(a));}
 assert(obs.every(o=>Math.abs(o.norm-1)<1e-12));return obs;
}
const duo=twoWalk(.7,.4),duoFree=twoWalk(0,0),rightAlone=walk(.7,.4,2,-1);
const pairRows=duo.map((o,i)=>({tick:i,mutualInformationBits:o.I,leftTVFromAlone:tv(o.left,mixed[i].position),rightTVFromAlone:tv(o.right,rightAlone[i].position),freeMI:duoFree[i].I}));
assert(pairRows.some(o=>o.leftTVFromAlone>.02&&o.rightTVFromAlone>.02&&o.mutualInformationBits>.01));
assert(pairRows.every(o=>Math.abs(o.freeMI)<1e-12));
// Static spectrum falsifier/repair. Finite Weyl words X^a Z^b omega^c.
const prodW=(a,b)=>[mod(a[0]+b[0]),mod(a[1]+b[1]),mod(a[2]+b[2]+a[1]*b[0])];
const adjW=a=>[mod(-a[0]),mod(-a[1]),mod(-a[2]+a[0]*a[1])];
function traceWords(s,n,third){
 let base=[[1,0,0],[0,1,0]];if(third)base.push([1,1,mod(2+s)]);
 const gens=base.flatMap(a=>[a,adjW(a)]);let words=[[0,0,0]];
 for(let t=0;t<n;t++)words=words.flatMap(w=>gens.map(g=>prodW(w,g)));
 let counts=[0,0,0];for(let w of words)if(w[0]===0&&w[1]===0)counts[w[2]]++;
 assert(counts[1]===counts[2]);
 return {counts,trace:3*(-1)**n*(counts[0]-counts[1])};
}
const staticSector=[0,1,2].map(s=>({s,tr2:traceWords(s,2,true),tr3:traceWords(s,3,true),tr4:traceWords(s,4,true)}));
assert(staticSector.every(x=>x.tr2.trace===18)&&staticSector.map(x=>x.tr3.trace).join(',')==='0,-27,-27');
let lo=-4,hi=-3;for(let i=0;i<80;i++){let x=(lo+hi)/2;if(x**3-9*x+9<0)lo=x;else hi=x;}
const chargedEnergy=(lo+hi)/2;
console.log(JSON.stringify({staticSector,chargedEnergy,neutralEnergy:-3,pairRows,pairing,Qradius,Vradius,exactSourceTransitions:checks,qsource:Array.from({length:N},(_,x)=>qsource(x)),pVforward:Array.from({length:N},(_,x)=>pV(x,1)),rows,freeFinal:controls.at(-1),mixedFinal:mixed.at(-1),noCurrentFinal:noCurrent.at(-1)},null,2));

