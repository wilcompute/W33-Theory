function graphMetric(){
const ck=(x,m)=>{if(!x)throw Error(m)},N=8,rows=[];
const cases=[
{name:"path",E:Array.from({length:N-1},(_,i)=>[i,i+1,1])},
{name:"cycle",E:Array.from({length:N},(_,i)=>[i,(i+1)%N,1])},
{name:"star",E:Array.from({length:N-1},(_,i)=>[0,i+1,1])},
{name:"weighted cycle",E:Array.from({length:N},(_,i)=>[i,(i+1)%N,1+(i%3)])},
{name:"complete",E:Array.from({length:N},(_,i)=>Array.from({length:N-i-1},(_,j)=>[i,i+j+1,1])).flat()}
];
for(let {name,E} of cases){let d=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>i===j?0:Infinity));for(let [i,j,l] of E)d[i][j]=d[j][i]=l;for(let k=0;k<N;k++)for(let i=0;i<N;i++)for(let j=0;j<N;j++)d[i][j]=Math.min(d[i][j],d[i][k]+d[k][j]);let tests=0;for(let i=0;i<N;i++){let f=d[i];let seminorm=Math.max(...E.map(([a,b,l])=>Math.abs(f[a]-f[b])/l));ck(seminorm===1,"optimizer");for(let j=0;j<N;j++){ck(f[j]-f[i]===d[i][j],"distance");tests++;}}rows.push({name,edgeCount:E.length,diameter:Math.max(...d.flat()),distance0to7:d[0][7],distanceMatrix:d,optimizerChecks:tests});}
return {rows,proof:"A=M_N(C) acting diagonally on direct sum over edges of C^N plus C^N, D edge block [[0,Eij/l],[Eji/l,0]]. For selfadjoint A, L(A)=max_e ||[Eij,A]||/l. Diagonal unitary conjugation preserves L (Eij gains phase), so conditional expectation onto diagonal is contractive; evaluation states on basis j unchanged. For diagonal f, L=max_e |f_i-f_j|/l. Telescoping along shortest paths gives upper bound and f=distance from chosen vertex attains it. Every connected weighted graph metric on N basis states is realized by same matrix algebra and chosen D. Kernel scalar by connectedness and commutation with Eij,Eji. No real structure/first-order condition imposed; Euclidean graph metric, not Lorentz dynamics."};
}
console.log(JSON.stringify(graphMetric(),null,2));
