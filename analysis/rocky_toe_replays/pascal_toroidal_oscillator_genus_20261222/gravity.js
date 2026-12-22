console.log(JSON.stringify((()=>{
let tests=0,max=0,examples=[];
for(const a of [.5,1,1.5])for(const b of [.5,1,1.5])for(const l of [-.01,.01]){
 function L(pt,py,ct,cy){
  const P=a*a+py*py-pt*pt,Q=(b+cy)**2-ct*ct,S=py*(b+cy)-pt*ct,D=P*Q-S*S;
  return -(P+Q)/2+l*D*D;
 }
 const expect=[1-4*l*a*a*b**4,-1,1-4*l*a**4*b*b,-1+12*l*a**4*b*b],h=2e-4,zero=[0,0,0,0];
 for(let i=0;i<4;i++)for(let j=i;j<4;j++){
  let value=0;
  for(let s of [-1,1])for(let t of [-1,1]){let q=zero.slice();q[i]+=s*h;q[j]+=t*h;value+=s*t*L(...q)/(4*h*h);}
  max=Math.max(max,Math.abs(value-(i===j?expect[i]:0)));tests++;
 }
 if(a===1&&b===1)examples.push({lambda:l,cPhi2:-expect[1]/expect[0],cChi2:-expect[3]/expect[2],rho:1-l});
}
if(max>1e-6)throw Error('principal Hessian');
return {tests,max,examples};
})(),null,2));
