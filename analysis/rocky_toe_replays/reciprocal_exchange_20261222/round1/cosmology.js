console.log(JSON.stringify((()=>{
const f=4.3e15,theta=.007,A=2.1e-9,b=.038,M=2.435e18,m=2.2e10,g=106.75;
const H=Math.PI*f*theta*Math.sqrt(A*b/(1-b));
const r=2*(H/M)**2/(Math.PI**2*A);
const dark=24*8/7*(10.75/g)**(4/3), conv=43/7*(10.75/g)**(1/3);
const vac=[.2,8].map(x=>m*Math.sqrt(x/3)); 
if(!(vac[0]>H && dark>.2)) throw new Error('benchmark changed');
return {H,r,vac,factors:vac.map(v=>v/H),dark,temperature:(.2/dark)**.25,branch:.2/(conv+.2)};
})(),null,2));
