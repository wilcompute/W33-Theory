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
const lower=-.00014907814475112;
function F(a,e){return sum(terms.filter(([b])=>b.every((x,j)=>x%2===((e>>j)&1))).map(([b,v])=>v*moment(add(a,b),1)))}
let rows=[];for(let p of [0,1,2,3,4,5,6,7]){let groups=I(16).map(e=>monoms(p).filter(a=>a.every((x,j)=>x>=((e>>j)&1)))),fields=[],energy=0,dimension=0;
for(let e=0;e<16;e++){let A=groups[e],n=A.length;if(!n)continue;dimension+=n;let B=A.map(a=>F(a,e)),M=A.map(a=>A.map(b=>K(a,b))),D=M.map((r,i)=>Math.sqrt(r[i])),N=M.map((r,i)=>r.map((v,j)=>v/(D[i]*D[j]))),z=chol(N,B.map((v,i)=>v/D[i])),u=z.map((v,i)=>v/D[i]);energy+=dot(B,u);fields.push({e,A,u})}
let responses=[];for(let j of I(4)){let res=0,qnorm2=0,sourceTerm=0,stiffnessTerm=0;for(let {e,A,u} of fields){let q=new Map,b=new Map;polyadd(b,zero,1);for(let k of I(4))polyadd(b,unit[k],-1);
for(let i=0;i<A.length;i++){let a=A[i],v=u[i];for(let [k,w] of b)polyadd(q,add(add(a,unit[j]),k.split(",").map(Number)),-v*w);for(let [k,w] of mult(b,b))polyadd(q,add(a,k.split(",").map(Number)),a[j]*v*w)}
let Q=[...q].map(([k,v])=>[k.split(",").map(Number),v]).filter(([a,v])=>Math.abs(v)>1e-15);
for(let [a,v] of Q){sourceTerm+=v*F(a,e);stiffnessTerm+=v*sum(A.map((b,i)=>u[i]*K(a,b)));qnorm2+=v*sum(Q.map(([b,w])=>w*K(a,b)))}
}
res=sourceTerm-stiffnessTerm;let bound=Math.sqrt(Math.max(0,2*(-energy/2-lower)*qnorm2));ok(Math.abs(res)<bound+1e-10,"dual error bound");responses.push({j,sourceTerm,stiffnessTerm,residual:res,dualBound:bound,qnorm2})}
rows.push({p,dimension,E2:-energy/2,responses})}
return {rows,scope:"Interior diffeomorphism Ward derivative for v_j=b² x_j e_j, pullback metric and scalar source together; exact continuum derivative zero. In fixed Ritz space residual equals F(q)-K(u,q), q=v·grad u in enriched polynomial space, bounded by prior primal-dual Green bracket times q energy norm (numerical endpoints, not interval arithmetic). Not quantum gravity Ward identity."}}
console.log(JSON.stringify(run(),null,2));