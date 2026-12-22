function run(N=580,M=500){
const a=11/108,b=198/481,z0=1-a*b,L0=2.435e18/(100*Math.sqrt(Math.PI**2*114.25/90)),Dt=58/N,D0=1/(1+(.35/.65)**2);
const norm=1.5*3*.35**2/(16*Math.PI**2)*.01*(4e-6)**2;
function calc(tc,w,Te,r=3){
let rows=[],W=1,V=0;
for(let i=0;i<N;i++){
 let T=100+Dt*(i+.5),sph=Math.exp(.83*(T-131.7))*(131.7/T)**2,g=sph/z0,v=Te/(T*T*z0);
 let d=Math.sqrt((g-v)**2+4*g*v*a*b),L=(g+v+d)/2,l=g*v*z0/L;
 let f=Math.exp(-l*Dt),j=Math.exp(-L*Dt),m=(f-j)/d;
 let Wn=f*W+m*((l-g)*W+v*a*V),Vn=f*V+m*(g*b*W+(l-v)*V);
 let P=(2/3)*D0*(V-Vn),Q=W-Wn+(2/3)*(1-D0)*(V-Vn);
 rows.push({T,K:P+.5*(1+Math.tanh((T-tc)/w))*Q});
 W=Wn;V=Vn;
}
rows.reverse();
const kmin=1e-9,kmax=2e-6,ratio=(kmax/kmin)**(1/M),A=T=>L0*(1/T-1e-6),Amax=A(100);
const tv=rows.reduce((v,x)=>v+Math.abs(x.K),0);
let B=[0,0],witness=[null,null],freeze=0;
for(let q=0;q<M;q++){
 let k=kmin*ratio**q,dk2=k*k*(ratio**2-1);
 let rs=rows.map(({T,K})=>{
   let x=k*k*A(T),p=-Math.expm1(-x),l=(Math.exp(-x/r)-Math.exp(-x))/(1-1/r);
   return {T,K,p,l,lower:Math.exp(-2*dk2*A(T))/ratio};
 });
 let zz=rs.reduce((v,t)=>v+t.K*t.p*t.p,0)*norm/k;freeze=Math.max(freeze,zz);
 for(let j=0;j<2;j++){
 let best=Infinity,at=null;
 for(let Tr=126;Tr<=145;Tr+=.25){
  let x=k*k*A(Tr),p=-Math.expm1(-x),l=(Math.exp(-x/r)-Math.exp(-x))/(1-1/r),sum=0;
  for(const z of rs){
   let hi=z.T>=Tr?z.l/l:z.p/p,lo=z.T>=Tr?z.p/p:z.l/l,v=j===0?z.K:-z.K;
   sum+=v>0?v*ratio**4*hi*hi:v*z.lower*lo*lo;
  }
  let bound=norm/k*p*p*Math.max(0,sum);
  if(bound<best){best=bound;at=Tr;}
 }
 if(best>B[j]){B[j]=best;witness[j]=[k,at];}
 }
}
let small=norm*tv*Amax**2*kmin**3,large=norm*tv/kmax;return {tc,w,Te,r,B,witness,small,large,cap:Math.max(...B,small,large),freeze};
}
return [[160,10,85000],[150,10,85000],[145,10,85000],[140,5,85000],[160,10,21250]].map(x=>calc(...x));
}

console.log(JSON.stringify(run(),null,2));