function run(){
const g=114.25,A0=2.435e18/(100*Math.sqrt(Math.PI**2*g/90)),e=4e-6,CB=3*.35**2/(16*Math.PI**2), f=.01, y=8.6e-11,Tg=1e6;
function trial(tc,w,k,tail=true){
let X=1,U=0,I=0,B=0,st=0;const N=3000;
for(let i=0;i<N;i++){
let T=100+(158-100)*(i+.5)/N,dT=58/N;
let rate=Math.exp(.83*(T-131.7))*131.7**2/T**2;
let dW=Math.exp(-st)*(-Math.expm1(-rate*dT));st+=rate*dT;
if(!tail&&T<130)continue;
let F=.5*(1+Math.tanh((T-tc)/w));
let p=-Math.expm1(-A0*(1/T-1/Tg)*k*k);
I+=dW*F*p*p;
}
return 1.5*CB*f*e*e*I/k;
}
function optimize(tc,w,tail=true){let l=1e-9,h=2e-6;for(let i=0;i<52;i++){let m=(2*l+h)/3,n=(l+2*h)/3;if(trial(tc,w,m,tail)>trial(tc,w,n,tail))h=n;else l=m;}let k=(l+h)/2,b=trial(tc,w,k,tail);return {tc,w,k,b,fMin:f*y/b,bCertified:trial(tc,w,k,false)};}
let st=0; const d=.001; for(let T=130+d/2;T<158;T+=d)st+=Math.exp(.83*(T-131.7))*(131.7/T)**2*d;
let lz=.01,hz=10; for(let i=0;i<55;i++){let z=(lz+hz)/2;if(Math.expm1(z)<4*z)lz=z;else hz=z;}let zz=(lz+hz)/2,C=(-Math.expm1(-zz))**2/Math.sqrt(zz);
let U=(tc,w)=>{let sum=0,tau=0;for(let T=130+d/2;T<158;T+=d){let x=Math.exp(.83*(T-131.7))*(131.7/T)**2*d;sum+=Math.exp(-tau)*(-Math.expm1(-x))*.5*(1+Math.tanh((T-tc)/w))*Math.sqrt(A0*(1/T-1/Tg));tau+=x;}
let F=.5*(1+Math.tanh((130-tc)/w));return 1.5*CB*f*e*e*C*Math.max(sum,F*Math.sqrt(A0*(1/100-1/Tg)));};
return {survivalUpperAt158:Math.exp(-st),C,upper:[150,145,140].map(t=>[t,U(t,10),U(t,5)]), frozen:[[162,1],[160,5],[160,10],[150,10],[145,10],[140,5],[135,5],[130,5]].map(([t,w])=>optimize(t,w))};}

console.log(JSON.stringify(run(),null,2));
