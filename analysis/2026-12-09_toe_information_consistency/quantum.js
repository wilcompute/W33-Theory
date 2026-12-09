function quantum(){
const ck=(x,m)=>{if(!x)throw Error(m)},kron=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(a=>s.map(b=>a*b)))),tr=(A,B)=>A.reduce((s,r,i)=>s+r.reduce((z,x,j)=>z+x*B[j][i],0),0),I=[[1,0],[0,1]],X=[[0,1],[1,0]],Z=[[1,0],[0,-1]],J=[[0,-1],[1,0]],Q=kron(J,J),I4=kron(I,I),states=[-1,1].map(s=>I4.map((r,i)=>r.map((x,j)=>(x+s*Q[i][j])/4)));
let local=[];for(let A of [I,X,Z])for(let B of [I,X,Z]){let O=kron(A,B),v=states.map(r=>tr(O,r));ck(v[0]===v[1],"invisible");local.push(v);}
ck(states.every(r=>tr(r,r)===.5)&&tr(states[0],states[1])===0,"orthogonal");
const rows=[];for(let n=2;n<=8;n++){let real=2**n*(2**n+1)/2,local=3**n,even=0;for(let m=0;m<2**n;m++){let w=m.toString(2).replace(/0/g,"").length;if(w%2===0)even+=3**(n-w);}ck(real===even,"dimension");rows.push({n,real,local,hidden:real-local,complex:4**n});}
// Born via noncontextual equal-branch refinement; compare power alternatives on 1+2 branches.
let refine=[];for(let n=2;n<=64;n++)for(let m=1;m<n;m++){let p=m/n,weights=[1,2,3,4].map(r=>({r,coarse:p**(r/2)/(p**(r/2)+(1-p)**(r/2)),fine:p}));ck(Math.abs(weights[1].coarse-p)<1e-15,"refinement");if(n===3&&m===1)refine=weights;}
return {realTomography:{localChecks:local.length,orthogonalStates:states,globalWitness:states.map(r=>tr(Q,r)),rows},refinement:{testedRationalSplits:2016,example:refine,assumptions:"Hilbert norm, equal-amplitude permutation symmetry, probability additivity, fine-graining invariance and continuity; not independent reconstruction of Hilbert space"}};
}
console.log(JSON.stringify(quantum(),null,2));
