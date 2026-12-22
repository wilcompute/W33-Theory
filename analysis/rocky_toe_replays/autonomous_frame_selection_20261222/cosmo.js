function run(N=58000,Te=85000){
const a=11/108,b=198/481,z0=1-a*b,L0=2.435e18/(100*Math.sqrt(Math.PI**2*114.25/90)),Dt=58/N,D0=1/(1+(.35/.65)**2), target=8.6e-11;
const C=.53384407,norm=1.5*3*.35**2/(16*Math.PI**2)*.01*(4e-6)**2*C;
let rows=[],W=1,V=0;
for(let i=0;i<N;i++){
 let T=100+Dt*(i+.5),sph=Math.exp(.83*(T-131.7))*(131.7/T)**2,g=sph/z0,v=Te/(T*T*z0);
 let d=Math.sqrt((g-v)**2+4*g*v*a*b),L=(g+v+d)/2,l=g*v*z0/L;
 let f=Math.exp(-l*Dt),j=Math.exp(-L*Dt),m=(f-j)/d;
 let Wn=f*W+m*((l-g)*W+v*a*V),Vn=f*V+m*(g*b*W+(l-v)*V);
 let P=(2/3)*D0*(V-Vn),Q=W-Wn+(2/3)*(1-D0)*(V-Vn),x=Math.sqrt(L0*(1/T-1e-6))*norm;
 rows.push({T,P:P*x,Q:Q*x});
 W=Wn;V=Vn;
}
function score(To,sign){let y=0;for(const {T,P,Q}of rows)y+=Math.max(0,sign*(P+(T>=To?Q:0)));return y;}
function tail(Tcut,sign){let y=0;for(const {T,P,Q}of rows)y+=Math.max(0,sign*P,sign*(P+(T>=Tcut?Q:0)));return y;}
let out=[];
for(let sign of [1,-1]){
let maxAll=tail(100,sign); 
for(let tc of [130,131,132,133,134,135,136,138,140,145]){
 const maxEarly=tail(tc,sign);
 out.push({sign,tc,maxEarly,maxAll,lateMin: target>maxAll ? null : Math.max(0,(target-maxEarly)/(maxAll-maxEarly)),step:score(tc,sign)});
}}
return out;
}
console.log(JSON.stringify({baseline:run(),electronSweep:[21250,30000,40000,50000,65000,85000,100000,170000].map(v=>[v,run(29000,v).find(x=>x.sign<0).maxAll])},null,2));