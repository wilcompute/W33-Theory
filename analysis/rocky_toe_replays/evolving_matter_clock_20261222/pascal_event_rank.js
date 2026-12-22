console.log(JSON.stringify((()=>{
// Local equal-amplitude event sum on the Boolean lattice.
// On size-k layer, J_- J_+ = (n-k)I + Johnson adjacency.
// Verify exact characteristic support by polynomial annihilation and trace multiplicities.
const C=(n,k)=>{if(k<0||k>n)return 0;let x=1;for(let i=1;i<=k;i++)x=x*(n-i+1)/i;return x;};
let cases=0,totalEntries=0,samples=[];
function bc(x){let n=0;while(x){n++;x&=x-1;}return n}
for(let n=2;n<=9;n++)for(let k=0;k<=n;k++){
 let masks=Array.from({length:1<<n},(_,i)=>i).filter(i=>bc(i)===k),m=masks.length;
 let A=masks.map((a,i)=>masks.map((b,j)=>i===j?n-k:+(bc(a^b)===2)));
 let eig=Array.from({length:Math.min(k,n-k)+1},(_,j)=>({lambda:(k-j+1)*(n-k-j),mult:C(n,j)-C(n,j-1)}));
 if(eig.reduce((s,e)=>s+e.mult,0)!==m)throw Error("multiplicity");
 let traces=[m,m*(n-k),m*((n-k)**2+k*(n-k))];
 for(let t=0;t<traces.length;t++)if(eig.reduce((s,e)=>s+e.mult*e.lambda**t,0)!==traces[t])throw Error('moment');
 let P=Array.from({length:m},(_,i)=>Array.from({length:m},(_,j)=>+(i===j)));
 // For each root, multiply P by the sparse symmetric A minus root*I.
 let neigh=A.map(r=>r.map((v,i)=>[i,v]).filter(x=>x[1]));
 for(let e of eig)P=P.map((r,i)=>r.map((_,j)=>neigh[j].reduce((s,[l,w])=>s+r[l]*w,0)-e.lambda*r[j]));
 if(P.some(r=>r.some(Boolean)))throw Error('annihilator');
 totalEntries+=m*m;cases++;
 if(n===8&&k===4)samples.push({n,k,dimension:m,next:C(n,k+1),eig});
}return {cases,totalEntries,samples};
})(),null,2));
