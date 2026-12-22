console.log(JSON.stringify((()=>{
const gY=.35,gX=Math.sqrt(4*Math.PI*.01),v=3/gX,y=Math.sqrt(4*Math.PI),dm=2*y*v,Tg=1e6,delta=.001-1e-7,L=Math.log(10);
const cap=m=>Math.log1p(dm/m)/L;
const mMax=dm/Math.expm1(delta*L);
const ratio=Math.exp(delta*6*Math.PI**2/(gY*gX));
const mSingle=dm/(ratio-1);
if(!(cap(Tg)<delta&&mMax<Tg&&cap(10*Tg)<cap(Tg)))throw Error("bound");
return {gY,gX,v,y,dm,capAtTg:cap(Tg),capAt10Tg:cap(10*Tg),ratioShortfall:delta/cap(Tg),mMax,ratio,mSingle};
})(),null,2));
