"use strict";
function run(){
const a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),sum=x=>x.reduce((s,v)=>s+v,0),A=(x,s)=>{if(!x)throw Error(s)},mat=(n,k,f)=>a(n,i=>a(k,j=>f(i,j))),m=x=>(x%1009+1009)%1009,inv=x=>{let y=1;for(let e=1007;e;e>>=1){if(e&1)y=m(y*x);x=m(x*x)}return y};
function det(H){H=H.map(r=>r.map(m));let d=1;for(let i=0;i<H.length;i++){let k=H.findIndex((r,j)=>j>=i&&r[i]);if(k<0)return 0;if(k!==i){[H[k],H[i]]=[H[i],H[k]];d=-d}let x=H[i][i];d=m(d*x);let q=inv(x);for(let j=i+1;j<H.length;j++){let c=m(H[j][i]*q);for(let l=i;l<H.length;l++)H[j][l]=m(H[j][l]-c*H[i][l])}}return m(d)}
let checks=0;for(let t=1;t<=100;t++){let [u,d,l,s,n]=a(5,i=>(t*t*(i+1)+19*t*i+7*i*i)%17-8),M=[[0,0,u,0,d],[0,0,0,u,l],[u,0,0,0,s],[0,u,0,0,n],[d,l,s,n,0]];for(let x=-5;x<=5;x++){A(det(M.map((r,i)=>r.map((v,j)=>x*(i===j)-v)))===m((x*x-u*u)*(x**3-x*(u*u+d*d+l*l+s*s+n*n)-2*u*(d*s+l*n))),"char");checks++}}
const add=(x,y)=>[x[0]+y[0],x[1]+y[1]],mul=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]],con=x=>[x[0],-x[1]],norm=x=>x[0]**2+x[1]**2;
let rankchecks=0;for(let t=1;t<=100;t++){let [u,d,l,s,n]=a(5,i=>[(t*t*(i+1)+7*i)%13-6,(t*(i+2)+11*i*i)%17-8]),z=[0,0],M=[[z,z,u,z,d],[z,z,z,u,l],[u,z,z,z,s],[z,u,z,z,n],[d,l,s,n,z]],H=mat(5,5,(i,j)=>M.reduce((s,r)=>add(s,mul(con(r[i]),r[j])),[0,0])).map((r,i)=>r.map((v,j)=>add(v,[-norm(u)*(i===j),0]))); // every 4x4 minor must vanish, rank<=3
function cd(H){if(H.length===1)return H[0][0];return H[0].reduce((s,v,i)=>add(s,mul(mul(v,[(-1)**i,0]),cd(H.slice(1).map(r=>r.filter((_,j)=>j!==i))))),[0,0])}
for(let i=0;i<5;i++)for(let j=0;j<5;j++){A(cd(H.filter((_,k)=>k!==i).map(r=>r.filter((_,k)=>k!==j))).every(v=>v===0),"complex protected");rankchecks++}}
return {status:"PASS",real_characteristic_checks:checks,complex_rank_minor_checks:rankchecks,protected_singular_values:"at least two |Hu| per family before extra interactions",neutral_indices:[0,4,12,20,24]}
}
console.log(JSON.stringify(run(),null,2));
