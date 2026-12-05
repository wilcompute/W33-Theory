// Node standalone
function run(){
 const R=n=>Array.from({length:n},(_,i)=>i),mod=x=>(x%3+3)%3,dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),assert=(x,m)=>{if(!x)throw Error(m)},count=(o,k)=>o[k]=(o[k]||0)+1;
 let roots=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(let a of [-2,2])for(let b of [-2,2])roots.push(R(8).map(k=>k===i?a:k===j?b:0));
 for(let m=0;m<256;m++){let v=R(8).map(i=>(m>>i&1)?-1:1);if(v.reduce((s,x)=>s*x,1)===1)roots.push(v)}
 assert(roots.length===240,"roots");
 let alpha=[[1,-1,-1,-1,-1,-1,-1,1],[2,2,0,0,0,0,0,0],[-2,2,0,0,0,0,0,0],...R(5).map(j=>R(8).map(i=>i===j+1?-2:i===j+2?2:0))];
 let A=R(8).map(i=>alpha.map(a=>a[i]).concat(R(8).map(j=>+(i===j))));
 for(let j=0;j<8;j++){let i=A.findIndex((r,i)=>i>=j&&Math.abs(r[j])>1e-9);assert(i>=j,"simple roots");[A[i],A[j]]=[A[j],A[i]];let c=A[j][j];A[j]=A[j].map(x=>x/c);for(let i=0;i<8;i++)if(i!==j){let c=A[i][j];A[i]=A[i].map((x,k)=>x-c*A[j][k])}}
 let coeff=roots.map(v=>A.map(r=>Math.round(dot(r.slice(8),v))));assert(coeff.every((c,i)=>R(8).every(j=>alpha.reduce((s,a,k)=>s+a[j]*c[k],0)===roots[i][j])),"integral basis");
 let hist={},reps={};for(let k=0;k<6561;k++){let a=R(8).map(i=>Math.floor(k/3**i)%3),f=coeff.filter(v=>mod(dot(a,v))===0).length,n=240-f;count(hist,n);reps[n]??=a}
 let g2={},g2reps={};for(let a of [0,1,2])for(let b of [0,1,2]){let z=[a,b,mod(a+b)].filter(x=>x).length;count(g2,2*z);g2reps[2*z]??=[a,b]}
 function table(h,dim){return Object.entries(h).map(([k,count])=>({nontrivial_eigenvalues:Number(k),elements:count,fixed_dimension:dim-Number(k),trace_order3:dim-1.5*Number(k),paired_flux_to_handle_energy_ratio:Number(k)/dim}))}
 // Actual joint determinant identity is per weight and therefore any representation dimension.
 return {G2_fundamental:{torus_census:table(g2,7),representatives:g2reps},E8_adjoint:{torus_census:table(hist,248),representatives:reps,simple_roots_doubled:alpha,root_coefficients:coeff},scope:"Order-dividing-three torus elements, not group elements counted by conjugacy class size. Static paired inverse face holonomies assumed; no non-Abelian gauge group selected from geometry alone."};
}
console.log(JSON.stringify(run(),null,2));
