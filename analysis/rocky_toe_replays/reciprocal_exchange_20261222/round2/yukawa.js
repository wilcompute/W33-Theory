console.log(JSON.stringify((()=>{
let l2=0,h1=0;
for(let a=-6;a<=6;a++)for(let b=-6;b<=6;b++)if((a-b)%3){const Q=a*a+a*b+b*b;l2+=3/Q**2;h1+=3/Q;}
const orbit=[[1,0,1],[0,-1,1],[-1,1,1],[-1,0,-1],[0,1,-1],[1,-1,-1]];
let fourth=0;for(const A of orbit)for(const B of orbit)for(const C of orbit)for(const D of orbit)
 if(A[0]+B[0]+C[0]+D[0]===0&&A[1]+B[1]+C[1]+D[1]===0)fourth+=A[2]*B[2]*C[2]*D[2];
const s=[.8887883055798841/Math.sqrt(6),1.5394265217099148/Math.sqrt(l2)];
if(fourth!==90||Math.abs(l2-20.38636937265176)>1e-12)throw Error('Parseval or quartic');
return {firstNormSquared:6,sourcedNormSquared:l2,rawFourth:fourth,normalizedFourth:fourth/36,sourcedGradientScaled:h1,canonicalOverlaps:s,schur:s.map(x=>-3*x*x),neededVEV:s.map(x=>1/x),equalQuarticUpper:3*s[0]**2/(fourth/36)};
})(),null,2));
