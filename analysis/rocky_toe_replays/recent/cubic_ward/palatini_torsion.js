// Node.js, exact integer numerators with common denominator 1+t_num^2 (t_num=1, t_den=m).
const add=(a,b)=>a.map((x,i)=>x+b[i]), neg=a=>a.map(x=>-x), sub=(a,b)=>add(a,neg(b)), mul=(s,a)=>a.map(x=>s*x), dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n);
const msub=(A,B)=>A.map((a,i)=>sub(a,B[i])), madd=(A,B)=>A.map((a,i)=>add(a,B[i]));
const mmul=(A,B)=>A.map(a=>a.map((_,j)=>a.reduce((z,x,k)=>z+x*B[k][j],0n)));
const mv=(A,b)=>A.map(a=>dot(a,b));
const mscale=(s,A)=>A.map(a=>mul(s,a));
const check=(x,msg)=>{if(!x)throw Error(msg)};
const O=[0n,0n,0n,0n], ex=[1n,0n,0n,0n], ey=[0n,1n,0n,0n], ez=[0n,0n,1n,0n], ew=[0n,0n,0n,1n];
const x=[O,ey,add(ey,ex),add(add(ey,ex),ez),add(add(add(ey,ex),ez),ew)];
const E=(i,j)=>sub(x[j],x[i]);
const out=[];
for(const m of [1n,2n,10n,100n]){
 const D=m*m+1n, C=m*m-1n,S=2n*m;
 const R=[[C,-S,0n,0n],[S,C,0n,0n],[0n,0n,D,0n],[0n,0n,0n,D]],I=ex.map((_,i)=>ex.map((_,j)=>i===j?D:0n));
 const U=(i,j)=>i===0&&j>=2?R:I;
 const F=(i,j,k)=>msub(mmul(U(i,j),U(j,k)),mscale(D,U(i,k)));
 const T=(i,j,k)=>add(mul(D,sub(E(i,j),E(i,k))),mv(U(i,j),E(j,k)));
 let triangles=0,tetra=0;
 for(let a=0;a<5;a++)for(let b=a+1;b<5;b++)for(let c=b+1;c<5;c++){
  check(T(a,b,c).every(v=>v===0n),"torsion failed");triangles++;
  for(let d=c+1;d<5;d++){
   const bianchi=msub(madd(msub(mmul(U(a,b),F(b,c,d)),mscale(D,F(a,c,d))),mscale(D,F(a,b,d))),mmul(F(a,b,c),U(c,d)));
   check(bianchi.flat().every(v=>v===0n),"Bianchi failed");
   const lhs=sub(add(sub(mv(U(a,b),T(b,c,d)),mul(D,T(a,c,d))),mul(D,T(a,b,d))),mul(D,T(a,b,c)));
   check(sub(lhs,mv(F(a,b,c),E(c,d))).every(v=>v===0n),"torsion Bianchi failed");tetra++;
  }
 }
 const longitudinal=dot(E(1,2),mv(F(0,1,2),ey));
 check(longitudinal===S*D,"longitudinal translation witness");
 out.push({t:"1/"+m.toString(),triangles,tetra,projectedResidual:S.toString()+"/"+D.toString()});
}
console.log(JSON.stringify(out,null,2));
