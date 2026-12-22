console.log(JSON.stringify((()=>{
let models=[];for(let k=-30;k<=30;k++)for(let a=-40;a<=40;a++)for(let b=-40;b<=40;b++)if(5*k+3*(a+b)===12){
 const d=k-6; if(d%3||(a===b&&d%6))throw Error("norm congruence");
 if(Math.abs(d)===3||a===b)models.push({k,a,b,d});}
const candidate=models.find(r=>r.k===3&&r.a===0&&r.b===-1),symmetric=models.find(r=>r.k===0&&r.a===2&&r.b===2);
if(!candidate||!symmetric||models.some(r=>r.a===r.b&&Math.abs(r.d)===3))throw Error("witness");
return {multidegree:[3,1,1],baseBranchCount:3*4,ramificationPush:(35-2*3+5)/2,symmetric,candidate,checkedExamples:models.length};
})(),null,2));
