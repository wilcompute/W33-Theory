// Independent finite-field and integer certificates.
const assert=(x,m)=>{if(!x)throw Error(m)},mod=x=>(x%3+3)%3;
const vec=d=>Array.from({length:3**d},(_,i)=>Array.from({length:d},(_,j)=>Math.floor(i/3**j)%3));
function path(s){
 const v=s.slice(),d=v.length;let count=0;
 const h=i=>mod((v[i+1]||0)-(v[i-1]||0));
 const set=(i,x)=>{if(v[i]===x)return;assert(h(i),'enabled');v[i]=mod(v[i]+mod((x-v[i])*h(i))*h(i));assert(v[i]===x,'step');count++};
 let j=v.findIndex((_,i)=>h(i));assert(j>=0,'frozen');
 for(let i=j;i>0;i--)set(i,(v[i-2]||0)===0?1:0);
 for(let i=0;i<d;i++)set(i,(v[i+2]||0)===1?2:1);
 for(let i=d-1;i>0;i--)set(i,0);
 assert(v[0]&&!v.slice(1).some(Boolean)&&count<=3*d-2,'path');
 return count;
}
function exchange(){
 const out=[];
 for(const n of [2,3,4,5]){
  const d=2*n;let max=0;for(const v of vec(d))if(v.some(Boolean))max=Math.max(max,path(v));
  out.push({n,count:3**d-1,max,lower:2*(3**(d-1)-3**(n-1))/(3**d-1)/(6*d-3)**2});
 }
 return out;
}
function optics(g){
 const N=g.incidence_lines.map(s=>Array.from({length:27},(_,j)=>+s.includes(j)));
 const B=N.map(a=>N.map(b=>a.reduce((s,x,j)=>s+x*b[j],0)));
 const D=B.map(r=>r.map(x=>3*x-1)); // 18 C, since 15P0=J/3
 for(let i=0;i<45;i++)for(let j=0;j<45;j++)assert(D[i].reduce((s,x,k)=>s+x*D[k][j],0)===18*D[i][j],'projector');
 for(let i=0;i<45;i++)assert(D[i].reduce((s,x)=>s+x,0)===0,'uniform');
 assert(D.reduce((s,r,i)=>s+r[i],0)===360,'rank20');
 const cubic=[];for(const a of [0,1,2])for(const b of [0,1,2])for(const x of [0,1,2])for(const z of [0,1,2])for(const y of [0,1,2])for(const w of [0,1,2]){
  const t=mod(a*b);assert(mod(t*x*y+t*z*w)===mod(a*b*(x*y+z*w)),'quartic');cubic.push(t);
 }
 return {projector_checks:2025,rank:20,quartic_basis_checks:cubic.length,incidence_edges:N.flat().reduce((a,b)=>a+b,0)};
}
function heat(){
 const out=[];
 for(const xi of [0,1/12,1/6,1/4]){
  const t=.00125;let sum=0;
  for(let l=0;l<1000;l++)sum+=(l+1)*(l+2)*(2*l+3)/6*Math.exp(-t*(l*(l+3)+12*xi));
  const a1=2-12*xi,a2=a1*a1/2-1/15;
  assert(Math.abs((6*t*t*sum-1-a1*t)/t**2-a2)<.002,'a2');
  out.push({xi,a1,a2,a2_numeric:(6*t*t*sum-1-a1*t)/t**2});
 }return out;
}
function bundle(){
 function amb(k){let q=0,n=1;for(const x of k){if(x===-1)return [0,0,0,0,0];if(x<0){q++;n*=(-x-1)}else n*=x+1}return Array.from({length:5},(_,i)=>i===q?n:0)}
 const V=new Map();for(let a=-5;a<=5;a++)for(let b=-5;b<=5;b++)for(let c=-5;c<=5;c++)for(let d=-5;d<=5;d++){const k=[a,b,c,d],u=amb(k),v=amb(k.map(x=>x-2));if(u.some((x,i)=>x&&v[i]))continue;const h=u.slice(0,4).map((x,i)=>x+v[i+1]);if(!h[0]&&!h[3]&&h[1]>0&&h[1]<=24)V.set(k.join(),{k,h});}
 // Canonical unordered multisets using sorted numeric enumeration indices.
 const A=[...V.values()],idx=new Map(A.map((v,i)=>[v.k.join(),i]));let triples=0,hit=0;
 for(let i=0;i<A.length;i++)for(let j=i;j<A.length;j++){const u=A[i],v=A[j],l=idx.get(u.k.map((x,k)=>-x-v.k[k]).join());if(l===undefined||l<j)continue;triples++;if([u,v,A[l]].reduce((s,x)=>s+x.h[2]-x.h[1],0)===-6)hit++;}
 assert(V.size===1200&&triples===16912&&hit===0,'bundle census');return {vectors:V.size,triples,index_minus_six:hit};
}
function main(g){return {exchange:exchange(),optics:optics(g),heat:heat(),bundle:bundle()};}

const g=JSON.parse(require('fs').readFileSync(__dirname+'/toe_20261214_schlafli_independent_results.json','utf8')).geometry;
console.log(JSON.stringify(main(g),null,2));
