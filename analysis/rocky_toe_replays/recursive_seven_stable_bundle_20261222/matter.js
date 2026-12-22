console.log(JSON.stringify((()=>{
const d=[1,-1,0,0,0],w={};for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)w[d[i]+d[j]]=(w[d[i]+d[j]]??0)+1;
if(w[1]!==3||w[-1]!==3||w[0]!==4)throw Error('wedge splitting');
const L=1n,D=3n,curve=8n*L,split=[3n*L*D,5n*L*D];
if(split[0]+split[1]!==D*curve)throw Error('pair target count');
return {degV:d,degWedgeSquare:w,genus10:1,curve5:8,special5Targets:split.map(Number),indexV:3,indexWedgeSquare:3};
})(),null,2));
