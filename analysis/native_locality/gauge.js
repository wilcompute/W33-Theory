function gauge(){
 const sets=[],rows=[];for(let M=1;M<=12;M++){let s=[];function rec(a,lo,sum,cube){if(a.length===5){if(sum===0&&cube===0&&!a.includes(0)&&!a.some(x=>a.includes(-x))&&a[0]<0&&a[4]>0&&a.join(",")<a.map(x=>-x).reverse().join(","))s.push(a);return}for(let q=lo;q<=M;q++)if(q)rec([...a,q],q,sum+q,cube+q**3)}rec([],-M,0,0);rows.push({M,solutions:s.length,sets:s})}
 const q=[-9,-5,-1,7,8],sum=k=>q.reduce((s,x)=>s+x**k,0),rot=[];
 for(let L of [4,8,16,32])for(let eps of [1,.1,.01,.001]){
 let a=Array(L).fill(1),b=Array(L-1).fill(1);b[0]=eps;let A=Array.from({length:L},(_,i)=>Array.from({length:L},(_,j)=>i===j?(b[i-1]||0)+(b[i]||0):Math.abs(i-j)===1?-b[Math.min(i,j)]:0)),U=Array.from({length:L},(_,i)=>Array.from({length:L},(_,j)=>+(i===j)));
 for(let k=0;k<100*L*L;k++){let i=0,j=1,v=0;for(let x=0;x<L;x++)for(let y=x+1;y<L;y++)if(Math.abs(A[x][y])>v){i=x;j=y;v=Math.abs(A[x][y])}if(v<1e-13)break;let t=.5*Math.atan2(2*A[i][j],A[j][j]-A[i][i]),c=Math.cos(t),s=Math.sin(t),x=A[i][i],y=A[j][j],z=A[i][j];for(let k=0;k<L;k++){if(k!==i&&k!==j){let u=A[k][i],w=A[k][j];A[k][i]=A[i][k]=c*u-s*w;A[k][j]=A[j][k]=s*u+c*w}let u=U[k][i],w=U[k][j];U[k][i]=c*u-s*w;U[k][j]=s*u+c*w}A[i][i]=c*c*x+s*s*y-2*c*s*z;A[j][j]=s*s*x+c*c*y+2*c*s*z;A[i][j]=A[j][i]=0}
 let e=A.map((r,i)=>({E:r[i],v:U.map(r=>r[i])})).sort((a,b)=>a.E-b.E),v=e[1].v;rot.push({L,eps,zero:e[0].E,zeroBoundaryRatio:Math.abs(e[0].v[0]/e[0].v[L-1]),firstMassSquared:e[1].E,firstLeftWeight:v[0]**2,firstRightWeight:v[L-1]**2,bound:eps*L/(L-1)});if(e[1].E>eps*L/(L-1)+1e-10)throw Error("bound")
 }
 return {chargeSearch:rows,chosen:q,moments:[1,2,3,4].map(sum),gaugeModes:rot,note:"Anomaly arithmetic only. Positive weighted open normal Maxwell stiffness, uniform kinetic weights; zero mode constant. Weak boundary link gives variational upper bound on first massive squared eigenfrequency; approximate localization introduces extra light mode, not chiral decoupling."}
}
console.log(JSON.stringify(gauge(),null,2));
