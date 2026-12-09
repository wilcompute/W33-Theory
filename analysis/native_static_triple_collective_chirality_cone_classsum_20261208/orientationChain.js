function orientationChain(){
const R=n=>Array.from({length:n},(_,i)=>i),assert=(x,m)=>{if(!x)throw Error(m||"assert")},out=[];
for(let r of [.2,.5,.8])for(let n of [3,6,12,24,48]){let A=R(n).map(i=>R(n).map(j=>i===j?r*r+(i<n-1?1:0):Math.abs(i-j)===1?r:0));for(let sw=0;sw<50;sw++){let max=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let z=A[i][j];max=Math.max(max,Math.abs(z));if(Math.abs(z)<1e-14)continue;let t=.5*Math.atan2(2*z,A[j][j]-A[i][i]),c=Math.cos(t),s=Math.sin(t),x=A[i][i],y=A[j][j];for(let k=0;k<n;k++)if(k!==i&&k!==j){let a=A[k][i],b=A[k][j];A[k][i]=A[i][k]=c*a-s*b;A[k][j]=A[j][k]=s*a+c*b}A[i][i]=c*c*x-2*c*s*z+s*s*y;A[j][j]=s*s*x+2*c*s*z+c*c*y;A[i][j]=A[j][i]=0}if(max<1e-13)break}
let eig=R(n).map(i=>A[i][i]).sort((a,b)=>a-b),s2=Math.sqrt(eig[1]),s1=Math.exp(n*Math.log(r)-eig.slice(1).reduce((z,x)=>z+.5*Math.log(x),0)),bound=r**n*Math.sqrt((1-r*r)/(1-r**(2*n)));assert(s1<=bound*(1+1e-10)&&s2>=1-r-1e-10);out.push({n,r,split:2*s1,upper:2*bound,nextGap:2*(s2-s1),lower:2*(1-r-bound)})}
let perms=[[1,2,0],[2,0,1]],matrix=R(9).map(i=>R(9).map(j=>-2/3*(+(i===3*perms[0][Math.floor(j/3)]+perms[1][j%3]) + +(i===3*perms[1][Math.floor(j/3)]+perms[0][j%3]))));
let basis=[1,-1].map(s=>R(3).map(j=>[Math.cos(2*Math.PI*s*j/3)/Math.sqrt(3),Math.sin(2*Math.PI*s*j/3)/Math.sqrt(3)])),err=0;
for(let a of [0,1])for(let b of [0,1]){let psi=R(9).map(i=>{let [x,y]=basis[a][Math.floor(i/3)],[z,w]=basis[b][i%3];return [x*z-y*w,x*w+y*z]}),energy=a===b?-4/3:2/3;for(let i of R(9))for(let k of [0,1])err=Math.max(err,Math.abs(matrix[i].reduce((z,x,j)=>z+x*psi[j][k],0)-energy*psi[i][k]))}assert(err<1e-12);
return {out,alignmentResidual:err,scope:"commuting six-carrier cyclic exchange alignment plus local transposition; supplied triangle code and multi-site ring term; exact Ising comparator, no native static two-body realization"}
}
console.log(JSON.stringify(orientationChain(),null,2));
