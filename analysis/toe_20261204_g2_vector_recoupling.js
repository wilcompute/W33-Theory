// Standalone Node.js replay
function run(){
 const R=n=>Array.from({length:n},(_,i)=>i),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),assert=(x,m)=>{if(!x)throw Error(m)},I=n=>R(n).map(i=>R(n).map(j=>+(i===j))),tr=A=>A[0].map((_,i)=>A.map(r=>r[i])),mm=(A,B)=>A.map(a=>tr(B).map(b=>dot(a,b))),sub=(A,B)=>A.map((a,i)=>a.map((x,j)=>x-B[i][j])),norm=A=>A.flat().reduce((s,x)=>s+x*x,0);
 const bits=[1,2,4,3,6,7,5];
 function cd(a,b,n){if(!n)return [0,1];let h=1<<(n-1),u=a>=h,v=b>=h,aa=a%h,bb=b%h;if(!u&&!v)return cd(aa,bb,n-1);if(!u&&v){let [c,s]=cd(bb,aa,n-1);return [c+h,s]}if(u&&!v){let [c,s]=cd(aa,bb,n-1);return [c+h,s*(bb?-1:1)]}let [c,s]=cd(bb,aa,n-1);return [c,-s*(bb?-1:1)]}
 const J=R(7).map(i=>R(7).map(k=>R(7).map(j=>{if(i===j)return 0;let [c,s]=cd(bits[i],bits[j],3);return c===bits[k]?s:0})));
 let cas=I(7).map(a=>a.map(()=>0));for(let A of J){let B=mm(A,A);cas=cas.map((a,i)=>a.map((x,j)=>x-B[i][j]))}assert(norm(sub(cas,I(7).map(a=>a.map(x=>6*x))))===0,"Casimir");
 const phi=(a,b,c)=>J[a][c][b],delta=(a,b)=>+(a===b),psi=(a,b,c,d)=>R(7).reduce((s,j)=>s+phi(a,b,j)*phi(c,d,j),0)-delta(a,c)*delta(b,d)+delta(a,d)*delta(b,c);
 let tuples=R(2401).map(i=>R(4).map(j=>Math.floor(i/7**j)%7)),index=x=>x.reduce((s,v,i)=>s+v*7**i,0);
 let basis=[tuples.map(([a,b,c,d])=>delta(a,b)*delta(c,d)),tuples.map(([a,b,c,d])=>delta(a,c)*delta(b,d)),tuples.map(([a,b,c,d])=>delta(a,d)*delta(b,c)),tuples.map(([a,b,c,d])=>psi(a,b,c,d))];
 let gram=basis.map(a=>basis.map(b=>dot(a,b)));assert(JSON.stringify(gram)===JSON.stringify([[49,7,7,0],[7,49,7,0],[7,7,49,0],[0,0,0,168]]),"Gram");
 function apply(x,p,q){let y=R(2401).map(()=>0);for(let i=0;i<x.length;i++)if(x[i]){let a=tuples[i];for(let j=0;j<7;j++){let u=J[j].findIndex(r=>r[a[p]]),v=J[j].findIndex(r=>r[a[q]]);if(u<0||v<0)continue;let b=[...a];b[p]=u;b[q]=v;y[index(b)]-=J[j][u][a[p]]*J[j][v][a[q]]*x[i]}}return y}
 function coordinates(x){let g=basis.map(b=>dot(b,x)),s=(g[0]+g[1]+g[2])/63;let c=g.slice(0,3).map(x=>(x-7*s)/42).concat(g[3]/168);assert(tuples.every((_,j)=>Math.abs(x[j]-basis.reduce((t,b,i)=>t+c[i]*b[j],0))<1e-9),"invariant closure");return c}
 let O12=tr(basis.map(x=>coordinates(apply(x,0,1)))),O13=tr(basis.map(x=>coordinates(apply(x,0,2)))),O14=tr(basis.map(x=>coordinates(apply(x,0,3))));
 assert(norm(sub(mm(gram,O12),mm(tr(O12),gram)))<1e-10,"Hermitian");
 let poly=I(4);for(let v of [-6,-3,0,1])poly=mm(poly,sub(O12,I(4).map(r=>r.map(x=>v*x))));
 let candidates=[];for(let l=-6;l<=6;l++){let A=sub(O12,I(4).map(r=>r.map(x=>l*x))),det=0;for(let a=0;a<4;a++)for(let b=0;b<4;b++)if(b!==a)for(let c=0;c<4;c++)if(c!==a&&c!==b){let d=6-a-b-c,perm=[a,b,c,d],sg=1;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)if(perm[i]>perm[j])sg=-sg;det+=sg*A[0][a]*A[1][b]*A[2][c]*A[3][d]}if(Math.abs(det)<1e-9)candidates.push(l)}
 const comm=sub(mm(O12,O13),mm(O13,O12));assert(norm(comm)>0,"noncommute");
 // Independently compute 7x7 pair operator on delta, phi vectors, antisymmetric orthogonal and symmetric traceless.
 let pR=R(49).map(i=>[i%7,Math.floor(i/7)]),O=R(49).map(i=>R(49).map(j=>-J.reduce((s,A)=>s+A[pR[i][0]][pR[j][0]]*A[pR[i][1]][pR[j][1]],0)));
 let ds=pR.map(([a,b])=>delta(a,b)),ph=R(7).map(c=>pR.map(([a,b])=>phi(a,b,c))),project=(v,w)=>v.map((x,i)=>w.map(y=>x*y));
 let P1=project(ds,ds).map(r=>r.map(x=>x/7)),P7=R(49).map(i=>R(49).map(j=>ph.reduce((s,v)=>s+v[i]*v[j],0)/6)),Panti=pR.map(([a,b])=>pR.map(([c,d])=>(delta(a,c)*delta(b,d)-delta(a,d)*delta(b,c))/2)),Psym=pR.map(([a,b])=>pR.map(([c,d])=>(delta(a,c)*delta(b,d)+delta(a,d)*delta(b,c))/2));
 let P14=sub(Panti,P7),P27=sub(Psym,P1),spectrum=[P1,P7,P14,P27].map(P=>{let OP=mm(O,P),d=P.reduce((s,r,i)=>s+r[i],0),lambda=OP.reduce((s,r,i)=>s+r[i],0)/d;assert(norm(sub(OP,P.map(r=>r.map(x=>x*lambda))))<1e-9,"irrep");return [Math.round(d),lambda]});
 const hs=mm(comm,comm).reduce((s,r,i)=>s+r[i],0)*-1/6**4;assert(hs>0);
 return {casimir:6,gram,pair_spectrum_unnormalized:spectrum,pair_recouplings_unnormalized:[O12,O13,O14],recoupling_eigenvalues:candidates,commutator:comm,commutator_hilbert_schmidt_norm_squared_normalized:hs,scope:"Chosen local G2 vector end representation and singlet/triplet analogue (7 matter modes); four-valent invariant space, no native continuum derivation."};
}
console.log(JSON.stringify(run(),null,2));
