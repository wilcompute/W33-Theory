"use strict";
const calc=function calc(){
 let seed=20261202,rand=p=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>12)%p};
 const out=[];
 for(let p of [3,5,7])for(let L of [2,3,4,5]){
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
  const ex=[[0,0,0],[0,0,1],[0,0,2],[0,0,3],[0,1,0],[0,1,1],[0,1,2],[0,2,0],[0,2,1],[0,3,0],[1,0,0],[1,0,1],[1,0,2],[1,1,0],[1,1,1],[1,2,0],[2,0,0],[2,0,1],[2,1,0],[3,0,0]],aaP=[-177,195,134,32,272,303,84,173,112,21,-108,3,-2,19,1,9,-6,-1,-3,1],bbP=[1288,8389,-2199,-12828,-3646,-2759,-6304,-375,8631,16820,-2051,900,3519,1310,-434,-5397,-1570,-5521,-7054,3884];
  function poly(v,coeff){return sc(plus(...ex.map((e,n)=>{let a=v;for(let i=0;i<3;i++)for(let k=0;k<e[i];k++)a=sc(plus(T(a,i),T(a,i,-1)),iv(2));return sc(a,coeff[n])})),iv(4096))}
  function pre(f){let H=vsub(f.H,sy(x(poly(f.t1,aaP)))),t1=sc(plus(f.t1,poly(E(H),bbP)),iv(8));return {...f,H,t1,t2:sc(f.t2,4)}}
  function undo(f){let t1=sub(sc(f.t1,8),poly(E(f.H),bbP)),H=vadd(f.H,sy(x(poly(t1,aaP))));return {...f,H,t1,t2:sc(f.t2,iv(4))}}
  for(let t=0;t<6;t++){
   let h=Array.from({length:6},()=>[rnd(),rnd()]),f=pre(forward(h)),cf=Cf(h),factor=a=>xi(sp(plus(sc(a,iv(2)),sc(sig(a),iv(8))),0)),scalar=sc(plus(cf[0],factor(cf[1])),iv(2));
   if(!same(inverse(undo(f)),h))throw Error("inverse "+p+","+L);
   if(!same(f.s,cf[1])||!same(Cc(f.H),scalar))throw Error("scalar "+p+","+L);
   let v=Array.from({length:3},()=>[rnd(),rnd()]),g=pre(forward(Gf(v))),r=[sub(v[0][1],v[0][0]),plus(sub(v[1][1],v[1][0]),dy(v[0][0])),plus(sub(v[2][1],v[2][0]),dz(v[0][0]))];
   if(!same(g.H,Gc(v.map(x=>x[0])))||!same(g.r,r)||!same(g.s,z())||!same(g.t1,z())||!same(g.t2,z()))throw Error("gauge "+p+","+L)
  }
  const m=L%p?3:6,kc=2*V+(L%p?4:10);out.push({p,L,sitesCoarse:V,randomTrials:6,exactRoundTrip:true,exactScalarBlock:true,exactGaugeBlock:true,homogeneousNonsemisimple:L%p===0,coarseLogicalPairs:kc,fineLogicalPairs:kc+2*V})
 }
 return {rows:out,cases:out.length*6,scope:"Exact modular verification of fitted dyadic polynomial preconditioner and inverse, including scalar and displacement identities. Original split remains intact, not a quantum dynamics test."}
};
console.log(JSON.stringify(calc(),null,2));
