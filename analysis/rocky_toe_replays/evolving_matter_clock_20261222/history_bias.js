console.log(JSON.stringify((()=>{
// Variable duration history sampling: exact rational filter probabilities for 1..9.
const G=(a,b)=>b?G(b,a%b):a,L=(a,b)=>a/G(a,b)*b;
let cases=0,maxLossRatio=0;
for(let a=1;a<=9;a++)for(let b=1;b<=9;b++)for(let c=1;c<=9;c++){
const lens=[a,b,c],m=Math.max(...lens),den=lens.reduce((z,v)=>L(z,v),1),counts=lens.map(v=>den/v);
const raw=counts.reduce((x,y)=>x+y,0)/(3*den);
const opt=1/m;const filter=lens.map(v=>v/m);
if(filter.some(x=>x>1)||Math.abs(counts.reduce((x,y,i)=>x+y*filter[i],0)/(3*den)-opt)>1e-12)throw Error('equal success');
maxLossRatio=Math.max(maxLossRatio,raw/opt);cases++;
}
return {cases,maxLossRatio,example:{lengths:[1,3],unfilteredBoundaryProbability:2/3,conditionalBranchProbabilities:[.75,.25],uniformFilteredSuccess:1/3}};
})(),null,2));
