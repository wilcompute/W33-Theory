// Node.js dependency-free IEEE-outward interval certificate for vacuum branch.
const bytes=new DataView(new ArrayBuffer(8));
function next(a,n){if(!Number.isFinite(a))throw Error("infinite");if(a===0)return n*Number.MIN_VALUE;bytes.setFloat64(0,a);const z=bytes.getBigUint64(0);bytes.setBigUint64(0,z+BigInt((a>0?1:-1)*n));return bytes.getFloat64(0);}
const I=x=>[x,x], out=(a,b)=>[next(a,-1),next(b,1)],add=([a,b],[c,d])=>out(a+c,b+d),neg=([a,b])=>[-b,-a],sub=(a,b)=>add(a,neg(b));
function mul([a,b],[c,d]){const x=[a*c,a*d,b*c,b*d];return out(Math.min(...x),Math.max(...x));}
function div(a,[c,d]){if(c<=0&&d>=0)throw Error("zero denominator");return mul(a,out(1/d,1/c));}
const S=(a,x)=>mul(I(a),x), total=xs=>xs.reduce(add,I(0));
const sq=x=>mul(x,x),pi=[3.141592653589793,3.1415926535897936],one=I(1),zero=I(0),c=div(I(-2),I(5));
function rt([a,b]){
 if(a<0)throw Error("negative sqrt");
 let l=next(Math.sqrt(a),-1),u=next(Math.sqrt(b),1);
 while(sq(I(l))[1]>a)l=next(l,-1);
 while(sq(I(u))[0]<b)u=next(u,1);
 return [l,u];
}
function atanPoint(p){
 if(p<0)return neg(atanPoint(-p));
 if(p>1)return sub(S(.5,pi),atan(div(one,I(p))));
 if(p>.4143)return add(S(.25,pi),atan(div(sub(I(p),one),add(I(p),one))));
 const q=I(p);let a=q,z=zero;
 for(let k=0;k<40;k++){
  z=add(z,div(a,I(2*k+1)));a=neg(mul(a,sq(q)));
 }
 return add(z,[-1e-30,1e-30]);
}
function atan([a,b]){return [atanPoint(a)[0],atanPoint(b)[1]]}
function acos(z){return sub(S(.5,pi),atan(div(z,rt(sub(one,sq(z))))));}
function inv(Q){
 const n=Q.length,K=Q.map((a,i)=>[...a,...a.map((_,j)=>I(+(i===j)))]);
 for(let i=0;i<n;i++){
  const x=K[i][i];K[i]=K[i].map(z=>div(z,x));
  for(let j=0;j<n;j++)if(i!==j){const b=K[j][i];K[j]=K[j].map((z,k)=>sub(z,mul(b,K[i][k])));}
 }
 return K.map(r=>r.slice(n));
}
const dot=(a,b)=>total(a.map((v,i)=>mul(v,b[i])));
function station(x){
 const ss=sub(x,I(15)),R=add(div(I(15),I(7)),div(I(25),ss)),O=add(div(I(10),I(7)),div(I(25),ss));
 const da=sub(S(2,pi),S(3,acos(neg(div(O,R))))),db=sub(S(2,pi),S(4,acos(div(I(5),rt(mul(ss,R))))));
 const g=add(S(.5,mul(da,rt(sub(x,one)))),div(S(.75,mul(db,sub(one,c))),rt(sub(one,sq(c)))));
 return {da,db,g};
}
const xx=[28.056287970,28.056287975];
const gl=station(I(xx[0])).g,gh=station(I(xx[1])).g;
if(!(gl[0]>0&&gh[1]<0))throw Error(JSON.stringify({gl,gh}));
console.log(JSON.stringify({stationaryRootBracket:xx,leftG:gl,rightG:gh,rootDeficits:station(xx)},null,2));

const vs=[3,4,5,6],ps=[1,2,3,4,5,6],cells=[1,2].flatMap(k=>vs.map(v=>[0,k,...vs.filter(w=>w!==v)]));
const key=a=>[...a].sort((x,y)=>x-y).join(","),tri=new Map;
const s=[xx,xx,one,one,one,one],sb=sub(xx,one),b=S(2,sub(one,c));
const s2=(i,j)=>i===j?zero:i>j?s2(j,i):i===0?s[j-1]:i<3?sb:b;
const sqD=(i,j,l)=>I(+(i!==j&&Math.min(i,j)===0&&Math.max(i,j)===l));
for(const C of cells){
 const E=C.slice(1),D=inv(E.map(i=>E.map(j=>S(.5,sub(add(s2(0,i),s2(0,j)),s2(i,j))))));
 const ip=(Q,i,j)=>i&&j?Q[i-1][j-1]:(i||j)?neg(total(Q.map(row=>row[(i||j)-1]))):total(Q.flat());
 const dD=ps.map(l=>{
  const dg=E.map(i=>E.map(j=>S(.5,sub(add(sqD(0,i,l),sqD(0,j,l)),sqD(i,j,l)))));
  return D.map(di=>di.map((_,j)=>neg(dot(di,dg.map(row=>dot(row,D[j]))))));
 });
 for(let i=1;i<5;i++)for(let j=i+1;j<5;j++){
  const f=C.filter((_,k)=>k!==i&&k!==j),ky=key(f);
  if(!tri.has(ky)){
   const a=s2(f[0],f[1]),b=s2(f[0],f[2]),u=S(.5,sub(add(a,b),s2(f[1],f[2])));
   tri.set(ky,{area:S(.5,rt(sub(mul(a,b),sq(u)))),angle:zero,da:ps.map(()=>zero),f});
  }
  const X=ip(D,i,i),Y=ip(D,j,j),Z=ip(D,i,j),m=rt(mul(X,Y)),cs=neg(div(Z,m)),v=tri.get(ky);
  v.angle=add(v.angle,acos(cs));
  for(let l=0;l<6;l++){
   const dX=ip(dD[l],i,i),dY=ip(dD[l],j,j),dZ=ip(dD[l],i,j);
   const numerator=add(div(dZ,m),S(.5,mul(cs,add(div(dX,X),div(dY,Y)))));
   v.da[l]=add(v.da[l],div(numerator,rt(sub(one,sq(cs)))));
  }
 }
}
const H=ps.map(()=>ps.map(()=>zero));
for(const {area,angle,da,f} of tri.values()){
 const d=sub(S(2,pi),angle);
 const ac=(j,k)=>div(sub(add(s2(0,k),s2(j,k)),s2(0,j)),S(16,area));
 for(const j of f.slice(1)){
  const k=f.find(i=>i!==0&&i!==j),v=ac(j,k);
  for(let l=0;l<6;l++){
   const q=l+1,w=f.includes(q)?ac(q,f.find(i=>i!==0&&i!==q)):zero;
   const u=sub(div(sub(add(sqD(0,k,q),sqD(j,k,q)),sqD(0,j,q)),S(16,area)),div(mul(v,w),area));
   H[j-1][l]=add(H[j-1][l],sub(mul(d,u),mul(v,da[l])));
  }
 }
}
const A=add(H[0][0],H[0][1]),B=sub(H[0][0],H[0][1]),R=add(H[2][2],S(3,H[2][3])),T=sub(H[2][2],H[2][3]);
const cross=mul(rt(I(8)),H[0][2]),tr=add(A,R),d=rt(add(sq(sub(A,R)),S(4,sq(cross))));
const eig=[T,S(.5,sub(tr,d)),B,S(.5,add(tr,d))];
if(eig.some(([a,b])=>a<=0&&b>=0))throw Error(JSON.stringify(eig));
console.log(JSON.stringify({hessianIntervalsMultiplicity_3_1_1_1:eig},null,2));
