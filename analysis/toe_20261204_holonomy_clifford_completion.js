// Node standalone
function run(){
 const R=n=>Array.from({length:n},(_,i)=>i),m=x=>(x%3+3)%3,I=n=>R(n).map(i=>R(n).map(j=>+(i===j))),key=A=>A.flat().join(""),lin=(A,v)=>R(A.length).map(i=>m(A.reduce((s,a,j)=>s+a[i]*v[j],0))),mul=(A,B)=>B.map(v=>lin(A,v)),assert=(x,s)=>{if(!x)throw Error(s)};
 let F=I(4);F[0]=[0,0,1,0];F[2]=[2,0,0,0];
 let P=I(4);P[0][2]=1;
 let swap=I(4);[swap[0],swap[1]]=[swap[1],swap[0]];[swap[2],swap[3]]=[swap[3],swap[2]];
 let SUM=I(4);SUM[1][0]=1;SUM[2][3]=2;
 const gens=[F,P,swap,SUM],symp=(a,b)=>m(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1]);
 assert(gens.every(A=>A.every((x,i)=>A.every((y,j)=>symp(x,y)===symp(I(4)[i],I(4)[j])))),"symplectic");
 let q=[I(4)],seen=new Map([[key(q[0]),[-1,-1]]]),depth=[0];
 for(let k=0;k<q.length;k++)for(let i=0;i<gens.length;i++){let A=mul(gens[i],q[k]),s=key(A);if(!seen.has(s)){seen.set(s,[k,i]);q.push(A);depth.push(depth[k]+1)}}
 assert(q.length===51840,"Sp4 order");
 let hist={};for(let d of depth)hist[d]=(hist[d]||0)+1;
 // Embed a logical Fourier or phase in a clean reservoir via a GL4 permutation.
 let perms=[];for(let i=0;i<2;i++){let S=I(4);[S[i],S[2]]=[S[2],S[i]];perms.push(S)}
 let wordBound=Math.max(...depth);
 return {symplectic_group_order:q.length,projective_Clifford_order:q.length*3**4,maximum_generator_word_length:wordBound,word_length_histogram:hist,generators:gens,logical_reservoir_swaps:perms,scope:"Sp4(3) from GL2 logical permutation/SUM and one supplied reservoir Fourier and phase gate; logical Pauli translations additionally required for Clifford. Not intrinsic geometry-only Clifford or non-Clifford."};
}
console.log(JSON.stringify(run(),null,2));
