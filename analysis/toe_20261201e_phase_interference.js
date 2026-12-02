const data=require('../data/toe_20261201d_all_channel_mixed.json');
function run(data){
const mod=x=>(x%3+3)%3,I=n=>Array.from({length:n},(_,i)=>i),dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0)),gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a/gcd(a,b)*b;
function rat(x){for(let d=1;d<10000;d++)if(Math.abs(x*d-Math.round(x*d))<1e-9)return [Math.round(x*d),d];throw Error("rational")}
let out=[];
for(const D of data.results){
const vs=D.rows.map(r=>{let v=I(D.n).map(()=>0);r.support.forEach((i,j)=>v[i]=r.values[j]);return v}),diff=vs.slice(1).map(v=>v.map((x,i)=>mod(x-vs[0][i]))),A=diff.map(r=>r.slice()),piv=[];let rk=0;
for(let j=0;j<D.n&&rk<A.length;j++){let k=A.findIndex((r,i)=>i>=rk&&r[j]);if(k<0)continue;[A[k],A[rk]]=[A[rk],A[k]];A[rk]=A[rk].map(x=>mod(x*A[rk][j]));for(let i=0;i<A.length;i++)if(i!==rk){let c=A[i][j];A[i]=A[i].map((x,l)=>mod(x-c*A[rk][l]))}piv.push(j);rk++}
const rats=D.rows.map(r=>rat(r.C)),den=rats.reduce((x,r)=>lcm(x,r[1]),1),ints=rats.map(r=>r[0]*den/r[1]),sum=ints.reduce((s,x)=>s+x,0);let hist={},best=null,zero=0;
for(let i=0;i<3**rk;i++){let p=I(D.n).map(()=>0);piv.forEach((j,k)=>p[j]=Math.floor(i/3**k)%3);let C=[0,0,0],M=[0,0,0];vs.forEach((v,j)=>{let q=mod(dot(v,p)-dot(vs[0],p));C[q]+=ints[j];M[q]+=D.rows[j].mixed});let norm=C[0]**2+C[1]**2+C[2]**2-C[0]*C[1]-C[0]*C[2]-C[1]*C[2];hist[norm]=(hist[norm]||0)+1;if(!norm)zero++;let mn=M[0]**2+M[1]**2+M[2]**2-M[0]*M[1]-M[0]*M[2]-M[1]*M[2];let cand={p,C,M,norm,mixedAbs:Math.sqrt(Math.max(0,mn))};if(!best||norm<best.norm||(norm===best.norm&&cand.mixedAbs<best.mixedAbs))best=cand}
out.push({name:D.name,rank:rk,characters:3**rk,den,unphased:sum/den,zero,minAbs:Math.sqrt(best.norm)/den,suppression:Math.sqrt(best.norm)/sum,best,histogram:hist,vs})
}
return {out,scope:"Exact integer class-sum norm over relative ternary phase characters, with tie-break using earlier floating fifth-order matter renormalization. Phases multiply gauge-invariant elementary matched hopping; not a proof of full lattice phase, and higher orders need exact quotient audit."}}
console.log(JSON.stringify(run(data),null,2));
