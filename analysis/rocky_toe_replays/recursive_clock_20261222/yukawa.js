console.log(JSON.stringify((()=>{
const fields={H:[2,0],A:[1,0],X:[2,0],F:[0,1],S:[0,1],Q:[0,0],Hb:[0,2],Hr:[0,1]};function charge(m){return [4,3].map((g,i)=>m.split(" ").reduce((z,x)=>z+fields[x][i],0)%g);}const allow=m=>charge(m).every(x=>x===0);
const words={gaugeMass:"X A A",gaugeAlign:"A A H",tensorMass:"H H",tensorCubic:"H H H",softCubic:"X H H H",messengerMass:"S F F",bare:"F F",linear:"S F F H",spurionLinear:"X S F F H",quadratic:"S F F H H",upYukawa:"Q F Hb",rankReduceMass:"Hb Hr"};const result=Object.fromEntries(Object.entries(words).map(([n,m])=>[n,allow(m)]));for(const x of ["gaugeMass","gaugeAlign","tensorMass","softCubic","messengerMass","spurionLinear","quadratic"])if(!result[x])throw Error(x);for(const x of ["tensorCubic","bare","linear"])if(result[x])throw Error(x);
const scales=[[.0011147278769157013,1.7389237606390522e14],[.0014016873825056057,1.810280667649556e14]].map(([k,a])=>{const X=8*a,M=X/k,h=8*a/M;const duq={linear:1.25*h*k,quad1:-.625*h*h,quad2:2.5*h*h};return {k,a,X,M,h,duq,worst:Object.values(duq).reduce((x,y)=>x+Math.abs(y),0)};});
return {words:result,scales,rationalClebsches:{linear:[1,-.25],quad1:[1,13/8],quad2:[1,-3/2]}};
})(),null,2));
