console.log(JSON.stringify((()=>{
// Source-controlled Weyl chronology: exact exponent arithmetic (prime p).
let checks=0;
for(const p of [2,3,5,7,11,13]){
 for(let m=0;m<p;m++)for(let c=0;c<p;c++)for(let s=0;s<p;s++){
  let expected=(s-m+p)%p;
  for(let r=0;r<p;r++){
   const phase=(m*(c+p-1-r)+s*r-m*(c+p-1))%p;
   if((phase-expected*r)%p!==0)throw Error('Fourier charge');checks++;
  }
 }
}
return {checks,dimensions:[2,3,5,7,11,13],operation:'|s,c,m> -> |s-m,c,m>'};
})(),null,2));
