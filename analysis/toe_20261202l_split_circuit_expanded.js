"use strict";
const calc=function calc(){
 let seed=20261202,rand=p=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>12)%p};
 const out=[];
 for(let p of [3,5])for(let L of [19,21]){
  const V=L**3,pts=Array.from({length:V},(_,i)=>[Math.floor(i/L**2),Math.floor(i/L)%L,i%L]),ix=x=>x.reduce((a,b)=>a*L+(b%L+L)%L,0),mod=x=>(x%p+p)%p,iv=x=>{for(let i=1;i<p;i++)if(mod(i*x)===1)return i;throw Error("nonunit")},z=()=>Array(V).fill(0),rnd=()=>pts.map(()=>rand(p)),plus=(...a)=>a[0].map((_,i)=>mod(a.reduce((s,r)=>s+r[i],0))),sc=(a,c)=>a.map(v=>mod(v*c)),sub=(a,b)=>plus(a,sc(b,-1)),T=(a,i,n=1)=>pts.map(x=>a[ix(x.map((v,j)=>v+(j===i?n:0)))]),d=(a,i)=>sub(T(a,i),a),ell=(a,i)=>T(d(d(a,i),i),i,-1),dy=a=>d(a,1),dz=a=>d(a,2),dx=a=>sc(d(a,0),iv(2)),x=a=>T(a,0),xi=a=>T(a,0,-1),y=a=>T(a,1),yi=a=>T(a,1,-1),zz=a=>T(a,2),zi=a=>T(a,2,-1),sp=(a,i)=>plus(a,T(a,i)),sig=a=>plus(ell(a,1),ell(a,2)),alpha=a=>sub(sc(a,iv(4)),sc(xi(sp(sp(sig(a),0),0)),iv(128))),D=a=>plus(a,sig(alpha(a))),E=h=>yi(zi(plus(sc(dz(dz(h[3])),-1),sc(dy(dz(h[4])),2),sc(dy(dy(h[5])),-1)))),same=(a,b)=>JSON.stringify(a)===JSON.stringify(b),vadd=(a,b)=>a.map((x,i)=>plus(x,b[i])),vsub=(a,b)=>a.map((x,i)=>sub(x,b[i])),vmul=(v,a)=>v.map(f=>f(a)),zeroV=n=>Array.from({length:n},z);
  const pairs=[[0,0],[0,1],[0,2],[1,1],[1,2],[2,2]],der=[dx,dy,dz],shift=[x,y,zz],backshift=[xi,yi,zi];
  const Bci=b=>[sc(x(plus(sc(b[0],-1),b[3],b[5])),iv(2)),sc(x(y(b[1])),-iv(2)),sc(x(zz(b[2])),-iv(2)),sc(y(plus(b[0],sc(b[3],-1),b[5])),iv(2)),sc(y(zz(b[4])),-iv(2)),sc(zz(plus(b[0],b[3],sc(b[5],-1))),iv(2))];
  const vb=a=>Bci([a,z(),z(),z(),z(),z()]),Lt=t=>{let k=a=>sc(xi(sp(a,0)),iv(4));return Bci([z(),z(),z(),k(zi(t[2])),sc(k(yi(zi(t[1]))),-2),k(yi(t[0]))])};
  const va=a=>[sc(y(ell(a,1)),iv(4)),sc(dy(dz(a)),iv(8)),sc(zz(a),iv(2))],vn=a=>[y(plus(sc(a,iv(4)),sc(ell(a,1),iv(8)))),sc(dy(dz(a)),iv(8)),zz(plus(sc(a,iv(4)),sc(ell(a,2),iv(8))))];
  const aa=a=>yi(sub(sc(a,2),ell(a,2))),bb=a=>sc(yi(zi(dy(dz(a)))),2),cc=a=>zi(sub(sc(a,2),ell(a,1))),c1t=t=>plus(aa(t[0]),bb(t[1]),cc(t[2])),c1h=h=>sc(sp(E(h),0),iv(2));
  const k1=a=>vsub([a,z(),z()],va(aa(a))),k2=a=>vsub([z(),a,z()],va(bb(a)));
  const u=a=>vsub(vb(sc(a,-iv(2))),Lt(vn(sc(sp(a,0),iv(2))))),w0=a=>Lt(k1(a)),w2=a=>Lt(k2(a)),sy=a=>vadd(vb(sc(xi(sig(a)),-1)),[sc(xi(d(d(a,0),0)),iv(4)),z(),z(),z(),z(),z()]),rfun=a=>sub(a,E(w0(a))),w=a=>vadd(w0(a),sy(sc(x(alpha(alpha(rfun(a)))),2))),beta=a=>sub(D(rfun(a)),sc(rfun(a),2));
  function R(h){let h0=[sc(plus(...h[0]),iv(2)),sub(sc(plus(...h[1]),iv(2)),sc(dy(h[0][0]),iv(4))),sub(sc(plus(...h[2]),iv(2)),sc(dz(h[0][0]),iv(4))),h[3][0],h[4][0],h[5][0]],r=[sc(h[0][0],iv(2)),h[1][0],h[2][0]],t=pairs.slice(3).map(([i,j],a)=>plus(sub(h[a+3][1],h[a+3][0]),sc(der[i](r[j]),-1),sc(der[j](r[i]),-1),der[i](h0[j]),der[j](h0[i]),sc(dx(h0[a+3]),-1)));return [h0,r,t]}
  function Ri(h,r,t){let out=[[sc(r[0],2),sc(sub(h[0],r[0]),2)],[r[1],plus(sc(h[1],2),dy(r[0]),sc(r[1],-1))],[r[2],plus(sc(h[2],2),dz(r[0]),sc(r[2],-1))]];for(let a=3;a<6;a++){let [i,j]=pairs[a];out.push([h[a],plus(t[a-3],h[a],der[i](r[j]),der[j](r[i]),sc(der[i](h[j]),-1),sc(der[j](h[i]),-1),dx(h[a]))])}return out}
  function forward(h){let [a,r,t]=R(h),s=plus(c1h(a),c1t(t)),rem=vsub(t,vn(sub(s,c1h(a)))),q=sc(zi(rem[2]),2),v1=sub(rem[0],va(q)[0]),v2=sub(rem[1],va(q)[1]),e=E(a),H=vadd(vadd(vadd(a,u(e)),w(v1)),w2(v2));return {H,r,s,t1:plus(e,beta(v1)),t2:v2}}
  function inverse({H,r,s,t1,t2}){let J=vsub(H,w2(t2)),v1=sub(E(J),D(t1)),e=sub(t1,beta(v1)),a=vsub(vsub(J,u(e)),w(v1)),t=vadd(vadd(k1(v1),k2(t2)),vn(sub(s,c1h(a))));return Ri(a,r,t)}
  const fplus=(a,b)=>a.map((v,i)=>plus(v,b[i])),fsc=(a,c)=>a.map(v=>sc(v,c)),fT=(a,i,n=1)=>i===0?(n===1?[a[1],x(a[0])]:[xi(a[1]),a[0]]):a.map(v=>T(v,i,n)),fd=(a,i)=>fplus(fT(a,i),fsc(a,-1));
  function Gf(v){return pairs.map(([i,j])=>fplus(fd(v[j],i),fd(v[i],j)))}
  function Gc(v){return pairs.map(([i,j])=>plus(der[i](v[j]),der[j](v[i])))}
  function Cf(h){let out=[z(),z()];for(let a=0;a<6;a++){let [i,j]=pairs[a],v=h[a];if(i===j){for(let k=0;k<3;k++)if(k!==i)out=fplus(out,fsc(fT(fT(fd(fd(v,k),k),k,-1),i,-1),-1))}else out=fplus(out,fsc(fT(fT(fd(fd(v,i),j),i,-1),j,-1),2))}return out}
  function Cc(h){let out=z();for(let a=0;a<6;a++){let [i,j]=pairs[a],v=h[a];if(i===j){for(let k=0;k<3;k++)if(k!==i)out=plus(out,sc(backshift[i](backshift[k](der[k](der[k](v)))),-1))}else out=plus(out,sc(backshift[i](backshift[j](der[i](der[j](v)))),2))}return out}

  const flatten=h=>h.flatMap(a=>a),flat=f=>[...f.H,...f.r,f.t1,f.t2,f.s],unflat=a=>({H:a.slice(0,6),r:a.slice(6,9),t1:a[9],t2:a[10],s:a[11]}),imp=()=>{let a=z();a[0]=1;return a};
  let count=(f)=>{let n=0,radius=0,perInput=[];for(let a=0;a<12;a++){let v=zeroV(12);v[a]=imp();let q=f(v),num=0;for(let b=0;b<12;b++)for(let i=0;i<V;i++)if(q[b][i]){num++;radius=Math.max(radius,...pts[i].map(x=>Math.min(x,L-x)))}n+=num;perInput.push(num)}return {nonzeroLaurentTerms:n,maxCoordinateRadius:radius,perInput}}
  let F=count(v=>flat(forward(Array.from({length:6},(_,i)=>v.slice(2*i,2*i+2))))),B=count(v=>flatten(inverse(unflat(v))));
  if(F.maxCoordinateRadius>=Math.floor(L/2)||B.maxCoordinateRadius>=Math.floor(L/2))throw Error('period alias bound');
  out.push({p,L,forward:F,inverse:B,ancillaSUMlayersUpperBound:F.nonzeroLaurentTerms+B.nonzeroLaurentTerms,swapLayer:1,ancillaQuditsPerCoarseCell:12})
 }
 if(out[0].forward.nonzeroLaurentTerms!==out[1].forward.nonzeroLaurentTerms||out[0].inverse.nonzeroLaurentTerms!==out[1].inverse.nonzeroLaurentTerms||out[2].forward.nonzeroLaurentTerms!==out[3].forward.nonzeroLaurentTerms||out[2].inverse.nonzeroLaurentTerms!==out[3].inverse.nonzeroLaurentTerms)throw Error('alias comparison');
 return {rows:out,scope:"Finite-support impulse counts mod p for explicit canonical maps, checked two large periods. One controlled SUM layer per nonzero coefficient-translation between disjoint data and ancilla registers; swap then inverse subtract. Parallel layers independent of lattice volume, no optimized layout/gate error/physical hardware claim."}
};
console.log(JSON.stringify(calc(),null,2));
