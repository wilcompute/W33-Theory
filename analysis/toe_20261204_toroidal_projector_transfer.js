// Standalone Node.js verification
function run(){
const R=n=>Array.from({length:n},(_,i)=>i),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),tr=A=>A[0].map((_,i)=>A.map(r=>r[i])),mm=(A,B)=>A.map(a=>tr(B).map(b=>dot(a,b))),add=(A,B,c=1)=>A.map((a,i)=>a.map((x,j)=>x+c*B[i][j])),scale=(A,c)=>A.map(r=>r.map(x=>x*c)),norm=A=>Math.max(...A.flat().map(Math.abs)),check=(A,B,s)=>{if(norm(add(A,B,-1))>1e-10)throw Error(s)};
const e=R(7).flatMap(a=>R(7).filter(b=>b>a).map(b=>[a,b])),F=R(7).map(i=>[i,(i+1)%7,(i+3)%7]),M=R(7).map(m=>e.map(([a,b])=>+(4*(a+b)%7===m))),C=R(7).map(c=>e.map(([a,b])=>+(F.find(t=>t.includes(a)&&t.includes(b)).find(x=>x!==a&&x!==b)===c)));
const P=scale(mm(tr(M),M),1/3),Q=scale(mm(tr(C),C),1/3),J=R(21).map(()=>R(21).map(()=>1/21)),p=add(P,J,-1),q=add(Q,J,-1),I=R(21).map(i=>R(21).map(j=>+(i===j)));
const c=Math.sqrt(2)/3;
check(mm(mm(p,q),p),scale(p,c*c),"pqp");check(mm(mm(q,p),q),scale(q,c*c),"qpq");
const T=scale(mm(q,p),1/c);check(mm(tr(T),T),p,"initial");check(mm(T,tr(T)),q,"final");
const A=scale(add(add(p,q),add(mm(p,q),mm(q,p)),-1),1/(1-c*c)),K=add(add(p,q),A,-1);check(mm(K,K),scale(A,c*c),"active square");
const Ure=add(I,A,-1),Uim=scale(K,-1/c);check(add(mm(tr(Ure),Ure),mm(tr(Uim),Uim)),I,"unitary");
check(mm(Uim,p),scale(T,-1),"transfer");
const comm=add(mm(p,q),mm(q,p),-1);check(mm(comm,comm),scale(A,-c*c*(1-c*c)),"comm");
const flat=[0,1713,3060,3426,4524,5993,6725,7335,9048,9658,10390,11859,12957,13323,14670,16383],wt=x=>{let n=0;for(;x;x&=x-1)n++;return n},left=[0,...flat.filter(x=>wt(x)===8)],right=flat.filter(x=>!left.includes(x));
for(let x of flat)for(let y of flat)if((wt(x^y)===6)!==((left.includes(x)!==left.includes(y))&&y!==(x^16383)))throw Error("crown");
return {principal_cosine:c,transfer_time_times_J:Math.PI/(2*c),transfer_isometry:T,active_projector_rank:A.reduce((s,a,i)=>s+a[i],0),commutator_square_coefficient:-c*c*(1-c*c),crown_partition:[left,right],scope:"Finite edge-projector Hamiltonian, exact transfer on centered sectors; common mean needs phase correction, no physical calibration."};
}
console.log(JSON.stringify(run(),null,2));
