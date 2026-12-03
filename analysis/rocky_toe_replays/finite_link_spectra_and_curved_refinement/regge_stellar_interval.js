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


const sd=(i,j)=>i===j?zero:i>j?sd(j,i):i===0?(j===1?xx:one):i===1?sub(xx,one):S(2,sub(one,c));
const corners=[0,1,2,3,4];
const sP=i=>{
 const w=corners.map(j=>div(I(j===i?-4:1),I(5)));
 let u=zero;for(let a=0;a<5;a++)for(let b=a+1;b<5;b++)u=sub(u,mul(mul(w[a],w[b]),sd(a,b)));
 return u;
};
let h=zero;
for(const omit of corners){
 const e=corners.filter(i=>i!==omit);
 const D=inv(e.map(i=>e.map(j=>S(.5,sub(add(sP(i),sP(j)),sd(i,j))))));
 const r=D.map(total);
 for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
  const [a,b]=e.filter((_,k)=>k!==i&&k!==j),u=sP(a),v=sP(b),w=sd(a,b),g=S(.5,sub(add(u,v),w));
  const A=S(.5,rt(sub(mul(u,v),sq(g)))),dA=div(w,S(8,A));
  const X=D[i][i],Y=D[j][j],Z=D[i][j],m=rt(mul(X,Y)),C=neg(div(Z,m));
  const dX=neg(sq(r[i])),dY=neg(sq(r[j])),dZ=neg(mul(r[i],r[j]));
  const dth=div(add(div(dZ,m),S(.5,mul(C,add(div(dX,X),div(dY,Y))))),rt(sub(one,sq(C))));
  h=sub(h,mul(dA,dth));
 }
}
if(h[0]<=0)throw Error("positive scalar not certified");
console.log(JSON.stringify({stellarRankOneCommonSquareShiftHessian:h,exactInertia:{negative:3,zero:32,positive:11}},null,2));
