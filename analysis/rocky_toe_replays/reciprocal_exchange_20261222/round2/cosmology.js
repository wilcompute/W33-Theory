console.log(JSON.stringify((()=>{
const M=2.435e18, H=1e8,m=4.4e10,F=.001,g=106.75,B=.01,f=4.3e15,theta=.007,A=2.1e-9,ma=1.3e-18;
const p=(90/(Math.PI**2*g))**.25,G=m**3/(4*Math.PI*M**2),Ti=p*Math.sqrt(M*H)*(1-F)**.25,R=F/(1-F),Td=Ti*R,Tr=p*Math.sqrt(M*G)*(1-B)**.25,delta=Math.sqrt(6*F)*H/m;
const iso=(H/(Math.PI*f*theta))**2,beta=iso/(A+iso),dN=43/7*(10.75/g)**(1/3)*B/(1-B),early=(90/(Math.PI**2*3))**.25*Math.sqrt(M*ma/3);
const dilution=(1-B)*Td/Tr,vr=3*H**2/m**2*4; // 3H^2 / m3/2^2
if(!(beta<.038&&dN<.2&&Td>Tr&&Tr>early&&vr<.2))throw Error('benchmark');
return {G,Ti,Td,Tr,delta,beta,dN,early,dilution,vr};
})(),null,2));
