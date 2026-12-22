console.log(JSON.stringify((()=>{
const sqrt=Math.sqrt, pi=Math.PI, clamp=x=>Math.max(-1,Math.min(1,x));
const sub=(a,b)=>a.map((x,i)=>x-b[i]),scale=(a,t)=>a.map(x=>x*t),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const angle=(a,b,c,d)=>{const v=sub(b,a),proj=w=>sub(w,scale(v,dot(w,v)/dot(v,v))),x=proj(sub(c,a)),y=proj(sub(d,a));return Math.acos(clamp(dot(x,y)/sqrt(dot(x,x)*dot(y,y))));};
function S(h,L){
 const d=sqrt(1+h*h), rho=sqrt(d*d-L*L/4),phi=Math.acos(1-3/(2*rho*rho));
 const A=[0,0,L/2],B=[0,0,-L/2],C=[rho,0,0],D=[rho*Math.cos(phi),rho*Math.sin(phi),0];
 const eps=2*pi-3*angle(A,B,C,D), top=angle(A,C,B,D),base=angle(C,D,A,B);
 return {eps,act:-(L*eps+6*d*(pi-2*top)+3*sqrt(3)*(pi-base))};
}
function S2(h){
 const A=[0,0,h], C=[1,0,0], D=[-.5,sqrt(3)/2,0], E=[-.5,-sqrt(3)/2,0],d=sqrt(1+h*h);
 return -(6*d*(pi-angle(A,C,D,E))+3*sqrt(3)*(pi-2*angle(C,D,A,E)));
}
let tests=0,deriv=0,pachner=0,matter=0,example;
for(const h of [.2,.5,1,2,4]){
 pachner=Math.max(pachner,Math.abs(S(h,2*h).act-S2(h)));
 for(const frac of [.15,.35,.6,.85]){
   const L=2*h*frac, e=1e-5; let data=S(h,L);
   deriv=Math.max(deriv,Math.abs((S(h,L+e).act-S(h,L-e).act)/(2*e)+data.eps));
   const target=data.eps, L2=2*sqrt(1+h*h-3/(2*(1-Math.cos((2*pi-target)/3))));
   matter=Math.max(matter,Math.abs(L-L2));tests++;
 }
}
const x=S(1,2), target=.2;
example={flatLength:2,flatDeficit:x.eps,responseLength:2*sqrt(2-3/(2*(1-Math.cos((2*pi-target)/3)))),targetDeficit:target};
if(Math.max(deriv,pachner,matter)>1e-6)throw Error('Regge mismatch');
return {tests,deriv,pachner,matter,example};
})(),null,2));
