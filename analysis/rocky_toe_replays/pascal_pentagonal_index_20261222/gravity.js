console.log(JSON.stringify((()=>{
// Principal symbol for arbitrary determinant-polynomial matter interactions.
const cases=[[0,0,1,0],[0,0,-1,0],[0,-1,1,0],[0,0,0,.1],[0,0,0,-.1]];
let checks=0,max=0,examples=[];
for(const [f0,f1,f2,f3] of cases)for(const a of [.35,.5,.7])for(const b of [.35,.5,.7]){
 const D0=a*a*b*b,fp=f1+2*f2*D0+3*f3*D0**2,fpp=2*f2+6*f3*D0;
 function L(pt,py,ct,cy){const P=a*a+py*py-pt*pt,Q=(b+cy)**2-ct*ct,S=py*(b+cy)-pt*ct,D=P*Q-S*S;return -(P+Q)/2+f0+f1*D+f2*D*D+f3*D**3;}
 const expect=[1-2*b*b*fp,-1,1-2*a*a*fp,-1+2*a*a*fp+4*a**4*b*b*fpp],h=1e-4;
 for(let i=0;i<4;i++)for(let j=i;j<4;j++){
  let value=0;
  for(const u of [-1,1])for(const v of [-1,1]){let q=[0,0,0,0];q[i]+=u*h;q[j]+=v*h;value+=u*v*L(...q)/(4*h*h);}
  max=Math.max(max,Math.abs(value-(i===j?expect[i]:0)));checks++;
 }
 const c=[-expect[1]/expect[0],-expect[3]/expect[2]];
 if(f1===0&&!(Math.max(...c)>1))throw Error('nontrivial F should split');
 if(f1===-1 && !(Math.max(...c)<1))throw Error('non-luminal homogeneous control');
 if(a===.5&&b===.5)examples.push({f1,f2,f3,homogeneousChiSquare:1+2*a*a*f1,orthogonalSquares:c});
}
if(max>2e-6)throw Error('Hessian');
return {checks,max,examples};
})(),null,2));