"use strict";
const calc=function calc(filt){
 let rows=[];const pairs=[[0,0],[0,1],[0,2],[1,1],[1,2],[2,2]],axes=[0,1,2],Z=[0,0,0],unit=(i,n)=>Z.map((_,j)=>i===j?n:0),plus=(a,b)=>a.map((v,i)=>v+b[i]),pts=L=>Array.from({length:L[0]*L[1]*L[2]},(_,i)=>[Math.floor(i/(L[1]*L[2])),Math.floor(i/L[2])%L[1],i%L[2]]),ix=(x,L)=>x.reduce((a,b,i)=>a*L[i]+(b%L[i]+L[i])%L[i],0);
 for(let p of [3,5]){let mod=x=>(x%p+p)%p,inv=x=>{x=mod(x);for(let i=1;i<p;i++)if(mod(x*i)===1)return i;throw Error('inv')};
 function rref(A){A=A.map(r=>r.map(mod));let n=0,pv=[];for(let j=0;j<A[0].length&&n<A.length;j++){let i=A.findIndex((r,k)=>k>=n&&r[j]);if(i<0)continue;[A[i],A[n]]=[A[n],A[i]];let c=inv(A[n][j]);for(let k=j;k<A[n].length;k++)A[n][k]=mod(A[n][k]*c);for(let i=0;i<A.length;i++)if(i!==n&&A[i][j]){let c=A[i][j];for(let k=j;k<A[i].length;k++)A[i][k]=mod(A[i][k]-c*A[n][k])}pv.push(j);n++}return [A,pv]}
 let tr=A=>A[0].map((_,i)=>A.map(r=>r[i])),rank=A=>rref(A)[1].length,nul=A=>{let [R,pv]=rref(A),f=A[0].map((_,i)=>i).filter(i=>!pv.includes(i));return f.map(j=>A[0].map((_,i)=>i===j?1:pv.includes(i)?mod(-R[pv.indexOf(i)][j]):0))};
 function operators(L,sc){let P=pts(L),V=P.length,G=Array.from({length:6*V},()=>Array(3*V).fill(0)),C=Array.from({length:V},()=>Array(6*V).fill(0));
  for(let x of P){let v=ix(x,L);for(let a=0;a<6;a++){let [i,j]=pairs[a],r=G[6*v+a];for(let [ii,jj] of [[i,j],[j,i]]){let u=ix(plus(x,unit(ii,1)),L);r[3*u+jj]+=sc[ii];r[3*v+jj]-=sc[ii]}
   let c=C[v];if(i===j){for(let k of axes)if(k!==i){let y=plus(x,unit(i,-1));for(let s of [-1,0,1])c[6*ix(plus(y,unit(k,s)),L)+a]+=(s===0?2:-1)*sc[k]**2}}
   else{for(let u of [0,-1])for(let w of [0,-1])c[6*ix(plus(plus(x,unit(i,u)),unit(j,w)),L)+a]+=2*sc[i]*sc[j]*(u===w?1:-1)}
  }}return {G,C}}
 function up(v,L,F,filter,n){let out=Array(n*F[0]*F[1]*F[2]).fill(0);for(let x of pts(L)){let u=ix(x,L),y=[2*x[0],x[1],x[2]];for(let i=0;i<n;i++)for(let j=0;j<n;j++)for(let [k,c] of filter[i][j]){let z=ix(y.map((a,l)=>a-k[l]),F);out[n*z+i]=mod(out[n*z+i]+c*inv(8)*v[n*u+j])}}return out}
 for(let L of (p===3?[2,4]:[4])){let coarse=[L,L,L],fine=[2*L,L,L],c=operators(coarse,[inv(2),1,1]),f=operators(fine,[1,1,1]),Gc=tr(c.G),Gf=tr(f.G),H=nul(c.C),rGc=rank(Gc),rGf=rank(Gf);let mapped=H.map(v=>up(v,coarse,fine,filt.H,6));
  for(let v of mapped)for(let r of f.C){let s=mod(r.reduce((a,x,i)=>a+x*v[i],0));if(s)throw Error("C")}

  let k=H.length-rGc,[R,pv]=rref(Gf),free=R[0].map((_,i)=>i).filter(i=>!pv.includes(i));let red=v=>{let a=v.slice();for(let i=0;i<pv.length;i++){let s=a[pv[i]];if(s)for(let j of free)a[j]=mod(a[j]-s*R[i][j])}return free.map(j=>a[j])};
  let base=mapped.map(red),initial=rank(base),best=initial,winner=null,tries=0,seed=20261202;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>12)%n};
  // Coarse invariants from forward double curl, fine kernel generators from commuting C-column syzygies.
  let V=L**3,Vf=2*V,P=pts(coarse),PF=pts(fine),mats=[];
  let Cs=Array.from({length:6},(_,i)=>PF.map(x=>f.C[ix(x,fine)][i])); // column at origin, indexed output site
  let ccol=Array.from({length:6},(_,i)=>Cs[i].map((v,j)=>[PF[j],v]).filter(x=>mod(x[1])));
  const der=(v,x,a,b,comp)=>mod(v[6*ix(plus(plus(x,unit(a,1)),unit(b,1)),coarse)+comp]-v[6*ix(plus(x,unit(a,1)),coarse)+comp]-v[6*ix(plus(x,unit(b,1)),coarse)+comp]+v[6*ix(x,coarse)+comp]);
  let invariants=[[0,1],[0,2],[1,2]].map(([a,b])=>H.map(v=>P.map(x=>{let i=pairs.findIndex(([i,j])=>i===a&&j===a),j=pairs.findIndex(([i,j])=>i===b&&j===b),t=pairs.findIndex(([i,j])=>i===a&&j===b),sa=a===0?inv(2):1,sb=b===0?inv(2):1;return mod(sb*sb*der(v,x,b,b,i)+sa*sa*der(v,x,a,a,j)-2*sa*sb*der(v,x,a,b,t))})));
  let choices=[];for(let a=0;a<6;a++)for(let b=a+1;b<6;b++)for(let e=0;e<3;e++)choices.push([a,b,e]);
  function correction(a,b,e){return invariants[e].map(v=>{let w=Array(6*Vf).fill(0);for(let j=0;j<V;j++)if(v[j]){let x=P[j],y=[2*x[0],x[1],x[2]];for(let [s,c] of ccol[b]){let z=ix(plus(y,s),fine);w[6*z+a]=mod(w[6*z+a]+v[j]*c)}for(let [s,c] of ccol[a]){let z=ix(plus(y,s),fine);w[6*z+b]=mod(w[6*z+b]-v[j]*c)}}return red(w)})}
  let cache=new Map;for(let t=0;t<24;t++){let W=base.map(r=>r.slice()),terms=[];for(let u=0;u<5;u++){let id=rand(choices.length),c0=1+rand(p-1);if(!cache.has(id))cache.set(id,correction(...choices[id]));let A=cache.get(id);terms.push([choices[id],c0]);for(let i=0;i<W.length;i++)for(let j=0;j<W[i].length;j++)W[i][j]=mod(W[i][j]+c0*A[i][j])}let r=rank(W);tries++;if(r>best){best=r;winner=terms}if(best===k)break}
  rows.push({p,L,k,initial,best,tries,winner})
 }
 }
 return {rows,scope:"Local correction search via fine scalar-constraint column syzygies times coarse invariant double curls, exact quotient rank. Finite size only, not a universal map."}
}
const filt={"gaugeIdentity":true,"curvatureIdentity":true,"denominator":8,"H":[[[[[-1,0,0],8]],[],[],[[[1,-1,1],1],[[1,-1,0],-2],[[1,-1,-1],1]],[[[1,0,0],-2],[[1,0,-1],2],[[1,-1,0],2],[[1,-1,-1],-2]],[[[1,1,-1],1],[[1,0,-1],-2],[[1,-1,-1],1]]],[[],[[[0,0,0],4],[[-1,0,0],4]],[],[],[],[]],[[],[],[[[0,0,0],4],[[-1,0,0],4]],[],[],[]],[[],[],[],[[[1,0,0],2],[[0,0,0],6],[[-1,0,0],2],[[0,0,1],-1],[[0,0,-1],-1]],[[[0,1,0],2],[[0,1,-1],-2],[[0,0,0],-2],[[0,0,-1],2]],[[[0,2,-1],-1],[[0,1,-1],2],[[0,0,-1],-1]]],[[],[],[],[],[[[1,0,0],2],[[0,0,0],4],[[-1,0,0],2]],[]],[[],[],[],[[[0,-1,2],-1],[[0,-1,1],2],[[0,-1,0],-1]],[[[0,0,1],2],[[0,0,0],-2],[[0,-1,1],-2],[[0,-1,0],2]],[[[1,0,0],2],[[0,0,0],6],[[-1,0,0],2],[[0,1,0],-1],[[0,-1,0],-1]]]],"X":[[[[[0,0,0],4],[[-1,0,0],4]],[],[]],[[],[[[1,0,0],2],[[0,0,0],4],[[-1,0,0],2]],[]],[[],[],[[[1,0,0],2],[[0,0,0],4],[[-1,0,0],2]]]],"scope":"Exact integer half-phase Laurent proof, converted to integer-power raw filters. Coarse spacing doubled only along x, gradient and scalar curvature use physical anisotropic derivatives. Not full local canonical map."};
console.log(JSON.stringify(calc(filt),null,2));
