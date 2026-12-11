const t=[{"label":"11","n":10,"T":["0","168","288","186","0","382","382","26c","6a","e4","168","0","280","1d1","168","351","239","30c","b9","e4","288","280","0","21","20","18","80","243","200","183","186","1d1","21","0","302","284","302","323","2d3","1f0","0","168","20","302","0","106","302","0","26a","148","382","351","18","284","106","0","382","349","d3","cb","382","239","80","302","302","382","0","125","2b9","13b","26c","30c","243","323","0","349","125","0","6a","2f","6a","b9","200","2d3","26a","d3","2b9","6a","0","5c","e4","e4","183","1f0","148","cb","13b","2f","5c","0"]},{"label":"tomo","n":3,"T":["0","4","2","4","0","1","2","1","0"]}];
function rankTransfer(t){
const R=n=>Array.from({length:n},(_,i)=>i),rank=A=>{let P=new Map();for(let x of A)while(x){let k=x.toString(2).length-1;if(P.has(k))x^=P.get(k);else{P.set(k,x);break}}return P.size},par=x=>{let p=0;while(x){x&=x-1;p^=1}return p};
return t.map(({label,n,T})=>{T=T.map(x=>BigInt("0x"+x));let N=2**n,r=R(N).map(x=>rank(R(n).map(j=>R(n).reduce((s,i)=>(x>>i&1)?s^T[i*n+j]:s,0n)))),max=Math.max(...r),M=new Map();
for(let y of R(N)){let a=Array(max/2+1).fill(0);for(let x of R(N))a[r[x]/2]+=(par(x&y)?-1:1);let k=a.join();M.set(k,(M.get(k)||0)+1)}
let polys=[...M].map(([k,m])=>({coeff:k.split(",").map(Number),multiplicity:m}));let vals=[0,.01,.05,.1,.2,.25,.3,.4,.5,.75,1].map(t=>({t,eigenvalues:polys.map(p=>p.coeff.reduce((s,x,i)=>s+x*Math.pow(t,i),0))}));
return {label,n,polys,vals}
})
}
console.log(JSON.stringify(rankTransfer(t),null,2));
