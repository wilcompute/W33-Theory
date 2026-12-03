"use strict";
const calc=function calc(){
 // Sparse Laurent-Clifford algebra: variables z^u a^v, Clifford mask, Gaussian-integer coefficients.
 const Z=()=>Array(6).fill(0),key=(e,m)=>e.join(",")+";"+m,parse=k=>{let [e,m]=k.split(";");return [e.split(",").map(Number),Number(m)]},add=(a,b)=>[a[0]+b[0],a[1]+b[1]],cm=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],A=(p,k,c)=>{let v=add(p.get(k)||[0,0],c);if(v[0]||v[1])p.set(k,v);else p.delete(k)},term=(e=Z(),m=0,c=[1,0])=>new Map([[key(e,m),c]]),sum=(...p)=>{let r=new Map;for(let a of p)for(let [k,c] of a)A(r,k,c);return r},scale=(p,c)=>new Map([...p].map(([k,v])=>[k,cm(v,c)]).filter(([k,v])=>v.some(Boolean))),mul=(p,q)=>{let r=new Map;for(let [k,c] of p)for(let [l,d] of q){let [e,m]=parse(k),[f,n]=parse(l),sg=1;for(let i=0;i<4;i++)if(m>>i&1)for(let j=0;j<i;j++)if(n>>j&1)sg=-sg;A(r,key(e.map((x,i)=>x+f[i]),m^n),cm(cm(c,d),[sg,0]))}return r},unit=(i,k=1)=>{let e=Z();e[i]=k;return term(e)},one=term(),z=[0,1,2].map(i=>unit(i)),zi=[0,1,2].map(i=>unit(i,-1)),a=[0,1,2].map(i=>unit(3+i)),ai=[0,1,2].map(i=>unit(3+i,-1)),b=z.map((x,i)=>mul(x,ai[i])),bi=zi.map((x,i)=>mul(x,a[i])),d=zi.map(x=>sum(x,scale(one,[-1,0]))),gamma=i=>term(Z(),1<<i);
 let Hm=gamma(3),Hp=gamma(3);for(let i=0;i<3;i++){Hm=sum(Hm,scale(mul(sum(bi[i],scale(b[i],[-1,0])),gamma(i)),[0,-1]));Hp=sum(Hp,scale(mul(sum(a[i],scale(ai[i],[-1,0])),gamma(i)),[0,-1]))}
 let j=[],raw=[];for(let i=0;i<3;i++){
  // 16 j, c=2. j=-J, link center converted to raw x.
  let v=scale(mul(sum(mul(a[i],bi[i]),scale(mul(b[i],ai[i]),[-1,0])),sum(one,z[i])),[0,-8]);raw.push(v);
  for(let k=0;k<3;k++)if(i!==k){let M=scale(mul(mul(sum(a[i],b[i]),sum(a[k],b[k])),mul(gamma(i),gamma(k))),[0,-4]);v=sum(v,mul(scale(d[k],[-1,0]),M))}
  j.push(v)
 }
 let div=v=>sum(...v.map((p,i)=>mul(scale(d[i],[-1,0]),p)));if(sum(div(j),scale(div(raw),[-1,0])).size)throw Error("improvement divergence");
 let dot=v=>v.map(p=>scale(sum(mul(Hm,p),scale(mul(p,Hp),[-1,0])),[0,1]));
 function jets(v){let c=new Map,js=Array.from({length:3},()=>new Map);for(let [k,x] of v){let [e,m]=parse(k),f=e.slice();f.fill(0,0,3);let l=key(f,m);A(c,l,x);for(let i=0;i<3;i++)A(js[i],l,cm(x,[-e[i],0]))}return [c,js]}
 let defects=v=>{let J=v.map(jets);return {constants:J.map(x=>x[0].size),antisym:[...Array(3)].flatMap((_,i)=>Array.from({length:3-i-1},(_,a)=>{let k=i+a+1;return sum(J[i][1][k],scale(J[k][1][i],[-1,0])).size}))}};
 let D=dot(j),before=defects(dot(raw)),after=defects(D);if(after.constants.some(Boolean)||after.antisym.some(Boolean))throw Error(JSON.stringify(after));
 // exact telescoping z^u-1=sum_i d_i L_i, then split L_i into constant and d_j pieces.
 function telescope(u){let out=[],pre=Z();for(let i=0;i<3;i++){let v=new Map;for(let k=0;k<Math.abs(u[i]);k++){let e=pre.slice();e[i]=u[i]>0?k+1:-k;A(v,key(e,0),[u[i]>0?-1:1,0])}out.push(v);pre[i]=u[i]}return out}
 const pairs=[[0,0],[0,1],[0,2],[1,1],[1,2],[2,2]],idx=(i,j)=>pairs.findIndex(([a,b])=>a===Math.min(i,j)&&b===Math.max(i,j)),f=pairs.map(()=>new Map);
 function put(i,j,v,c=1){f[idx(i,j)]=sum(f[idx(i,j)],scale(v,[c,0]))}
 // reconstruct twice D to avoid half-integers.
 let J=D.map(jets);
 for(let i=0;i<3;i++)for(let k=i;k<3;k++)put(i,k,J[i][1][k],i===k?1:2);
 for(let k=0;k<3;k++)for(let [s,c] of D[k]){
  let [e,m]=parse(s),u=e.slice(0,3),base=e.slice();base.fill(0,0,3);let fac=term(base,m,c);
  for(let i=0;i<3;i++)for(let [t,b] of telescope(u)[i]){
   let [v]=parse(t);for(let l=0;l<3;l++){let Q=mul(fac,scale(telescope(v.slice(0,3))[l],b));put(l,k,mul(d[i],Q));put(i,k,mul(d[l],Q));put(i,l,mul(d[k],Q),-1)}
  }
 }
 let reconstructed=[0,1,2].map(i=>sum(...[0,1,2].map(k=>scale(mul(d[k],f[idx(i,k)]),[i===k?2:1,0]))));
 for(let i=0;i<3;i++)if(sum(reconstructed[i],scale(D[i],[-2,0])).size)throw Error("stress reconstruction");
 // Energy continuity: e=(Hm+Hp)/2; test 16 dot e + div j=0 (since j=-J).
 let e=sum(Hm,Hp),ed=scale(sum(mul(Hm,e),scale(mul(e,Hp),[-1,0])),[0,8]);if(sum(ed,div(j)).size)throw Error("energy");
 return {before,after,rawCurrentTerms:raw.map(x=>x.size),improvedCurrentTerms:j.map(x=>x.size),dotCurrentTerms:D.map(x=>x.size),stressTerms:f.map(x=>x.size),maxExponent:Math.max(...f.flatMap(p=>[...p.keys()].flatMap(k=>parse(k)[0].map(Math.abs)))),exactStressIdentity:true,scope:"Free naive Dirac c=2 m=1, exact Gaussian integer Laurent-Clifford algebra. Spin divergence improvement preserves energy continuity and permits explicit symmetric staggered momentum stress via source module. Physical current j is 1/16 stored; stress f is 1/32 stored. No chiral/doubling repair, interacting gauge stress or universal gravitational coupling."}
};
console.log(JSON.stringify(calc(),null,2));
