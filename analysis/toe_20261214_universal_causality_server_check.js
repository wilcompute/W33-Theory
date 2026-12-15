// Independent server controls; run with node. No dependencies.
const mod=(x,p)=>((x%p)+p)%p;
const vecs=(p,d)=>Array.from({length:p**d},(_,j)=>Array.from({length:d},(_,i)=>Math.floor(j/p**i)%p));
const dot=(x,y)=>x.reduce((s,a,i)=>s+a*y[i],0);
const add=(x,y,p)=>x.map((a,i)=>mod(a+y[i],p));
const scale=(x,k,p)=>x.map(a=>mod(a*k,p));
const inv=(a,p)=>{for(let i=1;i<p;i++)if(mod(a*i,p)===1)return i;throw Error('inverse');};
const assert=(v,m)=>{if(!v)throw Error(m);};
const omega=(x,y)=>{let s=0;for(let i=0;i<x.length;i+=2)s+=x[i]*y[i+1]-x[i+1]*y[i];return s;};
const zero=x=>x.every(a=>a===0);
const unit=(d,i)=>Array.from({length:d},(_,j)=>+(i===j));
const det2=(x,y)=>x[0]*y[1]-x[1]*y[0];
function form(h,g,x,y){
  const v=h.slice(2),w=g.slice(2),u=x.slice(2),t=y.slice(2);
  return det2(h,g)*omega(u,t)-det2(h,x)*omega(w,t)+det2(h,y)*omega(w,u)
       +det2(g,x)*omega(v,t)-det2(g,y)*omega(v,u)+det2(x,y)*omega(v,w);
}
function directCount(p,n){
  const d=2*n+2,V=vecs(p,d),E=Array.from({length:d},(_,i)=>unit(d,i));
  const kernel=(h,g)=>{
    const B=E.map(x=>E.map(y=>mod(form(h,g,x,y),p)));
    let k=0;
    for(const x of V)if(B.every(row=>mod(dot(row,x),p)===0))k++;
    return k;
  };
  const count=h=>V.reduce((s,g)=>s+kernel(h,g),0);
  const sum=[count(V[0]),count(E[0]),count(E[2])];
  assert(count(add(E[0],E[2],p))===sum[1],'mixed holonomy');
  assert(count(add(E[2],E[3],p))===sum[2],'vector holonomy');
  const total=sum[0]+(p*p-1)*p**(2*n)*sum[1]+(p**(2*n)-1)*sum[2];
  assert(total===(n===1?82161:23503689),'T3 count');
  return {p,n,sum,total,method:'direct kernel enumeration, five holonomies'};
}
let seed=9137;
function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function modular(p,n){
  const d=2*n,V=vecs(p,d),N=p**d;
  const label=(v,a)=>{
    const non=!zero(v),l=V[rand(N)],t=rand(p),z=rand(p);
    return {v,a,l:a?Array(d).fill(0):l,t:a?t:mod(dot(l,v),p),z:non?0:a?mod(t*inv(a,p),p):z};
  };
  function ordinary(x,y,shift){
    if(mod(omega(x.v,y.v),p))return null;
    if(!x.a)return mod(dot(x.l,y.v),p);
    if(zero(x.v))return zero(y.v)?mod(x.a*(y.z+shift),p):null;
    const j=x.v.findIndex(v=>v!==0),s=mod(y.v[j]*inv(x.v[j],p),p);
    if(!zero(add(y.v,scale(x.v,-s,p),p)))return null;
    return mod(x.t*s+x.a*(y.z+shift),p);
  }
  function twisted(x,y){
    if(x.a){
      if(!zero(add(scale(y.v,x.a,p),scale(x.v,-y.a,p),p)))return null;
      return mod(x.t*y.a*inv(x.a,p),p);
    }
    if(!zero(x.v)&&(y.a||mod(omega(x.v,y.v),p)))return null;
    return mod(dot(x.l,y.v)+x.z*y.a,p);
  }
  let passed=0,nonzero=0;
  for(let i=0;i<300;i++){
    const x=label(V[rand(N)],rand(p));let y=label(V[rand(N)],rand(p));
    if(i%3===0){const s=rand(p);y=label(scale(x.v,s,p),mod(x.a*s,p));}
    if(i%7===0)y=label(V[0],0);
    const counts=Array(p).fill(0);
    for(const u of V){
      const a=ordinary(x,y,omega(u,y.v)),b=ordinary(y,x,-omega(u,x.v));
      if(a!==null&&b!==null)counts[mod(-a-b,p)]++;
    }
    const a=twisted(x,y),b=twisted(y,x),want=Array(p).fill(0);
    if(a!==null&&b!==null){want[mod(-a-b,p)]=N;nonzero++;}
    const diff=counts.map((v,j)=>v-want[j]);
    assert(diff.every(v=>v===diff[0]),'cyclotomic conjugation sum');
    passed++;
  }
  return {p,n,passed,nonzero};
}
function bfs(){
  const p=3,r=3,m=4,vs=[...Array.from({length:r},(_,i)=>unit(r,i)),[2,2,2]];
  const wedge=(v,w)=>[v[0]*w[1]-v[1]*w[0],v[0]*w[2]-v[2]*w[0],v[1]*w[2]-v[2]*w[1]].map(x=>mod(x,p));
  const gens=[];
  for(let i=0;i<m;i++)for(let j=i+1;j<m;j++){
    const b=Array(m*r).fill(0),v=wedge(vs[i],vs[j]);
    for(let k=0;k<r;k++){b[i*r+k]=v[k];b[j*r+k]=mod(-v[k],p);}gens.push(b);
  }
  const origin=Array(m*r).fill(0),queue=[origin],seen=new Set([origin.join('')]);
  for(let i=0;i<queue.length;i++)for(const g of gens){
    const x=add(queue[i],g,p),s=x.join('');if(!seen.has(s)){seen.add(s);queue.push(x);}
  }
  const gauge=vecs(p,r).map(w=>vs.flatMap(v=>wedge(w,v)));
  const reps=new Set(queue.map(v=>gauge.map(g=>add(v,g,p).join('')).sort()[0]));
  assert(queue.length===243&&reps.size===9,'BFS');
  return {raw:queue.length,gauge_reduced:reps.size};
}
function coordinatePullback(){
  let error=0;
  for(let i=0;i<100;i++){
    const a=.1+rand(800)/1000,b=(rand(200)-100)/40,c=(rand(200)-100)/40;
    const M=[[a,b,c],[2-a,-b,-c]].map(([a,b,c])=>[[1/a,-b/a,-c/a],[-b/a,a+b*b/a,b*c/a],[-c/a,b*c/a,a+c*c/a]]);
    const avg=f=>(f(M[0])+f(M[1]))/2;
    const h=1/avg(x=>1/x[0][0]),B=[1,2].map(j=>avg(x=>x[j][0]/x[0][0]));
    const eff=[[h,h*B[0],h*B[1]],[h*B[0],0,0],[h*B[1],0,0]];
    for(let j=1;j<3;j++)for(let k=1;k<3;k++)eff[j][k]=avg(x=>x[j][k]-x[j][0]*x[0][k]/x[0][0])+h*B[j-1]*B[k-1];
    error=Math.max(error,...eff.flatMap((row,j)=>row.map((x,k)=>Math.abs(x-+(j===k)))));
  }
  assert(error<1e-10,'coordinate pullback');
  return {trials:100,max_error:error};
}
const results={modular:[modular(3,2),modular(5,1)],fourform:[directCount(3,1),directCount(3,2)],braid_bfs:bfs(),coordinate_pullback:coordinatePullback()};
if(typeof process!=='undefined')console.log(JSON.stringify(results,null,2));
