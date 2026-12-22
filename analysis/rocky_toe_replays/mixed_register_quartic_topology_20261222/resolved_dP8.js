console.log(JSON.stringify((()=>{
const d=1,c2B=11,rankB=9,k=3,eta=6,degD=k*k*d,genus=1+(degD-k*d)/2;
const eD=2-2*genus,eX=4*eD,T=rankB-1,V=8,H=273-29*T+V;
const h11=rankB+1+2,h21=H-6*genus-1;
const h0=m=>1+m*(m+1)*d/2;
const deformations=h0(1)+h0(3)+8-1+2*genus;
const f=[4-4*genus,8-8*genus];
if(h21!==deformations||2*(h11-h21)!==eX)throw Error('Hodge crosscheck');
return {genus,eX,h11,h21,h21AtJZeroModuli:h21-h0(1),cartanC2:f[0]-f[1],cartanCube:f[1],c2Section:c2B-d,transverseCrossings:eta*k*d,exceptionalCoverCurves:2*eta*k*d};
})(),null,2));
