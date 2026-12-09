function mediator(){
const R=n=>Array.from({length:n},(_,i)=>i),assert=(x,m)=>{if(!x)throw Error(m||"assert")};
let w=R(4).map(i=>R(4).map(j=>+(i===j))),code=[[1,-1,0,0],[0,0,1,-1]].map(a=>a.map(x=>x/Math.sqrt(2))),off=0;
for(let s of R(4))for(let a of R(3))for(let b of R(3)){let v=0;for(let i of R(4))for(let j of R(4))if(w[i][s]===a&&w[j][s]===b&&w[i].every((z,k)=>k===s||z===w[j][k]))v+=code[0][i]*code[1][j];off=Math.max(off,Math.abs(v))}assert(off===0);
let cases=[];for(let D of [4,8,16,32,64]){let J=1,g=D,f=d=>-2*J*J/(d+Math.hypot(d,2*J)),l=R(3).map(n=>f(D+n*g)),chi=l[2]-2*l[1]+l[0],T=Math.PI/Math.abs(chi),data=[];
for(let n of R(3)){let delta=D+n*g,omega=Math.hypot(J,delta/2),p=(1-delta/(2*omega))/2,re=1-p+p*Math.cos(2*omega*T),leak=(J/omega*Math.sin(omega*T))**2,err=Math.sqrt(Math.max(0,2-2*re));assert(err<=2*J/delta+1e-12);data.push({n,delta,lambda:l[n],leak,err,bound:2*J/delta})}
cases.push({D,J,g,chi,T,data,maxError:Math.max(...data.map(x=>x.err)),maxLeak:Math.max(...data.map(x=>x.leak))})}
return {singleSiteOffDiagonal:off,cases,scope:"ideal code-invariant two-body native sums; mediator prepared in bare clock zero; static offsets compensate one-body phases"}
}
console.log(JSON.stringify(mediator(),null,2));
