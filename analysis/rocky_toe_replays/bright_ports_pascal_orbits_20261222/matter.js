console.log(JSON.stringify((()=>{
let cases=0;for(let k=-20;k<=20;k++)for(let a=-20;a<=20;a++)for(let b=-20;b<=20;b++)if(5*k+3*(a+b)===12){cases++;if((k-6)%3||a===b&&(k-6)%6)throw Error('index');}
const k=3,a=0,b=-1;
const deg1=3*k-15*a+12*b,deg2=3*k+12*a-15*b;
if(deg1-deg2!==27*(b-a)||((5*k+3*(a+b))!==12))throw Error('norm');
return {cases,determinant:'E1+E2',exceptionalDegrees:[-1,-1],cohomology:[0,0,3,0],candidate:{k,a,b,matterDegree:k-6,degreeOnSheet:[deg1,deg2],degreeQuotientAtTriple:[deg1-12,deg2-12]}};
})(),null,2));
