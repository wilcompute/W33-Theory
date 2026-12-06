'use strict';
const assert=require('node:assert/strict');
function experiment(L,m,e,T,dt,eT=e,eInit=0,amp=1.4,seedHolonomy=0) {
assert(Number.isInteger(L)&&L>=3&&L<=6); let electric=eInit;
const N=2*L,Q=3**L, mid=L>>1,par=x=>{let s=0;for(;x;x&=x-1)s^=1;return s;};
const count=x=>{let s=0;for(;x;x&=x-1)s++;return s;};
const masks=Array.from({length:1<<N},(_,i)=>i).filter(x=>count(x)===L), F=masks.length, D=F*Q, idx=new Map(masks.map((v,i)=>[v,i]));
const integerPow=Array.from({length:L},(_,k)=>3**k);
const sq=x=> +(x%3!==0);
const field=new Float64Array(F), right=new Float64Array(F);
for(let f=0;f<F;f++){
 const v=masks[f];let s=0;
 for(let z=0;z<L-1;z++){s+=count((v>>(2*z))&3)-1;field[f]+=sq(s);}
 right[f]=count(v>>(2*mid));
}
const base=new Float64Array(Q), digits=[], flips=[], normal=[];
for(let q=0;q<Q;q++) {
 let d=integerPow.map(p=>Math.floor(q/p)%3);digits.push(d);
 base[q]=2*(sq(d[0])+d.slice(1).reduce((s,v,i)=>s+sq(v-d[i]),0));
 flips.push(d.flatMap((v,i)=>[-1,1].map(a=>q+((v+a+3)%3-v)*integerPow[i])));
}
const onsite=[], dip=[];
function act(v,to,from){if(!(v>>from&1)||(v>>to&1))return null;
 const mask=((1<<Math.max(to,from))-1)^((1<<(Math.min(to,from)+1))-1);
 return [idx.get(v^((1<<to)|(1<<from))),par(v&mask)?-1:1];}
for(let f=0;f<F;f++) {
 const v=masks[f],r=[];
 for(let z=0;z<L;z++){const a=act(v,2*z,2*z+1)||act(v,2*z+1,2*z);if(a)r.push([z,...a]);}
 onsite.push(r); dip.push(Array.from({length:L},(_,z)=>(v>>(2*z)&1)-(v>>(2*z+1)&1)));
 for(let z=0;z<L-1;z++)for(let a=0;a<2;a++)for(let b=0;b<2;b++) {
  const u=act(v,2*(z+1)+a,2*z+b);if(u)normal.push([f,u[0],(b?0.5:-0.5)*u[1],z]);
 }
}
const diag0=Float64Array.from({length:D},(_,i)=>base[Math.floor(i/F)]+e*field[i%F]);
const sx=Array.from({length:Q},()=>new Float64Array(L)),dz=Array.from({length:Q},()=>new Float64Array(L));
function setup(p){for(let q=0;q<Q;q++)for(let z=0;z<L;z++){
 const a=p+2*Math.PI*digits[q][z]/3; sx[q][z]=Math.sin(a);dz[q][z]=m+2-Math.cos(a);
}}
function H(x,y){
 y.fill(0);
 for(let q=0;q<Q;q++){
  const o=q*F,d=dz[q],s=sx[q];
  for(let f=0;f<F;f++){
   let v=diag0[o+f];
   for(let z=0;z<L;z++)v+=d[z]*dip[f][z];
   let u=v*x[o+f];
   for(const [z,g,a] of onsite[f])u+=s[z]*a*x[o+g];
   if(electric!==0)for(const j of flips[q])u-=electric*x[j*F+f]/3;
   y[o+f]=u;
  }
  for(const [f,g,w] of normal){y[o+f]+=w*x[o+g];y[o+g]+=w*x[o+f];}
 }
}
const R=new Float64Array(D), I=new Float64Array(D), wk=new Float64Array(D);
assert([0,1,2].includes(seedHolonomy));
for(let f=0;f<F;f++)R[(seedHolonomy*(Q-1)/2)*F+f]=Math.sin(1.7*(f+1));
setup(-0.7);
function dot(a,b){let s=0;for(let i=0;i<D;i++)s+=a[i]*b[i];return s;}
for(let it=0;it<1300;it++){
 H(R,wk);
 for(let i=0;i<D;i++)R[i]-=.045*wk[i];
 const norm=Math.sqrt(dot(R,R));for(let i=0;i<D;i++)R[i]/=norm;
}
H(R,wk);const eng=dot(R,wk);for(let i=0;i<D;i++)wk[i]-=eng*R[i];
const eigResidual=Math.sqrt(dot(wk,wk)); assert(eigResidual<1e-4,'initial eigensolver residual '+eigResidual);
electric=eT;
const stages=Array.from({length:4},()=>[new Float64Array(D),new Float64Array(D)]);
const rv=new Float64Array(D),iv=new Float64Array(D);
const cut=normal.filter(x=>x[3]===mid-1);
function sectorWeight(r,i){const flat=[0,0,0]; for(let q=0;q<Q;q++)if(digits[q].every(v=>v===digits[q][0]))for(let f=0;f<F;f++)flat[digits[q][0]]+=r[q*F+f]**2+i[q*F+f]**2; return {uniform:flat,nonuniform:1-flat.reduce((a,b)=>a+b,0)};}
function observ(r,i){
 let norm=0,charge=0,curv=0,current=0;
 for(let q=0;q<Q;q++){
  for(let f=0;f<F;f++){const a=q*F+f,w=r[a]**2+i[a]**2;
   norm+=w;charge+=w*right[f];curv+=w*(base[q]/2-sq(digits[q][0]));}
  for(const [a,b,h] of cut) current+=2*h*(r[q*F+b]*i[q*F+a]-i[q*F+b]*r[q*F+a]);
 }
 return {norm,charge,curv,current};
}
let start={...observ(R,I),holonomy:sectorWeight(R,I)}, integral=0, maxCurv=start.curv, steps=Math.round(T/dt), maxDeficit=0;
for(let n=0;n<steps;n++) {
 const js=[];
 for(let k=0;k<4;k++) {
  const cc=[0,.5,.5,1][k];
  if(k===0||k===1||k===3)setup(-.7+amp*(n+cc)/steps);
  for(let j=0;j<D;j++){rv[j]=R[j]+(k?cc*dt*stages[k-1][0][j]:0);iv[j]=I[j]+(k?cc*dt*stages[k-1][1][j]:0);}
  H(iv,stages[k][0]);H(rv,stages[k][1]);
  for(let j=0;j<D;j++){stages[k][0][j]-=eng*iv[j];stages[k][1][j]=-stages[k][1][j]+eng*rv[j];}
  const ob=observ(rv,iv);js.push(ob.current);maxCurv=Math.max(maxCurv,ob.curv);
 }
 integral+=dt*(js[0]+2*js[1]+2*js[2]+js[3])/6;
 for(let j=0;j<D;j++){
  R[j]+=dt*(stages[0][0][j]+2*stages[1][0][j]+2*stages[2][0][j]+stages[3][0][j])/6;
  I[j]+=dt*(stages[0][1][j]+2*stages[1][1][j]+2*stages[2][1][j]+stages[3][1][j])/6;
 }
}
const end=observ(R,I),transfer=end.charge-start.charge;
assert(Math.abs(transfer-integral)<3e-4,'cut continuity '+JSON.stringify({transfer,integral,end})); assert(Math.abs(end.norm-1)<1e-4,'normalization '+end.norm);
return {L,m,e,eT,eInit,amp,seedHolonomy,T,dt,D,eng,eigResidual,start,end,transfer,integral,maxCurv};
}
const args=process.argv.slice(2).map(Number);
if(args.length)console.log(JSON.stringify(experiment(...args)));
else for(const a of [[4,-1,.2,12,.02,0,0],[4,-1,.2,12,.02,.2,0],[4,-1,.2,12,.02,0,.2],[4,-1,.2,12,.02,.2,.2],[5,-1,.2,12,.02,0,0],[5,-1,.2,12,.02,.2,0],[5,-1,.2,12,.01,.2,0],[5,-1,.2,12,.02,.2,0,0],[4,-1,.2,12,.02,0,0,1.4,2]])console.log(JSON.stringify(experiment(...a)));

