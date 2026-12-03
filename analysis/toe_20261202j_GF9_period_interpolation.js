"use strict";
const calc=function calc(st){
 const p=3,m=x=>(x%3+3)%3,add=(a,b)=>m(a%3+b%3)+3*m((a/3|0)+(b/3|0)),neg=a=>m(-(a%3))+3*m(-(a/3|0)),mul=(a,b)=>m((a%3)*(b%3)-(a/3|0)*(b/3|0))+3*m((a%3)*(b/3|0)+(a/3|0)*(b%3)),pow=(a,n)=>{let r=1;for(n=(n%8+8)%8;n--; )r=mul(r,a);return r},inv=a=>{if(!a)throw Error("zero inverse");return pow(a,7)},sum=a=>a.reduce(add,0),mm=(a,b)=>a.map(r=>b[0].map((_,j)=>sum(r.map((x,i)=>mul(x,b[i][j]))))),tr=a=>a[0].map((_,i)=>a.map(r=>r[i])),sc=(a,c)=>a.map(r=>r.map(v=>mul(v,c))),plus=(a,b)=>a.map((r,i)=>r.map((x,j)=>add(x,b[i][j]))),eye=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
 const pairs=[[0,0],[0,1],[0,2],[1,1],[1,2],[2,2]];
 function rr(a){a=a.map(r=>r.slice());let n=0,pv=[];for(let j=0;j<a[0].length;j++){let i=a.findIndex((r,k)=>k>=n&&r[j]);if(i<0)continue;[a[n],a[i]]=[a[i],a[n]];a[n]=a[n].map(x=>mul(x,inv(a[n][j])));for(let k=0;k<a.length;k++)if(k!==n){let c=neg(a[k][j]);a[k]=a[k].map((x,l)=>add(x,mul(c,a[n][l])))}pv.push(j);n++;if(n===a.length)break}return [a,pv]}
 function nul(a){let [r,pv]=rr(a),free=a[0].map((_,i)=>i).filter(i=>!pv.includes(i));return tr(free.map(i=>a[0].map((_,j)=>j===i?1:pv.includes(j)?neg(r[pv.indexOf(j)][i]):0)))}
 const select=(a,pv)=>a.map(r=>pv.map(j=>r[j])),rank=a=>rr(a)[1].length;
 const evals=(s,z)=>s.reduce((r,[k,a])=>plus(r,sc(a.map(row=>row.map(m)),k.reduce((v,t,i)=>mul(v,pow(z[i],t)),1))),s[0][1].map(r=>r.map(()=>0)));
 function cur(w){
  let q=w.map(x=>mul(add(x,neg(inv(x))),inv(3))),[x,y,z]=q,J=[[0,neg(z),y],[z,0,neg(x)],[neg(y),x,0]],U=pairs.map(([i,j])=>inv(mul(w[i],w[j]))),V=U.map(x=>mul(x,inv(w.reduce(mul,1)))),gram=pairs.map(([i,j])=>i===j?1:2);
  let E=[],B=[];
  for(let [i,j] of pairs){let h=Array.from({length:3},(_,a)=>Array.from({length:3},(_,b)=>+(a===i&&b===j||a===j&&b===i)));let e=mm(mm(J,h),tr(J)),v=mm(J,h),l=sc(plus(v,tr(v)),mul(3,2));E.push(pairs.map(([a,b])=>e[a][b]));B.push(pairs.map(([a,b])=>l[a][b]))}
  E=tr(E).map((r,i)=>r.map((v,j)=>mul(v,mul(2,mul(inv(U[i]),mul(gram[i],U[j]))))));
  B=tr(B).map((r,i)=>r.map((v,j)=>mul(v,mul(inv(V[i]),mul(gram[i],mul(U[j],inv(gram[j])))))));
  return [E,B]
 }
 let primitive=Array.from({length:8},(_,i)=>i+1).find(x=>pow(x,4)!==1);if(!primitive)throw Error("primitive");
 let modes=[];for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let c=0;c<4;c++){let k=[a,b,c],w=k.map(i=>pow(primitive,i)),wm=w.map(inv),z=w.map(x=>mul(x,x)),zm=z.map(inv),G=evals(st.G,z),Gm=evals(st.G,zm),C=evals(st.C,z),Cm=evals(st.C,zm),K=evals(st.K,z),A=evals(st.A,z),[E,B]=cur(w),[Em,Bm]=cur(wm);
  if(mm(E,G).flat().some(Boolean)||mm(B,tr(Cm)).flat().some(Boolean))throw Error("curvature sign");
  let H=nul(C),Hm=nul(Cm),P=nul(tr(Gm)),Pm=nul(tr(G)),hp=rr(mm(tr(Pm),H))[1],hmp=rr(mm(tr(P),Hm))[1],pp=rr(mm(tr(Hm),P))[1],pmp=rr(mm(tr(H),Pm))[1];H=select(H,hp);Hm=select(Hm,hmp);P=select(P,pp);Pm=select(Pm,pmp);
  modes.push({k,z,K:mm(mm(tr(Hm),K),H),A:mm(mm(tr(Pm),A),P),E:mm(E,H),Em:mm(Em,Hm),B:mm(B,P),Bm:mm(Bm,Pm),n:hp.length})
 }
 let seed=20261202;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
 function evalRank(label,coeff,shifts){let n=0,failed=[];for(let mo of modes){let D=Array.from({length:6},()=>Array(6).fill(0));for(let [i,j,c,s] of coeff){let v=s.reduce((u,x,l)=>mul(u,pow(mo.z[l],x)),c);D[i][j]=add(D[i][j],v);if(i!==j||s.some(Boolean)){let w=s.reduce((u,x,l)=>mul(u,pow(mo.z[l],-x)),c);D[j][i]=add(D[j][i],w)}}let a=label==="K"?mo.Em:mo.Bm,b=label==="K"?mo.E:mo.B,r=rank(plus(mo[label],mm(mm(tr(a),D),b)));n+=r;if(r!==(label==="K"&&mo.n===6?0:mo.n))failed.push(mo.k)}return [n,failed]}

 let result={};let frob=x=>pow(x,3);
 for(let label of ["K","A"]){
  let values=new Map,attempts=0,minrank=6;
  for(let mo of modes){
   let id=mo.k.join(","),ki=mo.k.map(x=>(4-x)%4).join(",");if(values.has(id))continue;
   let a=label==="K"?mo.Em:mo.Bm,b=label==="K"?mo.E:mo.B,target=label==="K"&&mo.n===6?0:mo.n,D;
   if(mo.n!==6)minrank=Math.min(minrank,rank(a),rank(b));
   for(let t=0;t<500;t++){D=Array.from({length:6},()=>Array(6).fill(0));for(let i=0;i<6;i++)for(let j=i;j<6;j++){let c=rnd(i===j||id===ki?3:9);D[i][j]=c;D[j][i]=frob(c)}
    attempts++;if(rank(plus(mo[label],mm(mm(tr(a),D),b)))===target)break;
    if(t===499)throw Error("no repair "+label+id)
   }
   values.set(id,D);values.set(ki,tr(D))
  }
  let coeff=[];for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++){let s=[i,j,k],D=Array.from({length:6},()=>Array(6).fill(0));for(let mo of modes){let c=s.reduce((v,t,i)=>mul(v,pow(mo.z[i],-t)),1);D=plus(D,sc(values.get(mo.k.join(",")),c))}
   // 64=1 mod3; inverse normalization is unity.
   if(D.flat().some(x=>x>=3))throw Error("not F3");if(D.flat().some(Boolean))coeff.push([s,D])
  }
  let rankSum=0;for(let mo of modes){let D=evals(coeff,mo.z);if(JSON.stringify(D)!==JSON.stringify(values.get(mo.k.join(","))))throw Error("FFT");
   let a=label==="K"?mo.Em:mo.Bm,b=label==="K"?mo.E:mo.B;rankSum+=rank(plus(mo[label],mm(mm(tr(a),D),b)))}
  result[label]={rankSum,attempts,min_nonzero_curvature_rank:minrank,offsets:coeff.length,coeff}
 }
 return {modes:modes.length,result,scope:"Exact full fixed-period F3 Hermitian Laurent correction via GF9 Fourier interpolation. Period dependent range, no uniform finite-range or positive full Hessian claim."}
}
const st={"G":[[[0,0,0],[[-2,0,0],[-1,-1,0],[-1,0,-1],[0,-2,0],[0,-1,-1],[0,0,-2]]],[[0,0,1],[[0,0,0],[0,0,0],[1,0,0],[0,0,0],[0,1,0],[0,0,2]]],[[0,1,0],[[0,0,0],[1,0,0],[0,0,0],[0,2,0],[0,0,1],[0,0,0]]],[[1,0,0],[[2,0,0],[0,1,0],[0,0,1],[0,0,0],[0,0,0],[0,0,0]]]],"C":[[[0,0,0],[[0,2,2,0,2,0]]],[[0,0,-1],[[0,0,-2,0,-2,4]]],[[0,1,-1],[[0,0,0,0,0,-1]]],[[0,-1,0],[[0,-2,0,4,-2,0]]],[[0,-1,1],[[0,0,0,-1,0,0]]],[[0,-1,-1],[[0,0,0,-1,2,-1]]],[[1,0,-1],[[0,0,0,0,0,-1]]],[[1,-1,0],[[0,0,0,-1,0,0]]],[[-1,0,0],[[4,-2,-2,0,0,0]]],[[-1,0,1],[[-1,0,0,0,0,0]]],[[-1,0,-1],[[-1,0,2,0,0,-1]]],[[-1,1,0],[[-1,0,0,0,0,0]]],[[-1,-1,0],[[-1,2,0,-1,0,0]]]],"A":[[[0,0,0],[[1,0,0,0,0,0],[0,1,0,0,0,0],[0,0,1,0,0,0],[0,0,0,1,0,0],[0,0,0,0,1,0],[0,0,0,0,0,1]]],[[0,1,-1],[[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,-1],[0,0,0,0,0,0],[0,0,0,0,0,0]]],[[0,-1,1],[[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,-1,0,0]]],[[1,0,-1],[[0,0,0,0,0,-1],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0]]],[[1,-1,0],[[0,0,0,-1,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0]]],[[-1,0,1],[[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[-1,0,0,0,0,0]]],[[-1,1,0],[[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[-1,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0]]]],"K":[[[0,0,0],[[0,0,0,0,0,0],[0,4,-2,0,-2,0],[0,-2,4,0,-2,0],[0,0,0,0,0,0],[0,-2,-2,0,4,0],[0,0,0,0,0,0]]],[[0,0,1],[[0,0,0,0,0,0],[0,-2,0,0,0,0],[0,2,0,0,0,0],[0,0,0,0,0,0],[0,2,0,0,0,0],[0,-2,0,0,0,0]]],[[0,0,-1],[[0,0,0,0,0,0],[0,-2,2,0,2,-2],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0]]],[[0,1,0],[[0,0,0,0,0,0],[0,0,2,0,0,0],[0,0,-2,0,0,0],[0,0,-2,0,0,0],[0,0,2,0,0,0],[0,0,0,0,0,0]]],[[0,1,-1],[[0,0,0,0,0,0],[0,0,-2,0,0,2],[0,0,0,0,0,0],[0,0,2,0,0,-2],[0,0,0,0,0,0],[0,0,0,0,0,0]]],[[0,-1,0],[[0,0,0,0,0,0],[0,0,0,0,0,0],[0,2,-2,-2,2,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0]]],[[0,-1,1],[[0,0,0,0,0,0],[0,0,0,0,0,0],[0,-2,0,2,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,2,0,-2,0,0]]],[[1,0,0],[[0,0,0,0,-2,0],[0,0,0,0,2,0],[0,0,0,0,2,0],[0,0,0,0,0,0],[0,0,0,0,-2,0],[0,0,0,0,0,0]]],[[1,0,-1],[[0,0,0,0,2,-2],[0,0,0,0,-2,2],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0]]],[[1,1,-1],[[0,0,0,0,0,1],[0,0,0,0,0,-2],[0,0,0,0,0,0],[0,0,0,0,0,1],[0,0,0,0,0,0],[0,0,0,0,0,0]]],[[1,-1,0],[[0,0,0,-2,2,0],[0,0,0,0,0,0],[0,0,0,2,-2,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0]]],[[1,-1,1],[[0,0,0,1,0,0],[0,0,0,0,0,0],[0,0,0,-2,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,1,0,0]]],[[1,-1,-1],[[0,0,0,1,-2,1],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0]]],[[-1,0,0],[[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[-2,2,2,0,-2,0],[0,0,0,0,0,0]]],[[-1,0,1],[[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[2,-2,0,0,0,0],[-2,2,0,0,0,0]]],[[-1,1,0],[[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[-2,0,2,0,0,0],[2,0,-2,0,0,0],[0,0,0,0,0,0]]],[[-1,1,1],[[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[1,0,0,0,0,0],[-2,0,0,0,0,0],[1,0,0,0,0,0]]],[[-1,1,-1],[[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[1,0,-2,0,0,1],[0,0,0,0,0,0],[0,0,0,0,0,0]]],[[-1,-1,1],[[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[1,-2,0,1,0,0]]]]};
console.log(JSON.stringify(calc(st),null,2));
