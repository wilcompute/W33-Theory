function run(N=58000){
const BtoE=11/108,EtoB=198/481,z0=1-BtoE*EtoB;
const A0=2.435e18/(100*Math.sqrt(Math.PI**2*114.25/90)),norm=1.5*3*.35**2/(16*Math.PI**2)*.01*(4e-6)**2;
let a=2,b=3;for(let i=0;i<60;i++){let z=(a+b)/2;if(Math.expm1(z)>4*z)b=z;else a=z;}let z=(a+b)/2,C=(-Math.expm1(-z))**2/Math.sqrt(z);
function cert(tc,w,Te){
let dt=58/N,W=1,V=0,base=1,S=0,P=0,M=0,Frozen=0,minK=1,k=2.11e-7;
for(let i=0;i<N;i++){
 let T=100+dt*(i+.5),sph=Math.exp(.83*(T-131.7))*(131.7/T)**2,g=sph/z0,v=Te/(T*T*z0);
 let d=Math.sqrt((g-v)**2+4*g*v*BtoE*EtoB),L=(g+v+d)/2,l=g*v*z0/L;
 let f=Math.exp(-l*dt),j=Math.exp(-L*dt),m=(f-j)/d;
 let Wn=f*W+m*((l-g)*W+v*BtoE*V),Vn=f*V+m*(g*EtoB*W+(l-v)*V);
 let bn=base*Math.exp(-sph*dt),F=.5*(1+Math.tanh((T-tc)/w)),D=Math.cos(Math.atan(.35/.65))**2,DY=D+(1-D)*F;
 let K=F*(W-Wn)+(2/3)*DY*(V-Vn),tA=A0*(1/T-1e-6);
 minK=Math.min(minK,K);P+=Math.max(K,0)*Math.sqrt(tA);M+=Math.max(-K,0)*Math.sqrt(tA);
 let u=-Math.expm1(-tA*k*k),arg=u*u/k;Frozen+=K*arg;S+=F*(base-bn)*arg;
 W=Wn;V=Vn;base=bn;
}
return {tc,w,Te,positiveEnvelope:norm*C*P,negativeEnvelope:norm*C*M,frozen:norm*Frozen,scalar:norm*S,relative:Frozen/S-1,minK};
}
return [85000,21250].flatMap(Te=>[[160,10],[150,10],[145,10],[140,5],[135,5]].map(([t,w])=>cert(t,w,Te)));
}
console.log(JSON.stringify(run(),null,2));
