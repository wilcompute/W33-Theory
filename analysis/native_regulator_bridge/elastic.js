function elastic(){
 const roots=[];for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let a of [-1,1])for(let b of [-1,1]){let v=[0,0,0];v[i]=a/Math.sqrt(2);v[j]=b/Math.sqrt(2);roots.push(v)}const axes=[];for(let i=0;i<3;i++)for(let a of [-1,1]){let v=[0,0,0];v[i]=a;axes.push(v)}
 let rows=[];for(let f of [1,.8,0])for(let s of [.5,1,1.2,1.5,1.6,2]){let g=1-s/3,avg=fn=>f*roots.reduce((a,v)=>a+fn(v),0)/12+(1-f)*axes.reduce((a,v)=>a+fn(v),0)/6,E=(h,kind)=>avg(v=>{let [x,y,z]=v,xx=kind==="off"?(x+y)/Math.sqrt(2):x,yy=kind==="off"?(x-y)/Math.sqrt(2):y;return (Math.exp(h)*xx*xx+Math.exp(-h)*yy*yy+z*z)**(s/2)}),h=.0002,diag=(E(h,"diag")+E(-h,"diag")-2)/(4*h*h),off=(E(h,"off")+E(-h,"off")-2)/(4*h*h),expected=s*(s+3)/60,ct=s*(s+3)/(15*g),cl=g-1+4*ct/3;
 if(f===.8&&Math.max(Math.abs(diag-expected),Math.abs(off-expected))>1e-7)throw Error("isotropy");rows.push({rootFraction:f,s,gamma:g,w:g-1,diag,off,cT2Isotropic:f===.8?ct:null,cL2Isotropic:f===.8?cl:null,stableAccelerating:f===.8&&s>1&&ct<=1&&cl>0&&cl<=1})}
 return {moments:[1,.8,0].map(f=>({f,a:1/3-f/6,b:f/12})),rows,upperExponent:Math.sqrt(31)-4};
}
console.log(JSON.stringify(elastic(),null,2));
