function run(){
const I=n=>Array.from({length:n},(_,i)=>i),sum=x=>x.reduce((a,b)=>a+b,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),ok=(x,m)=>{if(!x)throw Error(m)},key=a=>a.join(","),add=(a,b)=>a.map((x,i)=>x+b[i]),f=[1];for(let i=1;i<40;i++)f.push(i*f[i-1]);
const T=[[1,.2,.1,0],[.2,-.5,.3,.1],[.1,.3,.8,-.2],[0,.1,-.2,-1.3]],g=[.4,-.7,.9,1.3],zero=[0,0,0,0],unit=I(4).map(i=>I(4).map(j=>+(i===j)));
function polyadd(M,a,v){let k=key(a);M.set(k,(M.get(k)||0)+v)}
function mult(A,B){let M=new Map;for(let [a,x] of A)for(let [b,y] of B)polyadd(M,add(a.split(",").map(Number),b.split(",").map(Number)),x*y);return M}
let P=new Map;polyadd(P,zero,.2);for(let i=0;i<4;i++){polyadd(P,unit[i],g[i]);for(let j=0;j<4;j++)polyadd(P,add(unit[i],unit[j]),T[i][j]/2)}
let source=mult(mult(P,P),P),terms=[...source].map(([k,v])=>[k.split(",").map(Number),v]);
function moment(a,k=0){return 16*a.reduce((s,x)=>s*f[x],1)*f[k]/f[4+sum(a)+k]}
function integ(a){return a.some(x=>x%2)?0:moment(a)}
function chol(A,b){let n=b.length,L=I(n).map(()=>I(n).map(()=>0));for(let i=0;i<n;i++)for(let j=0;j<=i;j++){let x=A[i][j];for(let k=0;k<j;k++)x-=L[i][k]*L[j][k];if(i===j){ok(x>0,"SPD "+i+" "+x);L[i][j]=Math.sqrt(x)}else L[i][j]=x/L[j][j]}let y=b.slice();for(let i=0;i<n;i++){for(let j=0;j<i;j++)y[i]-=L[i][j]*y[j];y[i]/=L[i][i]}let x=y.slice();for(let i=n-1;i>=0;i--){for(let j=i+1;j<n;j++)x[i]-=L[j][i]*x[j];x[i]/=L[i][i]}return x}
function monoms(p,n=4){if(n===1)return I(p+1).map(x=>[x]);return I(p+1).flatMap(x=>monoms(p-x,n-1).map(a=>[x,...a]))}
function K(a,b){let c=add(a,b),v=0;for(let j=0;j<4;j++){v+=moment(c);if(c[j]>0){let d=c.slice();d[j]--;v-=c[j]*moment(d,1);if(a[j]*b[j]){d[j]--;v+=a[j]*b[j]*moment(d,2)}}}return v}
let rows=[];for(let p of [0,1,2,3,4,5]){let groups=I(16).map(e=>monoms(p).filter(a=>a.every((x,j)=>x>=((e>>j)&1)))),energy=0,dimension=0,maxRes=0;for(let e=0;e<16;e++){let A=groups[e],n=A.length;if(!n)continue;dimension+=n;let F=A.map(a=>sum(terms.filter(([b])=>b.every((x,j)=>x%2===((e>>j)&1))).map(([b,v])=>v*moment(add(a,b),1)))),M=A.map(a=>A.map(b=>K(a,b))),D=M.map((r,i)=>Math.sqrt(r[i])),N=M.map((r,i)=>r.map((v,j)=>v/(D[i]*D[j]))),z=chol(N,F.map((v,i)=>v/D[i])),u=z.map((v,i)=>v/D[i]);energy+=dot(F,u);maxRes=Math.max(maxRes,...M.map((r,i)=>Math.abs(dot(r,u)-F[i])))}rows.push({p,dimension,E2:-energy/2,residual:maxRes})}
let flux=I(4).map(()=>new Map);for(let [a,v] of terms)for(let j=0;j<4;j++)polyadd(flux[j],add(a,unit[j]),v/(4+sum(a)));
let norm=0;for(let Q of flux)for(let [a,v] of mult(Q,Q))norm+=v*integ(a.split(",").map(Number));
// Optimize divergence-free corrections from antisymmetric potential monomials, parity-blocked by source parity.
function inner(A,B){let out=0;for(let j=0;j<4;j++)for(let [a,v] of mult(A[j],B[j]))out+=v*integ(a.split(",").map(Number));return out}
let upper=[{degree:0,E2:-norm/2}],vectors=[];
for(let p of [2,3,4,5,6,7]){for(let a of monoms(p).filter(a=>sum(a)===p))for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){if(!a[i]&&!a[j])continue;let V=I(4).map(()=>new Map);if(a[j]){let b=a.slice();b[j]--;polyadd(V[i],b,a[j])}if(a[i]){let b=a.slice();b[i]--;polyadd(V[j],b,-a[i])}let par=key(a.map((x,k)=>(x+ +(k===i)+ +(k===j))%2));vectors.push({V,par})}
let qnorm=norm,rank=0;for(let par of new Set(vectors.map(v=>v.par))){let basis=[];for(let {V} of vectors.filter(v=>v.par===par)){let u=V.map(P=>new Map(P)),n=inner(u,u);if(n<1e-20)continue;for(let pass=0;pass<2;pass++)for(let b of basis){let c=inner(u,b);if(Math.abs(c)>1e-15)for(let j=0;j<4;j++)for(let [k,v] of b[j])u[j].set(k,(u[j].get(k)||0)-c*v)}
let z=inner(u,u);if(z/n<1e-10)continue;let b=u.map(P=>new Map([...P].map(([k,v])=>[k,v/Math.sqrt(z)])));basis.push(b);qnorm-=inner(flux,b)**2;rank++}}upper.push({degree:p,rank,E2:-qnorm/2});if(p===5)break}
ok(rows.every((r,i)=>!i||r.E2<rows[i-1].E2+1e-12),"variational");ok(upper.at(-1).E2<=rows.at(-1).E2,"dual bracket");
return {rows,upper,previous:[-.00010851316837202358,-.00010828059005908486,-.00011376598554455366,-.00009822642024852525],scope:"Mesh-independent centered orthant bubble Ritz spaces and polynomial divergence-constrained flux dual bounds for same cross-polytope source. Exact polynomial moments evaluated in double precision, not rigorous interval arithmetic. This brackets continuum classical second-order coefficient, not exact curved Green function."}
}
console.log(JSON.stringify(run(),null,2));
