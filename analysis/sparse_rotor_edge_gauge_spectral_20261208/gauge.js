// node gauge.js > gauge_results.json
function gauge(){
const R=n=>Array.from({length:n},(_,i)=>i),Z=n=>Array(n).fill(0),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),assert=(x,m)=>{if(!x)throw Error(m||"assert")};
 // Matter vacuum=0, doublet=1,2; link vacuum=0, flux pair 1+left+2*right.
let basis=R(45).map(i=>[i%3,Math.floor(i/3)%5,Math.floor(i/15)]),idx=new Map(basis.map((x,i)=>[x.join(","),i])),vac=Z(45),pair=Z(45);vac[0]=1;
for(let a of [0,1])for(let b of [0,1])pair[idx.get([a+1,1+(1-a)+2*(1-b),b+1].join(","))]=(a?-1:1)*(b?-1:1)/2;
let H=R(45).map(i=>R(45).map(j=>-.3*(vac[i]*pair[j]+pair[i]*vac[j])+.7*+(i===j&&basis[i][1]!==0))),checks=[];
for(let site of [0,1]){let z=Z(45),raise=R(45).map(()=>Z(45));for(let i of R(45)){let s=basis[i],m=s[site?2:0],l=s[1],bit=l?((l-1)>>site)&1:-1;z[i]=(m===0?0:m===1?.5:-.5)+(bit<0?0:bit===0?.5:-.5);if(m===2){let a=s.slice();a[site?2:0]=1;raise[idx.get(a.join(","))][i]=1}if(bit===1){let a=s.slice();a[1]-=1<<site;raise[idx.get(a.join(","))][i]=1}}
let zr=0,pr=0;for(let i of R(45))for(let j of R(45)){zr=Math.max(zr,Math.abs((z[i]-z[j])*H[i][j]));pr=Math.max(pr,Math.abs(sum(R(45).map(k=>raise[i][k]*H[k][j]-H[i][k]*raise[k][j]))))}assert(zr<1e-12&&pr<1e-12);checks.push({site,zResidual:zr,raisingResidual:pr})}
 // Three-vertex string sectors: local SU2 singlet dim for even number k spin halves = Catalan(k/2). Here k<=3.
let strings=[];for(let a of [0,1])for(let b of [0,1]){let matter=[a,a^b,b],k=[a+matter[0],a+b+matter[1],b+matter[2]];assert(k.every(x=>x===0||x===2));strings.push({flux:[a,b],matter,localSpinHalfCounts:k,gaugeInvariantDimension:1})}
 // Discrete deformation bracket fails to close in nearest neighbor skew difference matrices.
let deform=[];for(let n of [5,8,16]){let A=R(n).map(()=>Z(n)),B=R(n).map(()=>Z(n));A[0][1]=1;A[1][0]=-1;B[1][2]=1;B[2][1]=-1;let C=A.map((r,i)=>r.map((x,j)=>sum(R(n).map(k=>A[i][k]*B[k][j]-B[i][k]*A[k][j]))));assert(C[0][2]===1&&C[2][0]===-1);deform.push({n,secondNeighborCoefficient:C[0][2],outsideNearestNeighborNorm:Math.sqrt(sum(C.flat().map(x=>x*x)))})}
return {checks,strings,deform}
}
console.log(JSON.stringify(gauge(),null,2));
