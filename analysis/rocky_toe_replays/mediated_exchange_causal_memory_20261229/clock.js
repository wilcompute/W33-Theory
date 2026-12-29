// Node.js. Weighted prefix trie quotient + exact ternary phase discrimination.
const assert=(x,m)=>{if(!x)throw Error(m)};
const eq=(a,b)=>Math.abs(a-b)<1e-12;
const names=["","A","B","AA","AB","BA","AAB","ABA","BAA"];
const edges=[["","A",Math.SQRT2],["","B",1],["A","AA",Math.SQRT2],["A","AB",Math.SQRT2],
 ["B","BA",2],["AA","AAB",Math.sqrt(3)],["AB","ABA",Math.sqrt(3)],["BA","BAA",Math.sqrt(3)]];
let H=Array.from({length:9},()=>Array(9).fill(0));
for(const [a,b,w] of edges){let i=names.indexOf(a),j=names.indexOf(b);H[i][j]=H[j][i]=w}
const V=[[1,0,0,0,0,0,0,0,0],[0,Math.sqrt(2/3),Math.sqrt(1/3),0,0,0,0,0,0],
 [0,0,0,1,1,1,0,0,0].map(x=>x/Math.sqrt(3)),[0,0,0,0,0,0,1,1,1].map(x=>x/Math.sqrt(3))];
const g=[Math.sqrt(3),2,Math.sqrt(3)];
for(let j=0;j<4;j++)for(let i=0;i<9;i++){
 let x=H[i].reduce((s,w,k)=>s+w*V[j][k],0);
 assert(eq(x,(j>0?g[j-1]*V[j-1][i]:0)+(j<3?g[j]*V[j+1][i]:0)),"invariant quotient");
}
assert(eq(V[3].reduce((s,x)=>s+x*x,0),1),"perfect terminal norm");
// 3-spin symmetric H=ΣX_i, eigenmotion at t=pi/2 is |-i1>^3.
for(let k=0;k<3;k++)assert(eq(g[k],Math.sqrt((3-k)*(k+1))),"spin chain");
// Ternary phase exponent of A^(2-j) B A^j relative to A²B.
for(let c=0;c<3;c++)for(let j=0;j<3;j++){
 let phases=0,na=0;
 for(const x of "A".repeat(j)+"B"+"A".repeat(2-j)) {
  if(x==="A")na++;else phases=(phases+c*na)%3;
 }
 assert(phases===c*j%3,"Weyl phase");
}
const ws=[2/3,1/6,1/6];let p=[1,0,0];
for(let n=1;n<=8;n++){
 p=[0,1,2].map(i=>ws.reduce((s,x,j)=>s+x*p[(i-j+3)%3],0));
 let a=(1+2*(.5**n))/3,b=(1-.5**n)/3;
 assert(eq(p[0],a)&&eq(p[1],b)&&eq(p[2],b),"record charge convolution");
 let success=(Math.sqrt(a)+2*Math.sqrt(b))**2/3;
 if(n===1)assert(eq(success,8/9),"single gear optimum");
 console.log("repetitions, record charge weights, optimum",n,p,success);
}
console.log("9-node quotient, 3-spin perfect transfer at pi/2, ternary phase exponents all pass.");


